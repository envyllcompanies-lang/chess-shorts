"""python3 full.py PLAN -> the WHOLE game as he shows it: every position, line he tests and jump back, at his own moments, up to 3 minutes.
gsrc/PLAN.full.json: src, name, side, span [a,b] of his video, cuts [[a,b]..] (only talk while the board stands still), duo, world, kicker, title, caption, cover,
 notes [[san, second in his video, {rate,big,call}]..], extra [[san, second]..] (a line he says but does not show), calls, face (optional; else chosen where the board rests), flip_from."""
import sys,os,json,re,subprocess,numpy as np,cv2,pickle
sys.path.insert(0,'/home/claude/refs/python-chess');import chess,readboard as rb,gotham,beat
CAP=178.0
_l0=rb.link
def _ep(a,b,n=1):
    z=_l0(a,b,n)
    if z:return z
    for tn,r,q in(('w',4,5),('b',3,2)):
        for f in range(8):
            B=chess.Board(f'{a} {tn} KQkq - 0 1');B.ep_square=chess.square(f,q)
            if B.piece_at(chess.square(f,r))!=chess.Piece(1,tn=='b'):continue
            for m in list(B.generate_legal_ep()):
                y=B.copy();s=y.san(m);y.push(m)
                if y.board_fen()==b:return tn,[s]
    return None
rb.link=_ep
def positions(v,a,b,flip_from,fps=30):
    c=f'gsrc/{os.path.basename(v)[:-4]}_{a:.1f}_{b:.1f}.pos.json'
    if os.path.exists(c):return json.load(open(c))
    T,G=pickle.load(open('gsrc/pieces.pkl','rb'));O=[];p=None;run=0;L=None;E=[]
    pf=None;s=None
    for t,f in rb.frames(v,a,b,fps):
        q=f[4::8,4::8].astype(np.int16)
        if pf is None or np.abs(q-pf).max()>26:s=rb.read(f,G,T);pf=q
        run=run+1 if s==p else 1;p=s
        if run==2 and s!=L and 'k' in s and 'K' in s:O.append([round(t-1/fps,2),rb.fen(s,flip_from is not None and t>=flip_from)]);L=s
    json.dump(O,open(c,'w'));return O
