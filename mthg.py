"""python3 mth.py NAME t0 t1 -> out/m_NAME.jpg: the talking head, every other frame, to judge the mouth"""
import sys,json,base64,make,beat,os,cv2,numpy as np
from playwright.sync_api import sync_playwright
n,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]);s=json.load(open(f'games/gotham_{n}.json'));s['env']=beat.envelope(s['audio']);s['mth']=beat.mouth(s['audio']);I=[]
with sync_playwright() as p:
    br,g,i=make.page(p,s)
    for k in range(int(a*30),int(b*30)):
        t=k/30;r=g.evaluate("t=>{GT=t;const l=CS.lines.filter(l=>l[4]!='you'&&l[0]<=t).pop();if(!l)return null;const c=talkingPawn(l[3]||'rage',l,angerAt(t));const w=lineWords(l).find(x=>t>=x[0]&&t<x[0]+x[1]);return[c.toDataURL('image/png'),w?w[2]:'']}",t)
        if not r:continue
        d=cv2.imdecode(np.frombuffer(base64.b64decode(r[0].split(',')[1]),np.uint8),-1).astype(float);d=(d[...,:3]*d[...,3:]/255+60*(1-d[...,3:]/255)).astype(np.uint8)[60:560];d=cv2.resize(d,(200,int(d.shape[0]*200/d.shape[1])));d=cv2.copyMakeBorder(d,0,max(0,210-d.shape[0]),0,0,0)[:210];cv2.putText(d,r[1],(5,20),0,.55,(0,255,255),2);I.append(d)
I+=[np.zeros_like(I[0])]*(-len(I)%9);cv2.imwrite(f'out/m_{n}.jpg',np.vstack([np.hstack(I[i:i+9]) for i in range(0,len(I),9)]))
