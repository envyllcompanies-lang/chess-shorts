"""Erase the painted mouth from each Pawn pose so talking mouths can be drawn on top. Rewrites art.js."""
import cv2,numpy as np,base64,re,json
R=dict(calm=(320,283,78,34),shock=(320,300,42,24),rage=(315,300,90,60),despair=(317,303,84,50))
s=open('art.js').read();A=json.loads(s[s.index('{'):s.rindex('}')+1])
for k,(x,y,w,h) in R.items():
    a=cv2.imread(f'art/pawn_{k}.png',-1);Y,X=np.mgrid[0:a.shape[0],0:a.shape[1]].astype(np.float32);d=np.hypot((X-x)/w,(Y-y)/h)
    g=a[...,0].astype(np.float32);ring=(d>1.02)&(d<1.55)&(a[...,3]>250)&(Y>y-h*1.5)&(Y<362)&(g>95);u,v=(X-x)/100,(Y-y)/100
    B=lambda u,v:np.stack([np.ones_like(u),u,v,u*u,u*v,v*v],-1)
    c=np.linalg.lstsq(B(u[ring],v[ring]),g[ring],rcond=None)[0];f=np.clip(B(u,v)@c,0,250)
    m=np.clip((1.12-d)/.14,0,1);m=cv2.GaussianBlur(m,(0,0),2.5)*(a[...,3]/255.);g=g*(1-m)+f*m
    a[...,:3]=np.clip(g,0,255).astype(np.uint8)[...,None];cv2.imwrite(f'art/pawn_{k}_bare.png',a)
    A[f'pawn_{k}_bare']='data:image/png;base64,'+base64.b64encode(open(f'art/pawn_{k}_bare.png','rb').read()).decode()
open('art.js','w').write('window.ART='+json.dumps(A)+';\n')
