"""The teacher rook (creator lessons): cut from the two green Gemini pictures into art/coach_{calm,rage}[_bare].png and added to art.js."""
import cv2,numpy as np,json,base64,sys
P=dict(rage=sys.argv[1],calm=sys.argv[2]);S=1024/708.;O=(377,117)
# mouth: center x,y, half width, half height on the page picture (708 px)
MO=dict(calm=(730,463,34,13),rage=(730,461,42,17))
s=open('art.js').read();D=json.JSONDecoder();A=D.raw_decode(s[s.index('{'):])[0];j=s.index('window.MOUTH=')+13;M=D.raw_decode(s[j:])[0]
for pose,f in P.items():
    a=cv2.imread(f).astype(np.float32);b,g,r=cv2.split(a);ex=g-np.maximum(r,b);al=np.clip(1-(ex-22)/70,0,1);al=cv2.erode(al,np.ones((3,3)));al=cv2.GaussianBlur(al,(0,0),.8)
    y=np.where((al>.5).sum(1)>8)[0];y0,y1=y[0],y[-1];k=743/(y1-y0);ax=(730.5-O[0])*S;hw=int(345*S) if 0 else 345/k*1.0
    x0=max(0,int(ax-hw));x1=min(1023,int(ax+hw));T=lambda i:cv2.resize(i[y0:y1,x0:x1],None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC)
    g2=np.minimum(g,np.maximum(r,b)+3);L=(.114*b+.587*g2+.299*r)/255;L=np.clip((L-.05)*1.1,0,1)**.92
    # the hoodie is dark navy: lift it so it reads against the night
    im=np.dstack([np.clip(T(L),0,1)*255]*3+[np.clip(T(al),0,1)*255]).astype(np.uint8);im=cv2.copyMakeBorder(im,32,15,0,0,cv2.BORDER_CONSTANT)
    mx,my,mw,mh=MO[pose];X=((mx-O[0])*S-x0)*k;Y=((my-O[1])*S-y0)*k+32;w=mw*S*k;h=mh*S*k
    g0=im[...,0].astype(np.float32);yy,xx=np.mgrid[0:im.shape[0],0:im.shape[1]];u=(xx-X)/(w*1.12)
    # skin between the mustache and the chin: paint the mouth away with it, and leave every hair of the beard alone
    top=Y-h*.75+h*.75*(1-np.abs(u))*.2;bot=Y+h*dict(calm=.42,rage=.92)[pose]*np.sqrt(np.clip(1-u*u,0,1));mk=((np.abs(u)<1)&(yy>top)&(yy<bot)).astype(np.uint8)*255
    skin=np.percentile(g0[int(Y+h*.2):int(Y+h*1.6),int(X-w):int(X+w)],72);q=cv2.GaussianBlur(mk,(0,0),2.6)/255.;fill=skin*(1.0-.10*np.clip((Y-yy)/h+.4,0,1));G=g0*(1-q)+fill*q;bare=im.copy();bare[...,:3]=np.clip(G,0,255).astype(np.uint8)[...,None]
    for t,i in((f'coach_{pose}',im),(f'coach_{pose}_bare',bare)):cv2.imwrite(f'art/{t}.png',i);A[t]='data:image/png;base64,'+base64.b64encode(open(f'art/{t}.png','rb').read()).decode()
    M[f'coach_{pose}']=[round(X),round(Y),round(w*.86),0,im.shape[1]];print(pose,im.shape,M[f'coach_{pose}'])
open('art.js','w').write('window.ART='+json.dumps(A)+';\nwindow.MOUTH='+json.dumps(M)+';\n')
v=[]
for t in('calm','calm_bare','rage','rage_bare'):
    i=cv2.imread(f'art/coach_{t}.png',-1).astype(np.float32);al=i[...,3:]/255;v.append(i[...,:3]*al+45*(1-al))
cv2.imwrite('out/coach_art.jpg',np.hstack(v))
