"""python3 readboard.py VIDEO START END [fps] -> positions he shows, with the second each appears (his recap layout, 1280x720).
Prints: second, FEN placement, and the move when one legal move explains the change."""
import sys,subprocess,numpy as np,cv2,os,pickle
sys.path.insert(0,'/home/claude/refs/python-chess');import chess
D=os.path.dirname(os.path.abspath(__file__));N=40
def frames(v,a,b,fps):
    q=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=codec_name','-of','csv=p=0',v],capture_output=True,text=True).stdout.strip()
    p=subprocess.Popen(['ffmpeg','-v','error']+(['-c:v','libdav1d'] if q=='av1' else [])+['-ss',str(a),'-to',str(b),'-i',v,'-vf',f'fps={fps},scale=1280:720,crop=720:720:46:0','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE);k=0
    while 1:
        r=p.stdout.read(720*720*3)
        if len(r)<720*720*3:break
        yield a+k/fps,np.frombuffer(r,np.uint8).reshape(720,720,3);k+=1
def grid(f):
    """board edges from the color steps between squares"""
    g=cv2.cvtColor(f,cv2.COLOR_BGR2LAB).astype(np.float32);dx=np.abs(np.diff(g[...,0],axis=1)).mean(0);dy=np.abs(np.diff(g[...,0],axis=0)).mean(1)
    best=max(((sum(dx[int(round(x+s*i))] for i in range(1,8)),x,s) for s in np.arange(86,92,.1) for x in np.arange(0,18,.5) if x+s*8<719),key=lambda q:q[0]);s=best[2]
    y=max(((sum(dy[int(round(y+s*i))] for i in range(1,8)),y) for y in np.arange(-6,14,.5)),key=lambda q:q[0])[1];return best[1],y,s
def cell(f,G,r,c):
    x,y,s=G;x0=int(round(x+c*s));y0=max(0,int(round(y+r*s)));q=f[y0:int(round(y+(r+1)*s)),x0:int(round(x0+s))];q=cv2.resize(q,(N,N),interpolation=cv2.INTER_AREA).astype(np.int16);mn,mx=q.min(2),q.max(2)
    return ((mn>228).astype(np.float32)-((mx<125)&(mx-mn<34)).astype(np.float32))[2:-2,2:-2]
def feat(m):m=cv2.GaussianBlur(m,(0,0),1.1);return m
def read(f,G,T):
    o=[]
    for r in range(8):
        for c in range(8):
            m=cell(f,G,r,c);a=np.abs(m).mean()
            if a<.05:o.append('.');continue
            v=feat(m).ravel();o.append(max(((float(v@t/np.linalg.norm(v)/np.linalg.norm(t)),k) for k,ts in T.items() for t in ts))[1])
    return ''.join(o)
def learn(f,G):
    T={};rows=['rnbqkbnr','pppppppp','','','','','PPPPPPPP','RNBQKBNR']
    for r,row in enumerate(rows):
        for c,k in enumerate(row):T.setdefault(k,[]).append(feat(cell(f,G,r,c)).ravel())
    return T
def fen(s,flip=False):
    s=s[::-1] if flip else s;return '/'.join(''.join(x) for x in [__import__('re').sub(r'\.+',lambda m:str(len(m[0])),s[i:i+8]) for i in range(0,64,8)])
def link(a,b,n=1):
    """the legal moves (up to n) that turn placement a into b, for either side to move"""
    for turn in('w','b'):
        B=chess.Board(f'{a} {turn} KQkq - 0 1');Q=[(B,[])]
        for _ in range(n):
            Z=[]
            for x,p in Q:
                for m in list(x.legal_moves):
                    y=x.copy();s=y.san(m);y.push(m);w=p+[s]
                    if y.board_fen()==b:return turn,w
                    Z.append((y,w))
            Q=Z
    return None
if __name__=='__main__':
    v,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]);fps=float(sys.argv[4]) if len(sys.argv)>4 else 10;T,G=pickle.load(open(D+'/gsrc/pieces.pkl','rb'));L=None;prev=None;run=0;O=[]
    for t,f in frames(v,a,b,fps):
        s=read(f,G,T);run=run+1 if s==prev else 1;prev=s
        if run==2 and s!=L and 'k' in s and 'K' in s:
            F=fen(s);kr=s.index('k')//8;O.append((round(t-1/fps,2),s));L=s
    flip=O and O[0][1].index('K')//8<O[0][1].index('k')//8 and sum(k.isupper() for k in O[0][1][:32])>sum(k.isupper() for k in O[0][1][32:]);p=None
    print('side','b' if flip else 'w')
    for t,s in O:
        F=fen(s,flip);m=link(p,F,2) if p else None;print(f'{t:8.2f} {F:60s}',(m[0]+' '+' '.join(m[1])) if m else '');p=F
