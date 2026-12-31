"""python3 flow.py VIDEO.mp4 : does an edit style video flow, or is it choppy? Measures every frame and every 20 ms of sound against the ranges
found in four of the biggest chess edits (Dec 31, 2026). Prints each number, the range it should sit in, and what to change when it is out."""
import cv2,numpy as np,sys,subprocess
from scipy.ndimage import gaussian_filter1d as G
from scipy.signal import butter,sosfiltfilt
def look(f):
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-i',f,'-vf','fps=30,scale=108:192:force_original_aspect_ratio=decrease,pad=108:192:(ow-iw)/2:(oh-ih)/2','-pix_fmt','gray','-f','rawvideo','-'],stdout=subprocess.PIPE);R=[];pg=None
    while 1:
        b=p.stdout.read(108*192)
        if len(b)<108*192:break
        g=np.frombuffer(b,'u1').reshape(192,108)
        if pg is None:R.append((0,0,1.))
        else:
            fl=cv2.calcOpticalFlowFarneback(pg,g,None,.5,3,13,2,5,1.1,0);z=cv2.matchTemplate(cv2.resize(pg,(54,96)),cv2.resize(g,(54,96)),cv2.TM_CCOEFF_NORMED)[0,0]
            R.append((float(np.abs(g.astype(int)-pg).mean()),float(np.hypot(fl[...,0],fl[...,1]).mean()),float(z)))
        pg=g
    a=np.array(R);d,m,z=a.T;N=len(a);cut=[]
    for i in range(2,N-2):
        if z[i]<.55 and d[i]>14 and d[i]==d[max(0,i-3):i+4].max() and(not cut or i-cut[-1]>4):cut.append(i)
    m=m.copy()
    for i in cut:m[max(0,i-1):i+2]=np.median(m[max(0,i-8):i+9])
    s=G(m,2);hi=np.append(s>max(.45,np.median(s)*2),False);B=[];st=None
    for i,h in enumerate(hi):
        if h and st is None:st=i
        if not h and st is not None:
            if i-st>3:B.append((st,i))
            st=None
    L=np.diff([0]+cut+[N])/30;ev=sorted(set(cut+[x for x,_ in B]));e=[0]
    for x in ev:
        if x-e[-1]>9:e.append(x)
    g_=np.diff(e+[N])/30;look.gap=[(round(e[i]/30,1),round(float(g_[i]),1)) for i in np.argsort(-g_)[:4]];look.push=[(round(x/30,1),round((y-x)/30,2)) for x,y in B]
    return dict(still=float((d<1.2).mean()*100),push=float(np.median([(y-x)/30 for x,y in B])),short=float((L<.5).sum()),events=len(e)/N*1800,quiet=float(np.diff(e+[N]).max()/30))
def hear(f,sr=22050):
    x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,'f4').astype(float);k=int(sr*.02)
    def env(y):n=len(y)//k;return 20*np.log10(np.sqrt((y[:n*k].reshape(n,k)**2).mean(1))+1e-6)
    bp=lambda a,b:sosfiltfilt(butter(4,[a,b],'band',fs=sr,output='sos'),x);lo,md,al=env(bp(30,120)),env(bp(300,3000)),env(x);T=len(al)*.02
    def runs(h,n):
        R=[];st=None
        for i,q in enumerate(np.append(h,False)):
            if q and st is None:st=i
            if not q and st is not None:
                if i-st>=n:R.append((i-st)*.02)
                st=None
        return R
    D=runs(lo<np.percentile(lo,70)-14,12);H=runs(al<np.percentile(al,60)-9,4);sp=np.abs(np.fft.rfft(x*np.hanning(len(x))))**2;fr=np.fft.rfftfreq(len(x),1/sr);tot=sp[(fr>30)&(fr<10000)].sum()
    return dict(drops=len(D)/T*60,droplen=float(np.median(D)) if D else 0,nobass=sum(D)/T*100,holes=len(H)/T*60,bass=float(sp[(fr>=30)&(fr<120)].sum()/tot*100))
WANT=dict(fps=(59,61,'frames a second','render with CHESS_FPS=60'),still=(12,42,'% of the time the picture rests','too low: the camera never settles, too high: it is parked'),push=(.4,.75,'s, one camera push','too short feels like a jerk'),short=(0,1,'shots under half a second','hold every face and card at least .6 s'),events=(28,42,'things happening a minute','too many is frantic, too few is slow'),quiet=(0,9.5,'s, longest stretch with nothing new','add a push, a stamp or a drawn joke'),
 drops=(9,20,'bass drops a minute','one short drop every second bar, one before each big line'),droplen=(.24,.55,'s, one bass drop','longer than a beat feels like the music broke'),nobass=(4,13,'% of the time without bass','more than that sounds empty'),holes=(0,21,'holes in the sound a minute','fill the joins: room tone, pad, clock'),bass=(11,20,'% of the sound is bass','out of range is thin or boomy'))
if __name__=='__main__':
    f=sys.argv[1];r=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=r_frame_rate','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(',').split('/');v=dict(fps=float(r[0])/float(r[1]),**look(f),**hear(f));bad=0
    for k,(a,b,t,h) in WANT.items():
        ok=a-1e-9<=v[k]<=b+1e-9;bad+=not ok;print(('ok  ' if ok else 'FIX ')+f'{v[k]:6.2f} {t} (wanted {a} to {b})'+('' if ok else ' -> '+h))
    print('FLOWS' if not bad else f'{bad} to fix');sys.exit(bad>0)
