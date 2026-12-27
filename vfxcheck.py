"""python3 vfxcheck.py FILE: flashes, clipped highlights, movement"""
import sys,cv2,numpy as np
c=cv2.VideoCapture(sys.argv[1]);L=[];R=[];clip=[];dk=[];mv=[];p=None
while 1:
    ok,f=c.read()
    if not ok:break
    s=cv2.resize(f,(108,192),interpolation=cv2.INTER_AREA).astype(np.float32)/255;b,g,r=cv2.split(s);L.append((.2126*r**2.2+.7152*g**2.2+.0722*b**2.2).ravel());R.append(float(((r>.75)&(g<.35)&(b<.4)).mean()));clip.append(float((s.min(2)>.93).mean()));dk.append(float((L[-1]<.012).mean()));q=cv2.resize(f,(270,480));mv.append(0 if p is None else float(cv2.absdiff(q,p).mean()));p=q
A=np.array(L);n=len(A);ev=[];last=0
for i in range(2,n):
    d=A[i]-A[i-2];lo=np.minimum(A[i],A[i-2])<.8;up=((d>.1)&lo).mean();dn=((d<-.1)&lo).mean();s=1 if up>.25 else -1 if dn>.25 else 0
    if s and s!=last:ev.append(i/30);last=s
ev=np.array(ev);w=[(t,int(((ev>=t)&(ev<t+1)).sum())/2) for t in ev]
print('big flashes in any one second, worst:',max([x[1] for x in w] or [0]),'| more than 3 at',sorted({round(float(x[0]),1) for x in w if x[1]>3}));print('all big changes at',[round(float(x),2) for x in ev])
rs=np.array(R);print('frames with red over a quarter of the picture:',int((rs>.25).sum()),'full red at',sorted({round(i/30,1) for i in np.where(rs>.5)[0]}))
print('white over 8% of the picture at',sorted({round(i/30,1) for i,v in enumerate(clip) if v>.08}))
print('near-black: average %.0f%%'%(100*np.mean(dk)));print('movement by second',[round(float(np.mean(mv[i:i+30])),1) for i in range(0,n,30)])
