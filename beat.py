import numpy as np,wave
def _load(p,sr=48000):
    import subprocess
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
def envelope(p):
    """Loudness 0..1 per video frame, so mouths and the dragon's jaw follow a real voice."""
    a=_load(p);n=len(a)//1600;e=np.sqrt((a[:n*1600].reshape(n,1600)**2).mean(1));e/=np.percentile(e,96)+1e-6
    return [round(float(v),3) for v in np.clip((e-.08)*1.15,0,1)]
def mouth(p,fps=60):
    """What the voice itself says about the mouth, 60 times a second: [loud, open, wide, hiss]. Vowels open it (energy near 700 Hz), EE spreads it, OO rounds it, S and F show teeth."""
    a=_load(p);sr=48000;h=sr//fps;n=len(a)//h;W=2048;w=np.hanning(W);b=np.pad(a,(W//2,W));f=np.fft.rfftfreq(W,1/sr);B=lambda lo,hi:(f>=lo)&(f<hi);E=[]
    for i in range(n):
        s=np.abs(np.fft.rfft(b[i*h:i*h+W]*w))**2;E.append([s[B(150,420)].sum(),s[B(520,1150)].sum(),s[B(1150,1800)].sum(),s[B(1900,3300)].sum(),s[B(4500,10000)].sum()])
    E=np.sqrt(np.array(E)+1e-9);l,m,k,v,z=E.T;t=E.sum(1);L=np.clip((t/np.percentile(t,95)-.05)*1.15,0,1);on=L>.12
    def rk(x):
        lo,hi=np.percentile(x[on],[12,88]) if on.any() else(0,1);return np.clip((x-lo)/(hi-lo+1e-9),0,1)
    O=rk(np.log((m+k*.5)/l));Wd=rk(np.log(v/(m+l)));Z=np.clip((z/(l+m+v)-.35)*1.6,0,1);g=np.array([.08,.24,.36,.24,.08]);S=lambda x:np.convolve(x,g,'same')
    return [[round(float(q),2) for q in r] for r in zip(S(L),S(O),S(Wd),S(Z))]
