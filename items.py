"""Cuts items drawn in the character style (Gemini, pure black background) into art/items/NAME.png: dark parts inside stay solid, smoke and glow stay see-through, mint in the mid tones like the rest of the world."""
import cv2,numpy as np
def solid(g,t=20,close=13):
    m=(cv2.GaussianBlur(g,(0,0),1.1)>t).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(close,close)))
    p=cv2.copyMakeBorder(m,2,2,2,2,cv2.BORDER_CONSTANT,value=0);f=np.zeros((p.shape[0]+2,p.shape[1]+2),np.uint8);q=p.copy();cv2.floodFill(q,f,(0,0),2);s=(q!=2)[2:-2,2:-2].astype(np.uint8)
    k,l,st,_=cv2.connectedComponentsWithStats(s);return np.isin(l,[i for i in range(1,k) if st[i,4]>900]).astype(np.uint8)
def save(name,g,tint=.5,gain=1.35,smoke=None,t=20):
    g=g.astype(np.float32);S=solid(g,t)
    if smoke:S[:smoke]=0 # above this line it is steam, never solid
    S=cv2.GaussianBlur(cv2.erode(S,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.9);v=np.clip((g-6)/249*gain,0,1);al=np.maximum(S,np.clip(v*1.5,0,1) if smoke or t>90 else S)
    if smoke:al=np.where(np.arange(g.shape[0])[:,None]<smoke,np.clip(v*1.5,0,1),S)
    w=np.clip((v-.35)/.5,0,1)[...,None];M=np.array([224,240,79],np.float32)/240;c=v[...,None]*(1-tint*(1-w)*(1-M))
    o=np.dstack([np.clip(c*255,0,255),al*255]).astype(np.uint8);ys,xs=np.where(al>.06);o=o[ys.min():ys.max()+1,xs.min():xs.max()+1];cv2.imwrite(f'art/items/{name}.png',o);print(name,o.shape)
if __name__=='__main__':
    import glob
    R=lambda k:cv2.imread(glob.glob(f'/tmp/claude-tool-results/*/*{k}.jpg')[0],0);J=lambda a,b:np.hstack([R(a)[:,:1024],R(b)[:,2:]])
    a=J('6be73d96','24ae819a');h=J('8903245b','316e6');cv2.imwrite('/tmp/t/items_src.png',a);cv2.imwrite('/tmp/t/house_src.png',h);print(a.shape,h.shape)
    save('mug',a[:,40:670],smoke=392,t=36);save('boots',a[:,700:1330],t=36);save('shades',a[:,1360:2040],t=36);save('manor',h[:1115])
    e=R('a19a6c9e').astype(np.float32);v=np.clip((e-5)/250*1.25,0,1)[...,None];w=np.clip((v-.3)/.5,0,1);M=np.array([224,240,79],np.float32)/240;cv2.imwrite('art/items/eclipse.png',np.clip(v*(1-.75*(1-w)*(1-M))*255,0,255).astype(np.uint8))
    bg=np.full((1160,2300,3),(90,60,120),np.float32);x=10
    for n in('mug','boots','shades','manor'):
        i=cv2.imread(f'art/items/{n}.png',-1).astype(np.float32);i=cv2.resize(i,None,fx=.8,fy=.8);A=i[...,3:]/255;bg[20:20+i.shape[0],x:x+i.shape[1]]=bg[20:20+i.shape[0],x:x+i.shape[1]]*(1-A)+i[...,:3]*A;x+=i.shape[1]+12
    cv2.imwrite('/tmp/t/items.jpg',bg)
