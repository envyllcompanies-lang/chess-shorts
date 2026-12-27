"""Cut the five other characters out of their green pictures. Writes art/NAME_POSE.png, NAME_POSE_bare.png (mouth painted out) and art.js."""
import cv2,numpy as np,base64,json,glob,sys
S='/tmp/claude-tool-results/*/mcp-claude-in-chrome-blob-'
F=dict(knight=('bi8hl6','pa0iyt'),bishop=('mgbz3z','flkiy6'),rook=('3x76ff','h0kcfv'),queen=('pehrcy','lnqhdn'),king=('susppo','xuybw2'))
# the Pawn sets the format: whole figure, head at row 32 and base at row 775 of a 790 tall picture, body on the center line.
# rows of the captured picture: (from, to, how much of its height to keep). Head and arms stay true, the plain column below is shortened so faces stay big
ROWS=dict(knight=[(195,822,1)],bishop=[(158,478,1.32),(478,640,.9),(640,712,.3),(712,854,.72)],rook=[(193,612,1),(612,655,.5),(655,834,.72)],queen=[(189,392,1.55),(392,590,.95),(590,722,.3),(722,843,.75)],king=[(164,428,1.45),(428,600,.9),(600,712,.25),(712,844,.7)])
HW=dict(knight=176,bishop=236,rook=308,queen=185,king=150);AX=586.5
def squash(a,n):
    x0=int(AX-HW[n]);a=a[:,x0:x0+2*HW[n]+1];ys=np.concatenate([np.linspace(p,q,max(2,round((q-p)*f)),endpoint=False) for p,q,f in ROWS[n]])
    d=np.gradient(ys);d=cv2.GaussianBlur(d.astype(np.float32).reshape(-1,1),(1,31),7).ravel();ys2=np.cumsum(d);ys2=ys[0]+(ys2-ys2[0])*(ys[-1]-ys[0])/(ys2[-1]-ys2[0])
    big=np.array([next((f for p,q,f in ROWS[n] if p<=y<q),1) for y in ys2]);big=np.where(big>1,big,1).astype(np.float32);big=cv2.GaussianBlur(big.reshape(-1,1),(1,61),12).ravel()
    return ys2,a,x0,big
MO=dict(knight=((688,452,54,26,22),(664,440,76,36,30)),bishop=((586,435,30,9,0),(586,440,26,9,0)),rook=((587,478,26,13,0),(587,482,34,15,0)),queen=((583,360,20,8,0),(583,361,18,8,0)),king=((586,377,22,7,0),(587,380,26,9,0)))
if __name__=='__main__':
    s=open('art.js').read();A=json.JSONDecoder().raw_decode(s[s.index('{'):])[0];meta={}
    for n,(p,q) in F.items():
        for pose,id_,m in(('calm',p,MO[n][0]),('rage',q,MO[n][1])):
            ys,a,x0,big=squash(cv2.imread(glob.glob(S+f'*{id_}*')[0]),n);k=743/len(ys);W_=round(a.shape[1]*k);ii=np.linspace(0,len(ys)-1,743);Y_=np.interp(ii,np.arange(len(ys)),ys).astype(np.float32);H_=np.interp(ii,np.arange(len(ys)),big).astype(np.float32);ax=AX-x0
            mx_,my_=np.meshgrid((np.arange(W_)/k).astype(np.float32),Y_);mx_=((mx_-ax)/H_[:,None]+ax).astype(np.float32);a=cv2.remap(a,mx_,my_,cv2.INTER_CUBIC);a=cv2.copyMakeBorder(a,32,15,0,0,cv2.BORDER_CONSTANT,value=(70,250,110)).astype(np.float32);b,g,r=cv2.split(a)
            ex=g-np.maximum(r,b);al=np.clip(1-(ex-16)/62,0,1);al=cv2.erode(al,np.ones((3,3)));al=cv2.GaussianBlur(al,(0,0),1.0)
            g2=np.minimum(g,np.maximum(r,b)+3);L=(.114*b+.587*g2+.299*r)/255;L=np.clip((L-.06)*1.12,0,1)**.95
            if n=='rook':L=np.clip((L-.08)*1.16,0,1)
            im=np.dstack([L*255]*3+[al*255]).astype(np.uint8);row=float(np.interp(m[1],Y_,np.arange(743)));hs=float(np.interp(row,np.arange(743),H_));X,Y,w,h=((m[0]-x0-ax)*hs+ax)*k,32+row,m[2]*k*hs,m[3]*k*hs
            mk=np.zeros(im.shape[:2],np.uint8);cv2.ellipse(mk,(int(X),int(Y)),(int(w*1.12),int(h*1.25)),m[4],0,360,255,-1);mk[im[...,3]<250]=0
            bare=im.copy();G=cv2.inpaint(im[...,0],mk,9,cv2.INPAINT_TELEA);sm=cv2.GaussianBlur(G,(0,0),7);w_=cv2.GaussianBlur(mk,(0,0),5)/255.;G=(im[...,0]*(1-w_)+cv2.addWeighted(G,.4,sm,.6,0)*w_);bare[...,:3]=np.clip(G,0,255).astype(np.uint8)[...,None]
            for t,i in((f'{n}_{pose}',im),(f'{n}_{pose}_bare',bare)):cv2.imwrite(f'art/{t}.png',i);A[t]='data:image/png;base64,'+base64.b64encode(open(f'art/{t}.png','rb').read()).decode()
            meta[f'{n}_{pose}']=[round(X),round(Y),round(w*.86),m[4],im.shape[1]]
    open('art.js','w').write('window.ART='+json.dumps(A)+';\nwindow.MOUTH='+json.dumps(meta)+';\n');print(meta)
    row=[]
    for n in F:
        for t in('calm','calm_bare','rage','rage_bare'):
            i=cv2.imread(f'art/{n}_{t}.png',-1).astype(np.float32);al=i[...,3:]/255;v=i[...,:3]*al+45*(1-al);v=cv2.resize(v,(int(v.shape[1]*.45),int(v.shape[0]*.45)),interpolation=cv2.INTER_AREA);row.append(v)
    R=[np.hstack(row[:10]),np.hstack(row[10:])];W=max(r.shape[1] for r in R);cv2.imwrite('out/art.jpg',np.vstack([np.pad(r,((0,0),(0,W-r.shape[1]),(0,0)),constant_values=45) for r in R]))
