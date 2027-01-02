"""python3 mkedit.py NAME -> games/gotham_NAME.json in the edit style: best lines only, whole game, board fills the screen, black and white, always moving."""
import sys,json,re,os,subprocess,numpy as np
sys.path.insert(0,'/home/claude/refs/python-chess');import chess,chess.engine,beat,editcut
n=sys.argv[1];P,O,k,m,C,T=editcut.cut(n);G=json.load(open(f'gsrc/{n}.game.json'))
tail=G.get('tail',1.7);stop=round(T+tail,2)
# captions: one to three words at a time
fix=G.get('fix',{});W=[]
for (t,w) in C:
    if not any(c[0]-.03<=0 for c in []):pass
C=[(t,w) for t,w in C]
L=[];
for c,o in zip(P['cuts'],O):
    fa=G.get('fixat',{});ws=[(m(t),fa.get(f'{t:.2f}',w)) for t,w in editcut.json.load(open(f"gsrc/{P['words']}")) if c[0]-.02<=t<c[1]-.0 and m(t) is not None];s=' '.join(w for _,w in ws)
    end=(o['at']+o['len'])/k;L.append((ws,end))
caps=[]
def clean(w):return fix.get(w,w)
for ws,end in L:
    ws=[(t,clean(w)) for t,w in ws if clean(w)]
    i=0
    while i<len(ws):
        j=i+1
        while j<len(ws) and j-i<3 and len(' '.join(w for _,w in ws[i:j+1]))<=17 and ws[j][0]-ws[j-1][0]<.42:j+=1
        g=ws[i:j];e=ws[j][0] if j<len(ws) else end
        caps.append([round(g[0][0],3),round(e,3),[[round(t,3),w.upper()] for t,w in g]]);i=j
# moves on our clock
B=chess.Board(G['fen'],chess960=True);A=[];S=[];F=[B.fen()]
for q in G['moves']:
    san,t=(q if isinstance(q,list) else (q,None));mv=B.parse_san(san);z=B.san(mv);B.push(mv);S.append(z);F.append(B.fen());A.append(None if t is None else (t[0] if isinstance(t,list) else m(t)));assert t is None or A[-1] is not None,(san,t)
A[0]=A[0] or .5;i=0
while i<len(A):
    if A[i] is None:
        j=i
        while j<len(A) and A[j] is None:j+=1
        a,b=A[i-1],A[j] if j<len(A) else stop-.5;c=j-i+1;g=min((b-a)/c,.62)
        for x in range(i,j):A[x]=round(b-(j-x)*g,3) if (b-a)/c<.62 else round(a+(x-i+1)*g,3)
        i=j
    else:i+=1
for i in range(1,len(A)):assert A[i]>A[i-1]+.03,(S[i-1],S[i],A[i-1],A[i])
en=chess.engine.SimpleEngine.popen_uci(os.environ.get('STOCKFISH','/home/claude/refs/sf11/src/stockfish'));ev=[];ck=f'gsrc/{n}.eval.json'
if os.path.exists(ck):ev=json.load(open(ck))
if len(ev)!=len(F):
    ev=[]
    for f in F:
        b=chess.Board(f.split()[0]+' '+f.split()[1]+' - - 0 1')
        if b.is_checkmate():ev.append([1. if b.turn==chess.BLACK else 0.,'M']);continue
        s=en.analyse(b,chess.engine.Limit(depth=18))['score'].white();cp=s.score(mate_score=100000);ev.append([round(1/(1+10**(-max(-1500,min(1500,cp))/400)),3) if abs(cp)<90000 else (1. if cp>0 else 0.),f'M{abs(s.mate())}' if s.is_mate() else f'{cp/100:+.1f}'])
    json.dump(ev,open(ck,'w'))
en.quit();print('eval',' '.join(e[1] for e in ev))
def t_(x,end=0):
    if isinstance(x,list):return min(x[0],stop)
    u=m(x)
    if u is not None:return u
    if end:return round(max([0]+[(c['at']+c['len'])/k for c in O if c['B']<=x+.05]),3)
    return round(min([stop]+[c['at']/k for c in O if c['A']>=x-.15]),3)
def ab(q):
    q=dict(q);q['a']=round(t_(q['a'])+q.pop('da',0),3);q['b']=round(t_(q['b'],1)+q.pop('db',0) if 'b' in q else q['a']+q.pop('d'),3);assert q['b']>q['a'],q;return q
notes={};
for i,nt in G.get('notes',{}).items():notes[i]=nt
fc=[ab(q) for q in G['faces']]
E=dict(caps=caps,faces=fc,stamps=[ab(q) for q in G['stamps']],jail=[[round(t_(a)+(d or 0),3),*r] for a,d,*r in G.get('jail',[])],fx=[ab(q) for q in G.get('fx',[])],shots=[ab(q) for q in G.get('shots',[])],bar=[[0,*ev[0]]]+[[a,*e] for a,e in zip(A,ev[1:])],plates=G['plates'],sig=G.get('sig','ENVYCHESS'),cover=G.get('front'),outro=[ab(q) for q in G.get('outro',[])])
if G.get('tally'):E['tally']=dict(t=G['tally']['t'],at=[a for a,z,i in zip(A,S,range(999)) if i>=G['tally']['from'] and i%2==G['tally']['side'] and '+' in z])
for q in E['fx']:
    for kk in('g','coffee','shoes'):
        if kk in q:q[kk]=round(t_(q[kk]),3)
