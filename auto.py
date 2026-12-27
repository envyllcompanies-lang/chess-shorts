"""Puzzle in, lesson out. Nothing is said that is not proven on the board.
  python3 auto.py plan N FILE.csv     pick N puzzles spread over the cast, write auto/NAME.json scripts and auto/batch_CHAR.txt for the voice
  python3 auto.py voice CHAR TAKE.wav cut one long recording of batch_CHAR.txt into every script in it and build games/teach_NAME.json
FILE.csv is the Lichess puzzle file (PuzzleId,FEN,Moves,Rating,RatingDeviation,Popularity,NbPlays,Themes,GameUrl,OpeningTags), CC0."""
import sys,json,csv,re,math,os,random,wave,glob,numpy as np
sys.path.insert(0,os.environ.get('REFS','/home/claude/refs')+'/python-chess')
import chess,sf
from umbrella import CAST
from auto_lines import B,WHY,MATE_WHY,WIN_WHY
NM={1:'pawn',2:'knight',3:'bishop',4:'rook',5:'queen',6:'king'};V={1:1,2:3,3:3,4:5,5:9,6:0};NUM={1:'one move',2:'two moves',3:'three moves',4:'four moves'}
snake=lambda s:re.sub(r'([A-Z])',lambda m:'_'+m[1].lower(),s)
ALIAS={**{k+'_endgame':'piece_endgame' for k in 'rook pawn bishop knight queen'.split()},'boden_mate':'boden_or_double_bishop_mate','double_bishop_mate':'boden_or_double_bishop_mate'}
val=lambda b,c:sum(V[p.piece_type]*(1 if p.color==c else -1) for p in b.piece_map().values())
def num(b,mvs):
    o=[];b=b.copy()
    for i,m in enumerate(mvs):o.append((f'{b.fullmove_number}.' if b.turn else f'{b.fullmove_number}...' if i==0 else '')+b.san(m));b.push(m)
    return ' '.join(o)
def cp(b,c,d=16):
    if b.is_checkmate():return -9999 if b.turn==c else 9999
    s=sf.eng().analyse(b,chess.engine.Limit(depth=d))['score'].pov(c);return s.score(mate_score=9999)
