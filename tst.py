import sys,json,base64,make,os,cv2,numpy as np
from playwright.sync_api import sync_playwright
n=sys.argv[1];s=json.load(open(f'games/gotham_{n}.json'));I=[]
with sync_playwright() as p:
    b,g,i=make.page(p,s)
    for t in sys.argv[2:]:
        d=cv2.imdecode(np.frombuffer(base64.b64decode(g.evaluate(f'frame({t})')),np.uint8),1);d=cv2.resize(d,(360,640),interpolation=3);cv2.putText(d,t,(5,20),0,.6,(0,255,255),2);I.append(d)
I+=[np.zeros_like(I[0])]*(-len(I)%5);cv2.imwrite(f'out/t_{n}.jpg',np.vstack([np.hstack(I[i:i+5]) for i in range(0,len(I),5)]))
