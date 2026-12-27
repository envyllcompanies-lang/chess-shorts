"""python3 cut.py IMAGE LEFT_NAME RIGHT_NAME: a Gemini pair on pure black -> art/players/NAME_white.png and NAME_black.png"""
import sys,cv2,numpy as np
im=cv2.imread(sys.argv[1]);H,W=im.shape[:2];g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
bright=(g>26).astype(np.uint8);n,lab,st,_=cv2.connectedComponentsWithStats(cv2.dilate(bright,np.ones((9,9),np.uint8)))
col=(g>40).sum(0)[W//4:3*W//4];z=np.where(col==0)[0]
runs=np.split(z,np.where(np.diff(z)>1)[0]+1);r=max(runs,key=len);mid=W//4+int(r.mean());print('gap',len(r),'at',mid)
for nm,x0,x1 in((sys.argv[2],0,mid),(sys.argv[3],mid,W)):
    if nm=='-':continue
    a=g[:,x0:x1].astype(np.float32);h,w=a.shape
    # outside = dark area reached from the inner edge and top, so black shadows inside the body stay solid
    m=(cv2.GaussianBlur(a,(0,0),1.2)>22).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)));p=cv2.copyMakeBorder(m,1,0,1,1,cv2.BORDER_CONSTANT,value=0);f=np.zeros((p.shape[0]+2,p.shape[1]+2),np.uint8);p2=p.copy();cv2.floodFill(p2,f,(0 if x0 else p.shape[1]-1,0),2)
    inside=(p2!=2)[1:,1:-1].astype(np.uint8);k,l,s,_=cv2.connectedComponentsWithStats(inside);inside=(l==1+np.argmax(s[1:,4])).astype(np.uint8) if k>1 else inside
    big=np.isin(l,[i for i in range(1,k) if s[i,4]>400]).astype(np.uint8)
    al=cv2.GaussianBlur(cv2.erode(big,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),1.1);ys,xs=np.where(al>.5);x_0,x_1,y_0=max(0,xs.min()-8),min(w,xs.max()+9),max(0,ys.min()-8);a=a[y_0:,x_0:x_1];al=al[y_0:,x_0:x_1]
    S=805/a.shape[0];sz=(round(a.shape[1]*S),805);a=cv2.resize(a,sz,interpolation=cv2.INTER_CUBIC).clip(0,255)/255;al=cv2.resize(al,sz).clip(0,1);med=np.median(a[al>.9]);
    for c,t in(('white',.60),('black',.115)):
        q=a**(np.log(t)/np.log(max(.02,min(.9,med))));q=q if c=='white' else np.maximum(q*.9,np.clip((a-.72)/.28,0,1)**1.5*.9)
        o=np.dstack([np.clip(q*255,0,255)]*3+[al*255]).astype(np.uint8);cv2.imwrite(f'art/players/{nm}_{c}.png',o if (c=='white')==(x0==0) else o[:,::-1]) # the left figure of a pair faces right; White faces right, Black faces left
    print(nm,sz,'median',round(float(med),2))
