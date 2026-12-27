"""What he draws on the board: orange arrows (straight, and L shaped for knights) and red squares, with the second each appears and goes.
marks(video,a,b,flip_from) -> [[kind,from,to,t0,t1]..]  kind 'a' arrow, 'r' marked square"""
import os,json,pickle,numpy as np,cv2,readboard as rb
Z=360
def sq(c,r,fl):return 'abcdefgh'[7-c if fl else c]+str(r+1 if fl else 8-r)
def geo(x,y,s,a,b):
    P=lambda c,r:np.array([x+(c+.5)*s,y+(r+.5)*s]);A,B=P(*a),P(*b);dx,dy=b[0]-a[0],b[1]-a[1];m=np.zeros((Z,Z),np.uint8);w=.11*s
    kn=sorted((abs(dx),abs(dy)))==[1,2]
    pts=[A,P(a[0],b[1]) if abs(dy)==2 else P(b[0],a[1]),B] if kn else [A,B]
    u=(pts[1]-pts[0]);u=u/np.linalg.norm(u);p=pts[0]+u*.36*s;v=pts[-1]-pts[-2];v=v/np.linalg.norm(v);h=B-v*.36*s;q=[p]+pts[1:-1]+[h]
    for i,(c,d) in enumerate(zip(q,q[1:])):
        e=(d-c)/max(1e-6,np.linalg.norm(d-c));n=np.array([-e[1],e[0]])*w;d2=d+e*w if i<len(q)-2 else d
        cv2.fillPoly(m,[np.round(np.array([c+n,d2+n,d2-n,c-n])*8).astype(np.int32)],1,shift=3)
    n=np.array([-v[1],v[0]])*.26*s;cv2.fillPoly(m,[np.round(np.array([h+n,B,h-n])*8).astype(np.int32)],1,shift=3);return m
def bank(G):
    x,y,s=[q*Z/720 for q in G];L=[]
    for a in range(64):
        for b in range(64):
            A,B=(a%8,a//8),(b%8,b//8);dx,dy=abs(B[0]-A[0]),abs(B[1]-A[1])
            if a!=b and (dx==0 or dy==0 or dx==dy or sorted((dx,dy))==[1,2]):L.append((A,B,geo(x,y,s,A,B)))
    M=np.stack([m.ravel() for _,_,m in L]).astype(np.float32);return L,M,M.sum(1)
def see(f,G,BK):
    g=cv2.resize(f,(Z,Z),interpolation=cv2.INTER_AREA);h=cv2.cvtColor(g,cv2.COLOR_BGR2HSV);H,S,V=h[...,0],h[...,1],h[...,2];o=((S>140)&(H>=11)&(H<=22)&(V>165)).astype(np.uint8);out=set()
    x,y,s=[q*Z/720 for q in G]
    for r in range(8):
        for c in range(8):
            y0,x0=int(max(0,y+r*s)),int(x+c*s);q=slice(y0+2,int(y+(r+1)*s)-2),slice(x0+2,int(x+(c+1)*s)-2);red=(((H[q]<8)|(H[q]>174))&(S[q]>110)&(V[q]>170))
            if red.mean()>.33:out.add(('r',(c,r),(c,r)))
    if o.sum()>60:
        L,M,N=BK;v=o.ravel().astype(np.float32);left=v.copy()
        for _ in range(12):
            cov=M@v/N;new=M@left;sc=np.where((cov>.74)&(new/N>.45),new-1.5*(1-cov)*N,0);k=int(sc.argmax())
            if sc[k]<70:break
            out.add(('a',L[k][0],L[k][1]));d=cv2.dilate(L[k][2],np.ones((5,5),np.uint8)).ravel();left[d>0]=0
    return out
def marks(v,a,b,flip_from=None,fps=10):
    c=f'gsrc/{os.path.basename(v)[:-4]}_{a:.1f}_{b:.1f}.marks.json'
    if os.path.exists(c):return json.load(open(c))
    T,G=pickle.load(open('gsrc/pieces.pkl','rb'));BK=bank(G);on={};O=[];pf=None;cur=set();prev=set()
    for t,f in rb.frames(v,a,b,fps):
        q=f[4::8,4::8].astype(np.int16)
        if pf is None or np.abs(q-pf).max()>20:
            fl=flip_from is not None and t>=flip_from;cur={(k,sq(*x,fl),sq(*y,fl)) for k,x,y in see(f,G,BK)};pf=q
        real=cur&(prev|set(on))
        for m in real:
            if m not in on:on[m]=[t-1/fps,t]
            on[m][1]=t
        for m in [m for m in on if t-on[m][1]>.25]:
            x,y=on.pop(m);O.append([*m,round(x,2),round(y+1/fps,2)])
        prev=cur
    O+=[[*m,round(x,2),round(y,2)] for m,(x,y) in on.items()];O=sorted([o for o in O if o[4]-o[3]>.25],key=lambda o:o[3]);json.dump(O,open(c,'w'));return O
if __name__=='__main__':
    import sys
    p=json.load(open(f'gsrc/{sys.argv[1]}.full.json'));O=marks(f"gsrc/{p['src']}.mp4",p.get('read_from',p['span'][0]),p['span'][1],p.get('flip_from'))
    print(sys.argv[1],len(O));print(' '.join(f'{k}:{x}{"" if k=="r" else "-"+y}@{t:.1f}-{u:.1f}' for k,x,y,t,u in O))