def facts(fen,moves,themes):
    """everything a script may claim, or None if the puzzle is not clean enough to teach"""
    b=chess.Board(fen);M=[chess.Move.from_uci(u) for u in moves.split()];us=not b.turn;assert len(M)%2==0
    if len(M)>6:return None,'too long'
    e0=cp(b,us);v0=val(b,us);S=[];x=b.copy()
    for i,m in enumerate(M):
        if m not in x.legal_moves:return None,'illegal'
        only=x.legal_moves.count()==1;p=x.piece_type_at(m.from_square);cap=x.piece_type_at(m.to_square) or (1 if x.is_en_passant(m) else None);was=x.is_check()
        if i%2 and not only:# our move has to be clearly the best one
            r=sf.eng().analyse(x,chess.engine.Limit(depth=16),multipv=2);sc=[q['score'].pov(us).score(mate_score=9999) for q in r];mv=[q['pv'][0] for q in r]
            y=x.copy();y.push(m)
            if mv[0]!=m and not y.is_checkmate():return None,'engine prefers another move'
            if len(sc)>1 and i==1 and sc[0]<9000 and sc[0]-sc[1]<120:return None,'more than one good move'
        x.push(m);S.append(dict(p=p,cap=cap,chk=x.is_check(),mate=x.is_checkmate(),only=only,was=was,fr=chess.square_name(m.from_square),to=chess.square_name(m.to_square),promo=m.promotion))
        if i==0:e1=cp(x,us)
    won=val(x,us)-v0+(V[S[0]['cap']] if S[0]['cap'] else 0);mate=x.is_checkmate();e2=cp(x,us)
    if not mate and (won<3 or e2<250):return None,'no clear reward'
    sac=any(S[i]['cap'] is not None and S[i]['to']==S[i-1]['to'] and V[S[i-1]['p']]>V[S[i-1]['cap'] or 1] for i in range(2,len(S),2))
    return dict(fen=fen,moves=num(b,M),us='w' if us else 'b',S=S,mate=mate,won=min(won,9),e=[e0,e1,e2],sac=sac,themes=[t for t in themes if t in WHY],end=x.fen(),king=chess.square_name(x.king(not us)),me=chess.square_name(x.king(us)),k=len(M)//2),None
def owner(th):
    for c in ('queen','pawn','knight','bishop','rook','king'):
        for t in CAST[c]['themes'].split():
            if t in th and t in WHY and t not in('sacrifice','quiet_move'):yield c
class Hist:
    f='auto/used.json'
    def __init__(s):s.d=json.load(open(s.f)) if os.path.exists(s.f) else {}
    def pick(s,o,r):
        c=sorted(o,key=lambda x:(s.d.get(x,0),r.random()))[0];s.d[c]=s.d.get(c,0)+1;return c
    def save(s):json.dump(s.d,open(s.f,'w'),indent=0)
def script(n,c,F,H):
    r=random.Random(n);b=B[c];S=F['S'];won=next(w for k,w in((9,'queen'),(5,'rook'),(3,'piece')) if F['won']>=k or k==3);g='a whole '+won;L=[];X=[]
    def say(t,**k):
        assert re.fullmatch(r"[^.?!,]+[.?!]",t),t;L.append(t);X.append(k);return len(L)-1
    h=[q for q in b['hook_m' if F['mate'] else 'hook_w']];P=[None]*len(S);tpl=H.pick(h,r);say(tpl.format(k=NUM[F['k']],g=g,G=g[0].upper()+g[1:],n=won))
    i=say(f"He just moved his {NM[S[0]['p']]}.");P[0]=[i,2];ask=say(H.pick(b['ask'],r));cs=[]
    for j in range(1,len(S),2):
        s=S[j];p=NM[s['p']].capitalize();lead='' if j==1 else 'Then '
        if j>1:p=p.lower()
        t=f"{lead}{p} takes the {NM[s['cap']]}" if s['cap'] else f"{lead}{p} to {s['to'].upper()}"
        if s['promo']:t=f"{lead}{p} becomes a {NM[s['promo']]}"
        i=say(t+('!' if s['mate'] else '.'));P[j]=[i,1 if j==1 else 2]
        if s['mate']:cs.append(say('CHECKMATE!',close=1))
        elif s['chk']:cs.append(say('CHECK.'))
        if j+1<len(S):
            q=S[j+1];last=L[-1]
            t=f"His pawn becomes a {NM[q['promo']]}." if q['promo'] else 'He only has one move.' if q['only'] else 'He takes it.' if q['cap'] and q['to']==s['to'] else f"He grabs the {NM[q['cap']]}." if q['cap'] else ('The king runs.' if q['was'] else 'His king steps aside.') if q['p']==6 else 'He tries to block.' if q['was'] else f"He moves his {NM[q['p']]}."
            i=say(t);P[j+1]=[i,1]
    why=next((WHY[t] for t in WHY if t in F['themes'] and not(t=='sacrifice' and not F['sac'])),MATE_WHY if F['mate'] else WIN_WHY)
    w0=say(b['why'] if b['why'][-1] in '.?!' else b['why']+'.');w1=say(why)
    if not F['mate']:cs.append(say(f"That is {g} up."))
    z=say(H.pick(b['end'],r));return dict(name=n,char=c,lines=L,pins=P,ask=ask,why=[w0,w1],end=z,close=next((i for i,x in enumerate(X) if x.get('close')),w0),F=F)
def config(d):
    """the fixed character format, filled in from the facts"""
    F=d['F'];S=F['S'];n=len(d['lines']);o=lambda e:round(1/(1+math.exp(-max(-1500,min(1500,e))/300)),2);P=d['pins'];lastm=len(S)-1;w0,w1=d['why'];g={5:'+1 ROOK',9:'+1 QUEEN'}.get(5 if 5<=F['won']<9 else F['won'],'+1 PIECE')
    gap={i:.22 for i in range(n)};gap[0]=.3;gap[1]=.45;gap[d['ask']]=1.7;gap[w0]=.15;gap[w1]=.35
    for p in P[2::2]:gap[p[0]]=.4
    if F['mate']:gap[P[lastm][0]]=.5;gap[P[lastm][0]+1]=.7
    a=d['ask'];swing=F['e'][1]-F['e'][0]>=200;notes={}
    if swing:notes[1]=dict(rate='mistake')
    notes[2]=dict(rate='brilliant',big=1) if F['sac'] else dict(rate='great')
    if lastm>1:notes[lastm+1]=dict(big=1) if F['mate'] else dict(rate='best')
    pr=[('tag!',S[0]['to'],'HIS LAST MOVE',(P[0][0],P[0][1],.4),(a,0)),('tag',F['me'],'YOUR MOVE',(a,0),(a,'end',1.5)),('arrow',S[1]['fr'],S[1]['to'],(a,'end',1.55),(P[1][0],P[1][1],.1))]
    K=F['king']
    if F['mate']:pr+=[('path',S[lastm]['to'],K,(w0,0),(w1,'end')),('tag',K,'NO WAY OUT',(w0,0),(w1,'end',.2))]
    else:pr+=[('tag',S[lastm]['to'],g,(w0,0),(n-2,'end',.1))]
    b0=o(F['e'][0]);bar=[(0,b0,'BEHIND' if b0<.35 else 'AHEAD' if b0>.65 else 'EVEN'),((P[0][0],P[0][1],.3),o(F['e'][1]),'HIS MISTAKE' if swing else 'YOUR MOVE'),((a,0),o(F['e'][1]),'YOUR CHANCE'),((P[lastm][0],P[lastm][1],.3),1 if F['mate'] else o(F['e'][2]),'YOU WIN' if F['mate'] else 'WINNING')]
    mus=[(0,(a,0),'calm'),((a,0),(P[1][0],0),'build'),((P[1][0],0),(P[lastm][0],P[lastm][1]) if lastm>1 else (w0,0),'bright')]
    if lastm>1:mus.append(((P[lastm][0],P[lastm][1]),(w0,0),'drop'))
    mus+=[((w0,0),(d['end'],0),'soft'),((d['end'],0),99,'drop')]
    return dict(char=d['char'],side=F['us'],gap=gap,tag={d['close']:'close',d['end']:'close'},sig=[(w0,0)],rage=[d['close']]+([d['ask'],w0] if d['char']=='pawn' else []),mood={d['ask']:.4,w0:.75} if d['char']=='pawn' else {},segs=[dict(at=0,fen=F['fen'],moves=F['moves'],pin=[tuple(p)+((.05,) if i else ()) for i,p in enumerate(P)],key=[2]+([lastm+1] if lastm>1 else []),notes=notes)],props=pr,bar=bar,mus=mus)
def stretches(x,sr,gap=.07):
    """every spoken stretch, split at any pause of 70 ms or more"""
    h=int(.01*sr);e=np.sqrt(np.convolve(np.asarray(x)**2,np.ones(2*h)/(2*h),'same')[::h]);t=max(np.percentile(e,95)*.035,np.percentile(e,8)*2.2);on=e>t;o=[];k=0
    while k<len(on):
        if on[k]:
            m=k
            while m<len(on) and on[m]:m+=1
            o.append([k*.01,m*.01]);k=m
        else:k+=1
    r=[]
    for a,b in o:
        if r and a-r[-1][1]<gap:r[-1][1]=b
        else:r.append([a,b])
    return [q for q in r if q[1]-q[0]>=.05]
def cut(x,sr,L):
    """Best split of the recording into lines: each line should last about as long as its words need, and breaks should fall on the long pauses.
    Returns [(start,end)], the lines whose length is suspicious, and the overall fit."""
    import align
    S=stretches(x,sr);N=len(L);K=len(S);assert K>=N,f'{K} spoken stretches for {N} lines';need=np.array([sum(align.need(w) for w in l.split()) for l in L]);rate=1.;o=None
    G=[S[i+1][0]-S[i][1] for i in range(K-1)];big=np.median(sorted(G)[-(N-1):]) if N>1 else 1
    for it in range(4):
        C=np.full((N+1,K+1),1e9);B=np.zeros((N+1,K+1),int);C[0,0]=0
        for n in range(1,N+1):
            for k in range(n,K-(N-n)+1):
                for m in range(max(n-1,k-9),k):
                    if C[n-1,m]>1e8:continue
                    d=S[k-1][1]-S[m][0];c=C[n-1,m]+5*math.log(d/(need[n-1]*rate))**2+sum(2.2*min(1.5,(g/big))**1.6 for g in G[m:k-1])
                    if k<K:c+=1.6*max(0,1-G[k-1]/big)**2
                    if c<C[n,k]:C[n,k]=c;B[n,k]=m
        p=[];k=K
        for n in range(N,0,-1):m=B[n,k];p.append((S[m][0],S[k-1][1]));k=m
        o=p[::-1];r=float(np.median([(b-a)/q for (a,b),q in zip(o,need)]))
        if abs(r-rate)<.01:break
        rate=r
    D=np.array([b-a for a,b in o]);r=D/need/rate;bad=[(i,L[i],round(float(q),2)) for i,q in enumerate(r) if not .42<q<(3.2 if len(L[i].split())==1 else 2.1)]
    return o,bad,float(np.corrcoef(D,need)[0,1])
def rows(f):
    for r in csv.DictReader(open(f)):yield r['PuzzleId'],r['FEN'],r['Moves'],{ALIAS.get(snake(t),snake(t)) for t in r['Themes'].split()},int(r['Rating'] or 0),int(r['Popularity'] or 0)
if __name__=='__main__':
    os.makedirs('auto',exist_ok=True)
    if sys.argv[1]=='plan':
        N=int(sys.argv[2]);H=Hist();got={c:[] for c in B};done={os.path.basename(p)[:-5] for p in glob.glob('auto/*.json')}|set(open('auto/done.txt').read().split() if os.path.exists('auto/done.txt') else []);no={}
        for i,fen,mv,th,rt,pop in rows(sys.argv[3]):
            if sum(map(len,got.values()))>=N:break
            if i in done or rt>1700 or pop and pop<85:continue
            c=sorted({*owner(th)}&set(os.environ.get('ONLY',' '.join(B)).split()),key=lambda c:len(got[c]))[:1]
            if not c or len(got[c[0]])>=math.ceil(N/6)+1:continue
            F,e=facts(fen,mv,th)
            if e:no[e]=no.get(e,0)+1;continue
            d=script(i,c[0],F,H);got[c[0]].append(d);json.dump(d,open(f'auto/{i}.json','w'),indent=1)
        open('auto/done.txt','a').write(''.join(d['name']+'\n' for l in got.values() for d in l));H.save();sf.eng().quit()
        for c,l in got.items():
            if l:json.dump([d['name'] for d in l],open(f'auto/batch_{c}.json','w'));open(f'auto/batch_{c}.txt','w').write(' ... '.join(q for d in l for q in d['lines']))
        print({c:len(l) for c,l in got.items()},'| turned down:',no)
    else:
        c=sys.argv[2];import align,takes,teach;ds=[json.load(open(f'auto/{n}.json')) for n in json.load(open(f'auto/batch_{c}.json'))];x,sr=align.load(sys.argv[3]);L=[q for d in ds for q in d.get('read',d['lines'])];o,bad,fit=cut(np.asarray(x,float),sr,L);print('lines',len(L),'fit',round(fit,2),'odd lengths:',bad or 'none')
        if bad or fit<.7:sys.exit('recording does not match the script, make a new take')
        k=0;X0=x
        for d in ds:
            m=len(d['lines']);q=[tuple(u) for u in o[k:k+m]];k+=m;x=np.asarray(X0,float)
            # a line corrected after the recording borrows the same words from elsewhere in this take
            for i,(u,v) in enumerate(zip(d['lines'],d.get('read',d['lines']))):
                if u==v:continue
                A,Z=o[L.index(u)];h=.04;p0,p1=q[i];s=np.asarray(X0,float)[int((A-h)*sr):int((Z+h)*sr)].copy();f=int(.02*sr);s[:f]*=np.linspace(0,1,f);s[-f:]*=np.linspace(1,0,f)
                x=np.concatenate([x[:int((p0-h)*sr)],s,x[int((p1+h)*sr):]]);D=(Z-A)-(p1-p0);q=q[:i]+[(p0,p0+Z-A)]+[(y+D,z+D) for y,z in q[i+1:]]
            a,b=q[0][0]-.05,q[-1][1]+.12;n=d['name'];w=wave.open(f'voices/raw/teach_{n}.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((np.clip(x[max(0,int(a*sr)):int(b*sr)],-1,1)*32000).astype('<i2').tobytes());w.close();a=max(0,a)
            takes.T[n]=' ... '.join(d['lines']);teach.FIX[n]={i:(u-a,v-a) for i,(u,v) in enumerate(q)};teach.L[n]=config(d);teach.build(n)
