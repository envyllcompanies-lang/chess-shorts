import os,subprocess,numpy as np
HD=os.environ.get('CHESS_SRC','/mnt/user-data/uploads/clipping/var/chess/src/')
def faces(n,src,t0,F,box=None):
    """his own camera at the very same moments, black and white, so his lips match his voice"""
    import shutil
    if not F:return
    o=f'out/face_{n}';shutil.rmtree(o,ignore_errors=True);os.makedirs(o);f=HD+src+'.mp4' if os.path.exists(HD+src+'.mp4') else f'gsrc/{src}.mp4'
    import cv2
    X,Y,CW,CH=box or (.6094,.1778,.3828,.4236) # his whole camera window; the shot follows his head inside it
    for i,(a,b) in enumerate(F):
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t0+a),'-t',str(b-a+.05),'-i',f,'-vf',f'fps=30,crop=iw*{CW}:ih*{CH}:iw*{X}:ih*{Y},format=gray','-q:v','2',f'{o}/w{i}_%04d.png'],check=True)
        L=sorted(q for q in os.listdir(o) if q.startswith(f'w{i}_'));I=[cv2.imread(f'{o}/{q}',0) for q in L];H,W=I[0].shape;px=[]
        for g in I:
            m=(cv2.GaussianBlur(g,(0,0),2)<52).astype(np.uint8);m[int(H*.44):]=0;m[:int(H*.03)]=0;m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((H//22,)*2,np.uint8)) # his hair: the big dark shape against the light wall
            n,l,st,ce=cv2.connectedComponentsWithStats(m);C=[q for q in range(1,n) if st[q,4]>H*W*.008 and st[q,1]<H*.36]
            px.append(None if not C else float(ce[max(C,key=lambda q:st[q,4]-(9*abs(ce[q][0]-px[-1]) if px and px[-1] else 0))][0]))
        k=[j for j,q in enumerate(px) if q is not None];assert k,'no face found in shot %d'%i
        cx=np.interp(range(len(I)),k,[px[j] for j in k]);n5=min(11,len(cx)//2*2-1);cx=np.convolve(np.pad(cx,n5//2,mode='edge'),np.ones(n5)/n5,'valid')
        y0,y1=int(H*.02),int(H*.85);h=y1-y0;w=int(h*.70);print('face',i,'seen in',len(k),'of',len(I),'frames, x',cx.min().round(),cx.max().round(),'of',W)
        for q,g,c in zip(L,I,cx):
            x=float(np.clip(c-w/2,0,W-w));M=np.float32([[1,0,-x],[0,1,0]]);z=cv2.resize(cv2.warpAffine(g,M,(w,H),flags=cv2.INTER_CUBIC)[y0:y1],(int(1560*w/h),1560),interpolation=cv2.INTER_LANCZOS4)
            z=cv2.addWeighted(z,1.9,cv2.GaussianBlur(z,(0,0),2.2),-.9,0);v=np.arange(256)/255;z=cv2.LUT(z,(np.clip((v**(1/1.55)-.5)*1.3+.53,0,1)*255).astype(np.uint8))
            cv2.imwrite(f'{o}/{q[1:-4]}.jpg',z,[1,92]);os.remove(f'{o}/{q}')