def make(end,hits,path,fx=None,sr=48000,voice=None):
    N=int(end*sr);rg=np.random.default_rng(3);x=np.zeros(N);T=lambda d:np.arange(int(d*sr))/sr
    def put(t,a,v=1):
        i=int(max(0,t)*sr);n=min(len(a),N-i)
        if n>0:x[i:i+n]+=a[:n]*v
    t=T(.45);kick=np.tanh(3*np.sin(2*np.pi*(48*t+9*(1-np.exp(-t*28))))*np.exp(-t*7));t=T(.05);hat=np.diff(rg.standard_normal(len(t)+1))*np.exp(-t*90)*.2;t=T(.2);clap=np.diff(rg.standard_normal(len(t)+1))*np.exp(-t*24)*.35
    def bell(f):t=T(.28);return np.tanh(2*(np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*1.48*t)))*np.exp(-t*13)
    def bass(f,d):t=T(d);return np.tanh(2.5*np.sin(2*np.pi*f*t))*np.minimum(1,(d-t)*30)
    mel=[0,None,0,3,None,0,7,6,0,None,0,3,None,-2,-4,None];root=[55,55,43.65,49]
    for b in range(int(end/2)+1):
        t0=b*2;q=b==0
        for k in(0,.75,1.5):
            if not q or k==0:put(t0+k,kick,.75)
            if not q:put(t0+k,bass(root[b%4],.45),.3)
        if not q:
            for k in(.5,1.5):put(t0+k,clap,.5)
            for h in range(8):put(t0+h*.25,hat,.6)
        for i in range(8):
            m=mel[(b%2)*8+i]
            if m is not None:put(t0+i*.25,bell(440*2**(m/12)),.11 if q else .17)
    for h,_,lv,_ in hits:
        if lv==2:x[int((h-.4)*sr):int(h*sr)]*=.12
    fx=fx or {}
    for a,z in fx.get('mute',[]):x[int(a*sr):int(z*sr)]*=.0
    mus=x.copy();x[:]=0
    if fx.get('music'):
        import music;m=fx['music'];mus=music.score(m['track'],m.get('sections') or music.even(end,(fx.get('mate') or [None])[0]),N)
    gag=[z for _,z in fx.get('fuse',[])]
    def whoosh(d):t=T(d);return np.convolve(rg.standard_normal(len(t)),np.ones(24)/24,'same')*(t/d)**2*1.6
    def impact(p):# four layers: sub drop, chest thump (what phones play), crack, debris
        t=T(1.4);n=rg.standard_normal(len(t));bp=lambda a,z:np.convolve(n,np.ones(a)/a,'same')-np.convolve(n,np.ones(z)/z,'same')
        sub=np.tanh(4*np.sin(2*np.pi*(38*t+7*(1-np.exp(-t*14))))*np.exp(-t*2.8));th=np.tanh(5*np.sin(2*np.pi*(125*t+16*(1-np.exp(-t*30))))*np.exp(-t*9));cr=np.diff(n,prepend=0)*np.exp(-t*75)*.9;body=bp(14,110)*np.exp(-t*7)*5.5
        return p*np.tanh(.6*sub+1.05*th+cr+.75*body)*1.5
    def glass():
        a=np.zeros(int(.9*sr))
        for _ in range(38):
            f=rg.uniform(2200,8500);t=T(.16);i=int(rg.exponential(.13)*sr)
            if i+len(t)<len(a):a[i:i+len(t)]+=np.sin(2*np.pi*f*t)*np.exp(-t*38)*rg.uniform(.05,.2)
        return a
    t=T(.09);tock=(np.sin(2*np.pi*620*t)+.6*np.sin(2*np.pi*1340*t))*np.exp(-t*60)
    for h,p,lv,cap in hits:
        if lv==2:any(abs(h-z)<.1 for z in gag) or put(h-.45,whoosh(.45),.6);put(h,impact(p),1.5)
        else:put(h,tock,.8)
        if cap:put(h,glass(),.9 if lv==2 else .5)
    for bt,ang in fx.get('blips',[]):
        t=T(.075);f=(fx.get('hz',150)+rg.uniform(-14,22))*(1+.55*ang);put(bt,np.tanh((1.5+4*ang)*(np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.02*t)))*np.sin(np.pi*t/.075),.42+.2*ang)
    for a,z in fx.get('rewind',[]):
        t=T(z-a);n=len(t);put(a,(np.sin(2*np.pi*np.cumsum(500+1900*(t/(z-a))+260*np.sign(np.sin(2*np.pi*19*t)))/sr)*.16+rg.standard_normal(n)*.07)*np.minimum(1,(z-a-t)*20))
    def thunder():
        t=T(1.9);n=rg.standard_normal(len(t));lo=np.convolve(n,np.ones(160)/160,'same')*9;cr=n*np.exp(-t*26)
        return np.tanh((lo*np.exp(-t*2.3)*(1+.6*np.sin(2*np.pi*5.5*t))+cr*.8)*.9)
    for a,z in fx.get('fuse',[]):
        t=T(z-a);n=rg.standard_normal(len(t));put(a,np.diff(n,prepend=0)*(.03+.035*(t/(z-a))**2)*(.7+.3*np.sign(np.sin(2*np.pi*23*t))),1)
        q=a+.1
        while q<z:put(q,np.sin(2*np.pi*1500*T(.03))*np.exp(-T(.03)*90),.35);q+=max(.05,.26*(1-(q-a)/(z-a)))
    for a in fx.get('fly',[]):t=T(.9);put(a+.08,np.sin(2*np.pi*np.cumsum(500+1700*np.sqrt(t/.9))/sr)*np.exp(-t*2.2)*np.minimum(1,t*30),.3)
    for a in fx.get('ding',[]):t=T(1.0);put(a,(np.sin(2*np.pi*2637*t)+.5*np.sin(2*np.pi*5274*t))*np.exp(-t*6),.4)
    for a in fx.get('mate',[]):
        for i,f in enumerate([440,554.4,659.3,880,1108.7]):t=T(2.2);put(a+.14+i*.07,(np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*2*f*t)+.2*np.sin(2*np.pi*3*f*t))*np.exp(-t*2.4)*np.minimum(1,t*90),.2)
    def tone(f,d,dec,h=(1,.4,.2)):
        t=T(d);return sum(a*np.sin(2*np.pi*f*(i+1)*t) for i,a in enumerate(h))*np.exp(-t*dec)*np.minimum(1,t*200)
    for a,k in fx.get('rates',[]):
        if k=='book':
            t=T(.3);put(a,np.convolve(rg.standard_normal(len(t)),np.ones(6)/6,'same')*np.sin(np.pi*t/.3)**2*(.6+.4*np.sin(2*np.pi*26*t)),.5)
        elif k=='best':put(a+.02,tone(880,.5,8),.2);put(a+.1,tone(1318,.6,7),.2)
        elif k=='excellent':put(a+.02,tone(784,.5,8),.2);put(a+.09,tone(1046,.55,7),.2);put(a+.16,tone(1568,.6,7),.14)
        elif k=='great':
            for i,f in enumerate((587,740,880)):put(a+.03+i*.05,tone(f,.9,4.5),.22)
        elif k=='brilliant':
            for i,f in enumerate((659,880,988,1318,1760,2637)):put(a+.15+i*.06,tone(f,1.3,3.6),.2)
        elif k=='tricky':put(a,np.sign(np.sin(2*np.pi*310*T(.09)))*np.exp(-T(.09)*40),.5);put(a+.01,tone(2100,.35,15,(1,.8,.6)),.3)
        elif k=='inaccuracy':put(a+.05,tone(494,.3,7),.25);put(a+.24,tone(440,.5,6),.25)
        elif k=='mistake':
            t=T(.7);put(a+.04,np.tanh(2*np.sin(2*np.pi*np.cumsum(220-90*t/.7)/sr))*np.exp(-t*3.5),.3)
        elif k=='miss':
            for i in range(3):put(a+.35+i*.3,np.sin(2*np.pi*4300*T(.12))*(np.sin(2*np.pi*32*T(.12))>0),.12)
        elif k=='blunder':
            for i,f in enumerate((311,293,277,261)):t=T(.34 if i<3 else .9);put(a+.55+i*.3,np.tanh(1.6*np.sin(2*np.pi*f*t+.25*np.sin(2*np.pi*6*t)*(i==3)))*np.minimum(1,(t[-1]-t)*12),.22)
    for b in fx.get('pops',[]):
        t=T(.11);put(b,np.sin(2*np.pi*np.cumsum(520+900*(t/.11))/sr)*np.exp(-t*26)*np.minimum(1,t*400),.75)
    for b in fx.get('bolts',[]):put(b,thunder(),.5)
    for h,p,lv,_ in hits:
        if lv==2:
            t=T(.85);any(abs(h-z)<.1 for z in gag) or put(h-.85,np.sin(2*np.pi*np.cumsum(70+520*(t/.85)**3)/sr)*(t/.85)**3,.13);put(h,thunder(),.45*p)
            t=T(.05);put(h+.067,np.sign(np.sin(2*np.pi*1900*t))*np.exp(-t*60),.2)
    for a,k in fx.get('memes',[]):# our own takes on soundboard classics. One or two per video, only on a joke
        if k=='boom':
            t=T(1.5);y=np.tanh(3.2*np.sin(2*np.pi*(58*t+5*(1-np.exp(-t*22))))*np.exp(-t*4.5)+1.6*np.sin(2*np.pi*(150*t+9*(1-np.exp(-t*30))))*np.exp(-t*11))
            for d,v in((0,1),(.19,.34),(.38,.13)):put(a+d,y,.85*v)
        elif k=='scratch':
            t=T(.42);p=np.interp(t,[0,.09,.17,.28,.42],[0,1,.25,1.25,-.2])*.16;n=np.convolve(rg.standard_normal(int(.5*sr)),np.ones(5)/5,'same');sp=np.abs(np.gradient(p,1/sr));y=np.interp((p+.06)*sr,np.arange(len(n)),n)*np.minimum(1,sp/1.6);put(a,y*np.minimum(1,(t[-1]-t)*40),1.5)
    if voice:
        import master;master.master(mus,x,_load(voice,sr),path,[(z-.45,z) for z in gag]);return
    x+=mus
    x=np.tanh(x*.9);f=int(.5*sr);x[-f:]*=np.linspace(1,0,f);x*=.85/abs(x).max()
    w=wave.open(path,'wb');w.setparams((1,2,sr,N,'NONE',''));w.writeframes((x*32767).astype('<i2').tobytes())
