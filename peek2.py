import json,sys,base64,make,beat,cv2,numpy as np
from playwright.sync_api import sync_playwright
n=sys.argv[1];T=[float(x) for x in sys.argv[2:]];s=json.load(open(f'games/teach_{n}.json'));s['env']=beat.envelope(s['audio'])
with sync_playwright() as p:
    b,g,i=make.page(p,s);r=[]
    for t in T:
        im=cv2.imdecode(np.frombuffer(base64.b64decode(g.evaluate(f'frame({t})')),np.uint8),1);im=cv2.resize(im,(360,640),interpolation=cv2.INTER_AREA);cv2.putText(im,f'{t:.1f}',(6,18),0,.5,(0,255,255),1);r.append(im)
    b.close()
while len(r)%6:r.append(np.zeros_like(r[0]))
cv2.imwrite(f'out/p_{n}.jpg',np.vstack([np.hstack(r[k:k+6]) for k in range(0,len(r),6)]),[1,88])