if G.get('art'):
    import base64,cv2 as _c
    E['art']={}
    for a,f in G['art'].items():
        z=_c.imread(f'art/players/{f}.png',-1);z=(z[...,:3]*(z[...,3:]/255.)).astype('uint8') if z.shape[2]==4 else z;h=1300/z.shape[0];z=_c.resize(z,None,fx=h,fy=h,interpolation=_c.INTER_AREA);E['art'][a]='data:image/jpeg;base64,'+base64.b64encode(_c.imencode('.jpg',z,[1,90])[1]).decode()
# owner 2027-01-01: everyone in the video has their own character from the archive, and every item is one we drew
_P=json.load(open('art/players/players.json'))
for a,f in (G.get('art') or {}).items():assert any(f+'.png' in(q.get('white'),q.get('black')) for q in _P.values()),f'{f}: no character in art/players/players.json. Make one before building this video'
for a in G.get('items',[]):assert os.path.exists(f'art/items/{a}.png'),f'{a}: draw this item in our style first (items.py)'
for a in G.get('items',[]):
    import base64;E.setdefault('art',{})[a]='data:image/png;base64,'+base64.b64encode(open(f'art/items/{a}.png','rb').read()).decode()
sec=[];sl=sorted([(t_(a)+(d or 0),kd) for a,d,kd in G['music']],key=lambda q:q[0]);sl=[q for i,q in enumerate(sl) if i+1==len(sl) or sl[i+1][0]-q[0]>.3]
for i,(a,kd) in enumerate(sl):
    b=sl[i+1][0] if i+1<len(sl) else stop
    if kd!='off':sec.append([round(a,3),round(b,3),kd])
hero=[s for s,p in chess.Board(F[0]).piece_map().items() if p.symbol()=='K'][0]
N=f'gotham_{n}'
seg=dict(t0=0,fen=G['fen'],moves=' '.join(S),T=A,notes=notes,hero=chess.square_name(hero))
faces=[[q['a'],q['b']] for q in fc]
d=dict(name=N,side='w',hud='',kicker='',title='',hook=[],segs=[seg],stop=stop,caps=[[0,'']],flashes=[],props=[ab(q) for q in G.get('props',[])],zooms=[],audio=f'voices/{N}.wav',credit='',cover=G['cover'],world=G.get('world','creator'),dragon=False,face=faces,T=[0],moves='',calls=[],edit=E,music=dict(track=__import__('music').CREATORS[G.get('creator','gotham')],sections=sec))
st=sorted(E['stamps'],key=lambda q:q['a']) # a sign is up long enough to read, and never two at once
for i,q in enumerate(st):
    lim=st[i+1]['a']-.05 if i+1<len(st) else stop
    q['b']=round(min(lim,max(q['b'],q['a']+1.25)),3)
if G['fen'].split()[0]!='rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR':assert any(q['a']<=A[0] and q['b']>=A[0]-.1 and q['b']-q['a']>=2.5 for q in st),'unusual starting position: put a sign up until the first move, at least 2.5 s'
cd=[f for f in E['fx'] if f['k']=='card'] # every card is up long enough to be read
for p,q in zip(cd,cd[1:]):
    if q['a']-p['b']<1.5:q['a']=round(max(q['a'],p['a']+.72),3);p['b']=q['a']
if G.get('duo'):d['duo']=G['duo'];d['plates']=[[p[0],p[1],p[2]] for p in sorted(G['plates'],key=lambda p:p[2],reverse=True)]
if G.get('win'):d['fall']=E['fall']=round(t_(G['fall']),3);E['win']=G['win']
d['env']=beat.envelope(d['audio']);json.dump(d,open(f'games/{N}.json','w'));open(f'gsrc/{N}.txt','w').write(G['caption'])
# his camera, cut and sped up with his words
if os.environ.get('NO_FACES'):print(N,'length',stop);sys.exit()
os.makedirs(f'out/face_{N}',exist_ok=True);[os.remove(f'out/face_{N}/{f}') for f in os.listdir(f'out/face_{N}')]
def inv(u):
    for c in reversed(O):
        if u*k>=c['at']-1e-6:
            i=int(np.searchsorted(c['map'],min(u*k-c['at'],c['len'])));return c['A']+min(i,len(c['map'])-1)/100
import cv2
cap=cv2.VideoCapture(f"gsrc/{P['src']}.mp4");fps=cap.get(5)
for i,q in enumerate(fc):
    x,y,w,h=q.get('crop') or G['cam'];src=q.get('src');nf=int((q['b']-q['a'])*30)+1;last=-1;fr=None
    t0=src if src is not None else inv(q['a']+.02);cap.set(cv2.CAP_PROP_POS_FRAMES,int(t0*fps));pos=int(t0*fps)
    for j in range(nf):
        want=int((src+j/30*k if src is not None else inv(q['a']+j/30+.01))*fps)
        if fr is None or want<pos-1 or want>pos+90:cap.set(cv2.CAP_PROP_POS_FRAMES,want);pos=want
        while pos<=want:
            ok,z=cap.read();pos+=1
            if ok:fr=z
        cv2.imwrite(f'out/face_{N}/{i}_{j:04d}.jpg',cv2.resize(fr[y:y+h,x:x+w],None,fx=q.get('s',1.),fy=q.get('s',1.),interpolation=cv2.INTER_CUBIC),[1,90])
print(N,'length',stop,'moves',len(S));print(' '.join(f'{s}@{t:.1f}' for s,t in zip(S,A)))