def bars(v,a,b,fps=4):
    p=subprocess.Popen(['ffmpeg','-v','error','-c:v','libdav1d','-ss',str(a),'-to',str(b),'-i',v,'-vf',f'fps={fps},crop=16:700:22:8,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE);k=0;o=[]
    while len(r:=p.stdout.read(16*700))==16*700:
        g=np.frombuffer(r,np.uint8).reshape(700,16).mean(1);w=float((g>170).mean());d=float(((g>45)&(g<90)).mean());o.append((a+k/fps,w if w+d>.85 else None));k+=1
    return o
def pieces(f):return sum(c.isalpha() for c in f)
def clean(O):
    """a highlighted square can hide one piece for a moment: such a position is not real"""
    i=1
    while i<len(O)-1:
        a,b,c=O[i-1][1],O[i][1],O[i+1][1]
        x,y=(rb.link(a,b,1),rb.link(a,c,1)) if O[i+1][0]-O[i][0]<.22 else(0,0)
        if x and y and x[0]==y[0] and x[1][0][0]==y[1][0][0] and x[1][0][0] in'QRBK':del O[i];continue # caught mid slide on the way to its square
        if (a==c and O[i+1][0]-O[i][0]<.35 or (a==c or rb.link(a,c,1)) and pieces(b)==pieces(a)-1) and not rb.link(a,b,1):
            del O[i]
            if O[i][1]==O[i-1][1]:del O[i]
        else:i+=1
    return O
def link(a,b,turn):
    for n in(1,2,3):
        for tn in([turn] if turn else ['w','b']):
            B=chess.Board(f'{a} {tn} KQkq - 0 1');Q=[(B,[])]
            for d in range(n):
                Z=[]
                for x,p in Q:
                    for m in list(x.legal_moves):
                        y=x.copy(stack=False);s=x.san(m);y.push(m)
                        if d==n-1 and y.board_fen()==b:return tn,p+[s]
                        if d<n-1:
                            # only paths whose changed squares still make sense
                            Z.append((y,p+[s]))
                Q=Z
                if len(Q)>1400:
                    k=chess.Board(f'{b} w - - 0 1').piece_map();Q=sorted(Q,key=lambda q:sum(q[0].piece_map().get(s)!=k.get(s) for s in chess.SQUARES))[:260]
    return None
def bridge(v,O,ff):
    """he holds the arrow key and the moves fly by: where two resting positions do not connect, read every single frame between them and find the moves"""
    T=None;R=[O[0]];seen={O[0][1]}
    for (t0,a),(t1,b) in zip(O,O[1:]):
        if t1-t0<1.6 and b not in seen and not link(a,b,None):
            if T is None:T,G=pickle.load(open('gsrc/pieces.pkl','rb'))
            Q=[];p=a
            for t,f in rb.frames(v,max(0,t0-.02),t1+.05,30):
                s=rb.fen(rb.read(f,G,T),ff is not None and t>=ff)
                if s!=p and s.count('k')==1 and s.count('K')==1:Q.append((round(t,2),s));p=s
            # longest legal chain from a to b through those frames
            N=[(t0,a)]+Q+[(t1,b)];best={0:[]};
            for i in range(len(N)):
                if i not in best:continue
                for j in range(i+1,min(len(N),i+9)):
                    z=link(N[i][1],N[j][1],None)
                    if not z or len(z[1])>2:continue
                    o=best[i]+[j]
                    if j not in best or len(o)>len(best[j]):best[j]=o
            if len(N)-1 in best:
                ch=[N[k] for k in best[len(N)-1][:-1]];print('bridged',t0,t1,len(ch));R+=[(t,s) for t,s in ch]
            else:print('NOT BRIDGED',t0,t1)
        R.append((t1,b));seen.add(b)
    return [list(x) for x in R]
def build(name):
    p=json.load(open(f'gsrc/{name}.full.json'));v=f"gsrc/{p['src']}.mp4";a,b=p['span'];n='gotham_'+p['name'];cuts=sorted(p.get('cuts',[]))
    keep=[];x=a
    for c,d in cuts:keep.append([x,c]);x=d
    keep.append([x,b]);tot=sum(d-c for c,d in keep);tail=p.get('tail',1.6);stop=round(tot+tail,2);assert stop<=CAP,(stop,'over 3 minutes')
    def m(t,edge=None):
        o=0
        for c,d in keep:
            if t<c:return round(o,2) if edge else None
            if t<=d:return round(o+t-c,2)
            o+=d-c
        return round(tot,2)+(t-b if edge=='tail' else 0) if edge else None
    O=clean([q for q in positions(v,p.get('read_from',a),b,p.get('flip_from')) if q[1].count('k')==1 and q[1].count('K')==1 and max(q[1].count('P'),q[1].count('p'))<9]);O=bridge(v,O,p.get('flip_from'));seq=[]
    # every position he shows, on our clock; what changed inside a cut is there when we come back
    # moves he played while a cut was running are still shown, quickly, right before the cut: the game stays whole
    grp={}
    for t,f in O:
        if m(t) is None and a<=t:grp.setdefault(m(t,1),[]).append(t)
    wh={}
    for u,g in grp.items():
        for i,t in enumerate(g):wh[t]=u-(len(g)-1-i)*.17
    for t,f in O:
        u=round(wh.get(t,m(t,1)),2)
        if seq:u=max(u,round(seq[-1][0]+(.05 if t in wh else 0),2))
        if seq and u-seq[-1][0]<.02:seq[-1]=[u,f]
        elif not seq or f!=seq[-1][1]:seq.append([u,f])
    segs=[];turn=None;cur=None;last=None
    def new(t,f,tn):return dict(t0=t,fen0=f,turn=tn,moves=[],T=[])
    i=0;flip=lambda c:'b' if c=='w' else 'w';lk={}
    def l1(x,y,tn):
        k=(x,y,tn)
        if k not in lk:lk[k]=rb.link(x,y,1) if tn is None else next((z for z in [rb.link(x,y,1)] if z and z[0]==tn),None)
        return lk[k]
    hist=[]
    while i<len(seq):
        t,f=seq[i]
        if last and (not hist or hist[-1]!=last):hist.append(last)
        if cur is None:cur=new(0,f,None);segs.append(cur);last=f;i+=1;continue
        if f==last:i+=1;continue
        L=None;j=i
        for q in range(i,min(i+10,len(seq))): # pieces caught mid slide come before the real position
            if seq[q][0]-t>1.2:break
            L=l1(last,seq[q][1],turn)
            if L:j=q;break
        if not L:
            for q in range(i,min(i+3,len(seq))):
                if seq[q][0]-t>.5:break
                if seq[q][1] in hist[-8:]:break # he took moves back: a jump, not new moves
                z=link(last,seq[q][1],turn)
                if z and not(len(z[1])==3 and z[1][0][-2:]==z[1][2][-2:]):L=z;j=q;break
        t,f=seq[j]
        if L:
            if cur['turn'] is None:cur['turn']=L[0]
            k=len(L[1]);lo=(cur['T'][-1] if cur['T'] else cur['t0'])+.05;g=min(.2,max(.05,(t-lo)/k));base=max(t,lo+.01)
            for z,w in enumerate(L[1]):cur['moves'].append(w);cur['T'].append(round(base-(k-1-z)*g,2))
            turn=L[0] if k%2==0 else flip(L[0]);last=f;i=j+1
        else:
            j=i # where the board comes to rest
            while j+1<len(seq) and seq[j+1][0]-seq[j][0]<.12:j+=1
            f=seq[j][1];turn=None;cur=new(t,f,None);segs.append(cur);last=f;i=j+1
    k=1
    while k<len(segs)-1: # half a take back is not a position
        if not segs[k]['moves'] and segs[k+1]['t0']-segs[k]['t0']<.4:segs[k+1]['t0']=segs[k]['t0'];del segs[k]
        else:k+=1
    for s,t in p.get('extra',[]):cur['moves'].append(s);cur['T'].append(m(t,'tail'))
    N=p.get('notes',[]);used=0;S=[]
    for q in segs:
        tn=q['turn'] or 'w';B=chess.Board(f"{q['fen0']} {tn} KQkq - 0 1");o=[];nt={}
        for i,(s,t) in enumerate(zip(q['moves'],q['T'])):
            mv=B.parse_san(s);z=B.san(mv);B.push(mv);o.append(('' if o else '')+z)
            for ns,nt_,d in N:
                if ns.rstrip('+#')==z.rstrip('+#') and abs(m(nt_,'tail')-t)<.45:nt[str(i+1)]=d;used+=1
        for i in range(1,len(q['T'])):
            if q['T'][i]<=q['T'][i-1]:q['T'][i]=round(q['T'][i-1]+.06,2)
        S.append(dict(t0=q['t0'],fen=f"{q['fen0']} {tn} KQkq - 0 1",moves=' '.join(o),T=q['T'],notes=nt,hero=chess.square_name(chess.Board(f"{q['fen0']} w - - 0 1").king(True))))
    if used<len(N):print('NOTE WITHOUT A MOVE',used,len(N))
    # honest ratings from Stockfish on every move that has room to be seen; his own calls (notes) win
    import rate
    for k,q in enumerate(S):
        ms=q['moves'].split()
        if not ms:continue
        for i,(r,t) in enumerate(zip(rate.rates(q['fen'],ms),q['T'])):
            g=(q['T'][i+1] if i+1<len(ms) else S[k+1]['t0'] if k+1<len(S) else stop)-t;nt=q['notes'].setdefault(str(i+1),{})
            if 'rate' not in nt and r and r!='mate':
                if r in('blunder','brilliant') and g<.9:r=dict(blunder='mistake',brilliant='great')[r]
                if g>=(1.0 if r in('best','excellent') else .3) and not(r=='best' and i<8 and k==0):nt['rate']=r
            if nt.get('rate') in('blunder','brilliant') and g>=.9:nt['big']=1
            if not nt:del q['notes'][str(i+1)]
        print('ratings',' '.join(f"{ms[int(i)-1]}:{n['rate']}" for i,n in q['notes'].items() if n.get('rate')))
    # jumps back: which moves to run backwards
    seen={};loc=None
    for k,q in enumerate(S):
        B=chess.Board(q['fen']);ps=[B.board_fen()]
        for w in q['moves'].split():B.push_san(w);ps.append(B.board_fen())
        if k:
            nx=min(q['T'][0]-.34 if q['T'] else 1e9,S[k+1]['t0'] if k+1<len(S) else stop);c=seen.get(ps[0],[]);z=max((x for x in c if x[0]==loc[0] and x[1]<loc[1]),default=None,key=lambda x:x[1])
            d=round(min(.9,.3+.12*(loc[1]-z[1]),nx-q['t0']),2) if z else 0
            if z and d>=.2:q['back']=dict(seg=z[0],a=loc[1],b=z[1],d=d)
            print('stretch',k,'at',q['t0'],'back' if z else 'jump ahead',q.get('back'))
        loc=(k,len(ps)-1) if q['moves'] or not(k and z) else z
        for i,x in enumerate(ps):seen.setdefault(x,[]).append((k,i))
    # his arrows and marked squares, on our clock
    import marks;A=[]
    for kd,x,y,t0,t1 in marks.marks(v,p.get('read_from',a),b,p.get('flip_from')):
        for (c,d),o in zip(keep,np.cumsum([0]+[d-c for c,d in keep])):
            u,w=max(c,t0),min(d,t1)
            if w-u>.25:A.append(dict(p='arrow' if kd=='a' else 'spot',a=round(float(o+u-c),2),b=round(float(o+w-c)+.2,2),**({'from':x,'to':y} if kd=='a' else {'on':[x]})))
    print('arrows',sum(q['p']=='arrow' for q in A),'marked squares',sum(q['p']=='spot' for q in A))
    E=[];lv=None
    for t,w in bars(v,a,b):
        u=m(t)
        if u is None or w is None:continue
        w=w if p.get('side','w')=='w' else 1-w
        if lv is None or abs(w-lv)>.035:E.append([u,round(min(1,max(.02,w)),3),'']);lv=w
    # where the board rests, his face
    F=p.get('face')
    if not F:
        ch=sorted({t for q in S for t in q['T']}|{q['t0'] for q in S}|{stop}|{x for q in A for x in(q['a'],q['b'])});F=[];le=-3.8;edges=[sum(d-c for c,d in keep[:i]) for i in range(len(keep)+1)]
        for x,y in zip(ch,ch[1:]):
            if any(q['a']<(x+y)/2<q['b'] for q in A):continue # never over something he is drawing
            s=max(x+(.35 if any(abs(q['b']-x)<.01 for q in A) else 1.1),le+8.0)
            while y-s>2.6 and s<tot-3:
                e=min(s+3.0,y-.7);k=[z for z in edges if s<z<e]
                if k:
                    if k[0]-s>1.8:e=k[0]-.03
                    else:s=k[0]+.05;e=min(s+3.0,y-.7)
                    k=[z for z in edges if s<z<e]
                    if k:e=k[0]-.03
                if e-s>1.6:F.append([round(s,2),round(e,2)]);le=e;s=e+8.0
                else:break
    W=[]
    for t,w in gotham.words(p['src'],p.get('fix',{})):
        u=m(t)
        if u is not None and w and a<=t<b-.12 and not any(c-.06<=t<d for c,d in cuts):W.append((u,w))
    C=gotham.caps(W,tot);C.append([round(tot,2),''])
    for x,z in p.get('say',{}).items():
        k=m(float(x));C=[[c,z] if abs(c-k)<.12 else [c,q] for c,q in C]
    fl=';'.join(f'[0:a]atrim={c}:{d},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={d-c-.02:.3f}:d=0.02[a{i}]' for i,(c,d) in enumerate(keep))
    hd=gotham.HD+p['src']+'.mp4';src=hd if os.path.exists(hd) else v
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-filter_complex',fl+';'+''.join(f'[a{i}]' for i in range(len(keep)))+f'concat=n={len(keep)}:v=0:a=1,apad=whole_dur={stop+.2}[o]','-map','[o]','-ac','1','-ar','48000',f'voices/{n}.wav'],check=True)
    inv=lambda u:next(c+u-o for (c,d),o in zip(keep,np.cumsum([0]+[d-c for c,d in keep])) if u<=o+d-c+1e-6)
    FS=[[round(float(inv(x)),3),round(float(inv(y-.001)),3)] for x,y in F]
    if not os.environ.get('NO_FACES'):gotham.faces(n,p['src'],0,FS,p.get('facecam'))
    d=dict(name=n,side=p.get('side','w'),hud='',kicker=p['kicker'],title=p['title'],hook=[],segs=S,stop=stop,caps=sorted(C),flashes=[],props=A+p.get('props',[]),plates=p.get('plates'),zooms=[],audio=f'voices/{n}.wav',credit='',cover=p['cover'],eval=E,duo=p['duo'],world=p['world'],face=F,face_src=[p['src'],FS,p.get('facecam')],T=[0],moves='',calls=[[m(t,'tail'),m(t,'tail')+2.4,*c] for t,*c in p.get('calls',[])])
    if p.get('fall'):d['fall']=m(p['fall'],'tail')
    import evalbar;evalbar.put(d,n);evalbar.confirm(d,n,{q[0] for q in p.get('notes',[]) if q[2].get('rate')})
    d['env']=beat.envelope(d['audio']);json.dump(d,open(f'games/{n}.json','w'));open(f'gsrc/{n}.txt','w').write(p['caption'])
    print(n,'length',stop,'| stretches',len(S),'| moves shown',sum(len(q['T']) for q in S),'| face shots',len(F),F);return S
if __name__=='__main__':
    for q in build(sys.argv[1]):print(q['t0'],q['fen'].split()[0][:30],list(zip(q['moves'].split(),q['T'])))
