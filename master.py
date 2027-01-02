"""Three-bus mix: voice dead center and dry, music wide and carved around the voice, effects wide with real punch."""
import numpy as np,wave,subprocess,re
SR=48000
def eq(x,fn):
    f=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(np.fft.rfft(x)*10**(fn(f)/20),len(x))
bell=lambda f,c,w,g:g*np.exp(-.5*(np.log2(np.maximum(f,1)/c)/w)**2)
hp=lambda f,c:-10*np.log10(1+(c/np.maximum(f,1))**4)
def env(x,att,rel,h=240):
    p=np.maximum.reduceat(np.abs(x),np.arange(0,len(x),h));o=np.zeros(len(p));c=0;a,r=np.exp(-h/(att*SR)),np.exp(-h/(rel*SR))
    for i,z in enumerate(p):c=z+(c-z)*(a if z>c else r);o[i]=c
    return np.interp(np.arange(len(x)),np.arange(len(o))*h,o)
def side(x,seed,lo=220):
    """width that cancels out in mono, so phones hear exactly the same mix with no echo"""
    n=len(x);f=np.fft.rfftfreq(n,1/SR);k=np.arange(0,f[-1]+60,60);ph=np.random.default_rng(seed).uniform(-1.4,1.4,len(k));H=1j*np.exp(1j*np.interp(f,k,ph))/(1+(lo/np.maximum(f,1))**4);return np.fft.irfft(np.fft.rfft(x)*H,n)
def deess(v):
    s=eq(v,lambda f:np.where((f>4800)&(f<11000),0,-90.));r=env(s,.002,.05)/(env(v,.004,.09)+.02);g=np.clip(.33/np.maximum(r,1e-3),.28,1);return v-s*(1-g)
def master(mus,sfx,voice,path,quiet=()):
    N=len(mus);v=voice[:N];v=np.pad(v,(0,N-len(v)));v=deess(eq(v,lambda f:hp(f,95)+bell(f,340,.45,-2.5)+bell(f,3000,.7,1.5)));v/=np.sqrt((v[np.abs(v)>.02]**2).mean())
    talk=np.clip(env(v,.012,.22)/1.2,0,1);talk=np.maximum(talk,np.roll(talk,-int(.03*SR)))
    import music;ED=getattr(music,'EDIT',False)
    m=eq(np.tanh(mus*.8),lambda f:hp(f,42)+bell(f,60,.8,-3)+bell(f,2600,.9,-5)+bell(f,7000,.8,-2));m/=np.sqrt((m**2).mean())+1e-9
    if ED:m=eq(m,lambda f:bell(f,58,1.,3.5)+bell(f,480,1.,2)+bell(f,2600,.9,2.5)+8/(1+(4200/np.maximum(f,1))**4)) # brighter and fuller, like the edits people replay
    s=eq(sfx,lambda f:hp(f,38)+bell(f,55,.7,-3));
    if ED:s=eq(s,lambda f:6/(1+(4500/np.maximum(f,1))**4))
    # owner 2027-01-01: music must never distract. Lower overall, lower again under words, and the lead instruments step out of the voice's own range while someone talks
    lead=eq(m,lambda f:np.where((f>380)&(f<4200),0,-90.));m-=lead*.5*talk
    m*=(.215 if ED else .245)*(1-(.62 if ED else .70)*talk)
    # a hit keeps its first 0.13 s, then drops under the words
    e=env(s,.0008,.03);sl=env(s,.12,.5);crack=np.clip(env(np.maximum(0,e-1.9*sl-.25),.0005,.05)*4,0,1);s*=1-talk*.80*(1-crack)
    for a,z in quiet:
        w=np.ones(N);i,j=int(a*SR),int(z*SR);w[i:j]=.16;s*=np.convolve(w,np.ones(960)/960,'same')
    v*=.52
    Mid=m+s+v;Sd=side(m,1)*.55+side(s,2)*.5;L,R=Mid+Sd,Mid-Sd;f=int(.35*SR);fade=np.ones(N);fade[-f:]=np.linspace(1,0,f)
    np.savez('/tmp/stems.npz',bed=m+s,voice=v);y=np.stack([L,R],1)*fade[:,None];y*=.35/np.abs(y).max()
    t=path+'.raw.wav';w=wave.open(t,'wb');w.setparams((2,2,SR,N,'NONE',''));w.writeframes((y*32767).astype('<i2').tobytes());w.close()
    g=0
    for _ in range(4):# land on -14 LUFS after limiting
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',t,'-af',f'volume={g+6}dB,aresample=192000,alimiter=limit=0.74:attack=1.5:release=45:level=disabled,aresample={SR}','-c:a','pcm_s16le',path],check=True)
        o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',path,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[-1];g+=-14-float(re.search(r'I:\s+(-?[\d.]+)',o).group(1))
