"""python3 gate.py VIDEO.mp4  -> exit 0 only when the finished video is safe to post: right size, right length, sound level, no strobing, no black or frozen stretch"""
import sys,re,subprocess,cv2,numpy as np
f=sys.argv[1];c=cv2.VideoCapture(f);n=int(c.get(7));fps=c.get(5);W,H=int(c.get(3)),int(c.get(4));bad=[]
if (W,H)!=(1080,1920):bad.append(f'size {W}x{H}')
if not 8<n/fps<180:bad.append(f'length {n/fps:.1f}')
L=[];same=mx=0;p=None
while 1:
    ok,i=c.read()
    if not ok:break
    g=cv2.resize(i,(54,96),interpolation=cv2.INTER_AREA).astype(np.float32);L.append(g.mean()/255)
    same=same+1 if p is not None and np.abs(g-p).mean()<.02 else 0;mx=max(mx,same);p=g
L=np.array(L);d=np.diff(L);fl=[k for k in range(len(d)) if abs(d[k])>.1];per=max((sum(k<=q<k+fps for q in fl) for k in fl),default=0)
if per>6:bad.append(f'{per} hard flashes in a second')
if (L<.02).mean()>.03:bad.append('black frames')
if mx>fps*1.5:bad.append('frozen picture')
a=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128=peak=true','-vn','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[-1];I=float(re.search(r'I:\s+(-?[\d.]+|-inf)',a)[1]);P=float(re.search(r'Peak:\s+(-?[\d.]+)',a)[1])
if not -17<I<-11:bad.append(f'loudness {I}')
if P>0:bad.append(f'peak {P}')
print(f,f'{n/fps:.1f}s {I} LUFS peak {P} flashes {per}','PASS' if not bad else 'FAIL '+', '.join(bad));sys.exit(bool(bad))
