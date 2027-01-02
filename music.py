"""Seven original house tracks, all made from scratch: one base track for creator edits and one per character.
Built on what 54 charting house tracks from 2024 to 2026 share (house_reference.csv): 128 BPM center, mostly minor keys, straight sub,
swung mid bass, off-beat bounce, gritty tops, fills every second and fourth bar. No melody, sample or recording from any of them is used.
python3 music.py            -> out/track_NAME.wav for all seven (calm, build, drop, bright)
A game file picks one:  "music": {"track":"pawn","sections":[[start,end,kind],...]}
kinds: calm (filtered), drop (heavy), build (snare roll), bright (major, checkmate), soft (bright but thin). Gaps are silence.
Every section restarts the beat, so the drop always lands on the hit."""
import numpy as np,zlib
from scipy.signal import butter,sosfilt
SR=48000;T=lambda d:np.arange(int(d*SR))/SR
def flt(x,f,k='low',o=2):return sosfilt(butter(o,np.clip(np.array(f)/(SR/2),1e-4,.95),k,output='sos'),x)
def saw(f,t,n=0):
    y=np.zeros(len(t));m=int(min(n or 60,9000//f))
    for h in range(1,m+1):y+=np.sin(2*np.pi*f*h*t)/h
    return y*.6
def adsr(t,a,r):return np.minimum(1,t/a)*np.clip((t[-1]-t)/r,0,1)
hz=lambda m:440*2**((m-69)/12)
C={}
def once(f):
    def w(*a):
        k=(f.__name__,)+a
        if k not in C:C[k]=f(*a)
        return C[k]
    return w
rs=lambda s:np.random.default_rng(zlib.crc32(s.encode()))
@once
def kick(p=1.0,d=.34):t=T(d);return np.tanh(2.2*np.sin(2*np.pi*(47*p*t+6.5*(1-np.exp(-t*34))))*np.exp(-t*8))+np.exp(-t*420)*.35
@once
def clap():
    t=T(.24);n=flt(rs('c').standard_normal(len(t)),[900,6500],'band');e=sum(np.where(t>=o,np.exp(-(t-o)*q),0) for o,q in((0,160),(.011,160),(.023,20)));return n*e*.9
@once
def hat(o=0):t=T(.2 if o else .05);return flt(rs('h').standard_normal(len(t)),7500,'high')*np.exp(-t*(17 if o else 95))*.5
@once
def shaker():t=T(.08);return flt(rs('s').standard_normal(len(t)),[4500,10000],'band')*np.sin(np.pi*t/.08)**2*.45
@once
def rim():t=T(.06);return (np.sin(2*np.pi*1650*t)+.6*np.sin(2*np.pi*820*t))*np.exp(-t*85)*.7
@once
def snare():t=T(.2);return flt(rs('n').standard_normal(len(t)),[700,7500],'band')*np.exp(-t*19)*.9+np.sin(2*np.pi*190*t)*np.exp(-t*26)*.7
@once
def bongo(f):t=T(.16);return np.sin(2*np.pi*(f*t+2.2*(1-np.exp(-t*45))))*np.exp(-t*24)
@once
def timp(m):t=T(.9);f=hz(m);return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.5*t)*np.exp(-t*6)+.25*np.sin(2*np.pi*f*1.99*t))*np.exp(-t*4.2)*np.minimum(1,t*400)
@once
def sub(m,d):t=T(d);f=hz(m);return np.tanh(1.7*(np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t)))*adsr(t,.006,.04)
@once
def rubber(m,d,cut=900):t=T(d);f=hz(m);x=saw(f,t,40);a=flt(x,cut);b=flt(x,cut*.33);e=np.exp(-t*13);return np.tanh(1.6*(a*e+b*(1-e))+.8*np.sin(2*np.pi*f*t))*adsr(t,.004,.03)
@once
def growl(m,d,w=6.):
    t=T(d);f=hz(m);x=saw(f,t)+saw(f*1.007,t);y=.5-.5*np.cos(2*np.pi*w*t);return np.tanh(2.8*(flt(x,320)*.8+flt(x,[500,1100],'band')*y*1.6+flt(x,[1400,2600],'band')*y**2))*adsr(t,.004,.03)*.8
@once
def pluck(m,d=.28,b=9.):t=T(d);f=hz(m);return (np.sin(2*np.pi*f*t)+.45*np.sin(4*np.pi*f*t)*np.exp(-t*20)+.25*np.sin(6*np.pi*f*t)*np.exp(-t*35))*np.exp(-t*b)*np.minimum(1,t*500)*np.clip((d-t)*60,0,1)
@once
def organ(m,d):t=T(d);f=hz(m);return sum(a*np.sin(2*np.pi*f*h*t+h) for h,a in((.5,.5),(1,1),(1.5,.35),(2,.55),(3,.3),(4,.2)))*(1+.12*np.sin(2*np.pi*6.4*t))*adsr(t,.008,.05)*.5
@once
def piano(m,d):t=T(d);f=hz(m);return sum(np.sin(2*np.pi*f*h*np.sqrt(1+.0004*h*h)*t)*np.exp(-t*(2.2+1.3*h))/h**.85 for h in range(1,9))*adsr(t,.002,.06)*.6
@once
def brass(m,d):t=T(d);f=hz(m);x=saw(f,t)+saw(f*1.006,t);e=np.minimum(1,t/.05);return (flt(x,900)*(1-e*.6)+flt(x,2600)*e*.7)*adsr(t,.018,.07)*.5
@once
def epiano(m,d):t=T(d);f=hz(m);return np.sin(2*np.pi*f*t+1.1*np.exp(-t*5)*np.sin(2*np.pi*f*2*t)+.25*np.exp(-t*18)*np.sin(2*np.pi*f*9*t))*np.exp(-t*2.1)*adsr(t,.004,.08)*.8
@once
def pad(m,d):t=T(d);f=hz(m);return flt(sum(saw(f*q,t,12) for q in(.996,1,1.005)),750)*adsr(t,min(.3,d/3),min(.4,d/3))*.3
@once
def guitar(m,d,seed=1):
    # plucked string, muted like funk rhythm guitar
    n=int(SR/hz(m));N=int(d*SR);b=flt(rs(f'g{seed}{m}').standard_normal(n),5200);y=np.zeros(N);y[:n]=b[:N];k=0
    for i in range(n,N,n):
        e=min(n,N-i);p=y[i-n:i-n+e];y[i:i+e]=.982*(.5*p+.5*np.roll(y[i-n:i],1)[:e])
    t=np.arange(N)/SR;return flt(y,[350,5200],'band')*np.exp(-t*9)*adsr(t,.001,.02)*.9
@once
def log(m,d=.5):t=T(d);f=hz(m);return np.tanh(1.8*np.sin(2*np.pi*(f*t+1.5*(1-np.exp(-t*38))))+.5*np.sin(2*np.pi*f*2*t)*np.exp(-t*16))*np.exp(-t*6.5)*np.clip((d-t)*30,0,1)
@once
def conga(f,o=0):t=T(.22);return (np.sin(2*np.pi*(f*t+1.1*(1-np.exp(-t*70))))+.35*np.sin(2*np.pi*f*1.52*t)*np.exp(-t*30))*np.exp(-t*(15 if o else 30))+flt(rs('k').standard_normal(len(t)),[1200,4000],'band')*np.exp(-t*160)*.5
@once
def grit():t=T(.07);n=flt(rs('q').standard_normal(len(t)),[3800,9500],'band');return np.tanh(3*n)*np.exp(-t*60)*.4
@once
def reese(m,d):t=T(d);f=hz(m);x=saw(f*.994,t,24)+saw(f*1.006,t,24);return flt(np.tanh(1.5*x),[180,900],'band')*adsr(t,.01,.05)*.7
@once
def stab(ch,d,cut):t=T(d);x=sum(saw(hz(n),t,26)+saw(hz(n)*1.004,t,26) for n in ch);return (flt(x,cut)*np.exp(-t*10)+flt(x,cut*.4)*.35)*adsr(t,.003,.04)*.22
@once
def cow(f=560.):t=T(.18);return flt(np.sign(np.sin(2*np.pi*f*t))+np.sign(np.sin(2*np.pi*f*1.48*t)),[500,3500],'band')*np.exp(-t*20)*.4
# steps are sixteenths. ch: chords per bar (calm/drop), hi: chords per bar for the checkmate ending
TR=dict(
 creator=dict(bpm=128,why='Dark, deep and sparse. Sits under a real voice.',ch=[[45,48,52],[45,48,52],[41,45,48],[43,47,50]],hi=[[45,48,52],[41,45,48],[48,52,55],[43,47,50]]),
 pawn=dict(bpm=130,why='Bouncy tech house that loses its mind.',ch=[[53,56,60],[53,56,60],[49,53,56],[51,55,58]],hi=[[56,60,63],[51,55,58],[53,56,60],[49,53,56]]),
 knight=dict(bpm=132,why='Disco house with a funk guitar. Always hustling.',ch=[[50,53,57],[50,53,57],[48,52,55],[50,53,57]],hi=[[53,57,60],[48,52,55],[50,53,57],[46,50,53]]),
 bishop=dict(bpm=127,why='Soulful organ house. He is selling you something.',ch=[[48,51,55],[53,56,60],[51,55,58],[55,59,62]],hi=[[51,55,58],[56,60,63],[53,56,60],[58,62,65]]),
 rook=dict(bpm=124,why='Dark, heavy house that marches in a straight line.',ch=[[40,43,47],[40,43,47],[40,43,47],[38,42,45]],hi=[[43,47,50],[40,43,47],[48,52,55],[38,42,45]]),
 queen=dict(bpm=122,why='Smooth afro house. Never raises her voice.',ch=[[54,57,61,64],[50,54,57,61],[47,50,54,57],[49,53,56,59]],hi=[[50,54,57,61],[52,56,59,62],[54,57,61,64],[57,61,64,68]]),
 king=dict(bpm=129,why='Big room brass, with a nervous hat underneath.',ch=[[43,46,50],[51,55,58],[48,51,55],[50,54,57]],hi=[[46,50,53],[53,57,60],[43,46,50],[51,55,58]]))
def section(nm,kind,L):
    """one section of one track, as (drums, tonal) before mixing"""
    S=TR[nm];q=60/S['bpm']/4;N=int(L*SR)+SR;D=np.zeros(N);B=np.zeros(N);M=np.zeros(N);bright=kind in('bright','soft');hard=kind in('drop','bright')
    def put(o,s,a,v=1,sw=0):
        i=int((s*q+(sw*q if s%2 else 0))*SR);n=min(len(a),N-i)
        if n>0 and s*q<L:o[i:i+n]+=a[:n]*v
    if kind=='build':
        n=max(1,int(L/q))
        for s in range(n):
            k=s/n
            if k>.5 or s%2==0:put(D,s,snare(),.15+.6*k*k)
            if k>.75:put(D,s+.5,snare(),.5*k)
        t=T(L);R=flt(rs('b').standard_normal(len(t)),[600,5000],'band')*(t/L)**2*.35+np.sin(2*np.pi*np.cumsum(180+700*(t/L)**2)/SR)*(t/L)**2*.25;M[:len(R)]+=R
        for b in range(0,n,4):put(B,b,sub(S['ch'][0][0]-12,q*2),.5)
        return D,B,M
    CH=S['hi'] if bright else S['ch'];SW=.16;vel=rs(nm+kind).uniform(.72,1.0,4096);vi=0
    def v(x):
        nonlocal vi;vi+=1;return x*vel[vi%4096]
    def tops(o,a,shake=1):
        """no two hits the same, swung a little late, kick stays straight"""
        for s in range(16):
            if shake:put(D,o+s,shaker(),v(.42 if s%4==2 else .22)*a,SW)
            if s in(3,6,7,11,14,15):put(D,o+s,grit(),v(.5)*a,SW)
        for s in(2,6,10,14):put(D,o+s,hat(1),v(.5)*a)
    for b in range(int(L/(16*q))+1):
        c=CH[b%4];r=c[0]-12 if c[0]>47 else c[0];o=b*16;low=r-12 if r>40 else r;f2=b%2==1;f4=b%4==3;K=(0,4,8,12)
        def four(p=1.,d=.3,g=.95):
            for s in K:put(D,o+s,kick(p,d),g)
            if f4 and hard:put(D,o+14,kick(p,d),g*.75);put(D,o+15,kick(p,d),g*.55)
        def claps(g):
            for s in(4,12):put(D,o+s,clap(),g)
            if f4 and hard:put(D,o+15,clap(),g*.5)
        lo=low if low>=29 else low+12
        if nm=='creator':
            # room for a real voice: no chords in the middle, bass and tops only
            four(.95,.32,.9);claps(.5 if hard else .28);tops(o,.42 if hard else .18)
            for s,u in((2,0),(6,0),(10,0),(14,0 if not f2 else 3)):put(B,o+s,sub(lo,round(q*1.7,4)),.8)
            for s in((3,7,11) if not f2 else (3,7,13)):put(B,o+s,reese(lo+12,round(q*1.1,4)),.42 if hard else .2,SW)
            put(M,o,pad(c[0]+12,q*16),.2)
            for s,k in(((3,2),(11,0)) if not f2 else ((6,1),(14,0))):put(M,o+s,pluck(c[k]+24,.4,7.),.15)
        elif nm=='pawn':
            four(1.04,.27);claps(.8 if hard else .4);tops(o,.9 if hard else .4)
            P=((2,0),(3,0),(6,0),(7,12),(10,0),(11,0),(14,3))if not f2 else((2,0),(3,0),(6,0),(7,12),(10,-2),(13,3),(14,5),(15,7))
            for s,u in P:
                put(B,o+s,sub(lo+(u if u<12 else 0),round(q*.95,4)),.62);put(B,o+s,(growl(lo+12+u,round(q*1.05,4),16. if s%2 else 8.) if kind=='drop' else rubber(lo+12+u,round(q*.95,4),1500 if hard else 700)),.62 if kind=='drop' else .55,SW)
            for s,k,u in(((0,0,24),(3,1,24),(6,2,24),(8,0,36),(11,2,24)) if not f2 else ((0,2,24),(3,0,36),(5,2,24),(8,1,24),(10,0,24))):put(M,o+s,pluck(c[k]+u,.18,16.),.24 if kind!='drop' else .13,SW)
            if hard:
                for s in(3,6,11):put(M,o+s,stab(tuple(n+12 for n in c),round(q*1.6,4),2600),.8 if bright else .5,SW)
            if bright:
                for s in(0,6,10):[put(M,o+s,piano(n+12,round(q*2.6,4)),.22) for n in c]
        elif nm=='knight':
            four(1.,.27,.92);claps(.7 if hard else .35);tops(o,.8 if hard else .35)
            P=((0,0),(2,12),(3,0),(5,7),(6,12),(8,0),(10,12),(11,10),(14,7))if not f2 else((0,0),(2,12),(3,0),(6,12),(7,10),(8,7),(10,5),(12,3),(14,2))
            for s,u in P:put(B,o+s,rubber(lo+u,round(q*1.1,4),1500 if hard else 700),.72,SW)
            G=((0,1),(2,.6),(3,1),(6,1),(7,.6),(10,1),(11,.6),(14,1))
            for s,g_ in G:[put(M,o+s,guitar(n+12,round(q*1.3,4),k),.30*g_,SW) for k,n in enumerate(c)]
            for s in((4,13) if not f2 else (4,10,13)):put(M,o+s,stab(tuple(n+12 for n in c),round(q*2,4),3200 if hard else 1200),.7,SW)
            for s,f in((3,330.),(6,250.),(11,390.)):put(D,o+s,conga(f),v(.3),SW)
            if bright:[put(M,o,pad(n+12,q*16),.22) for n in c]
        elif nm=='bishop':
            four(.98,.3,.92);claps(.85 if hard else .5);tops(o,.6 if hard else .3)
            for s in((0,3,6,10,13) if kind!='soft' else (0,6)):[put(M,o+s,organ(n+12,round(q*(1.7 if kind!='soft' else 5),4)),.25,SW) for n in c+[c[0]+12]]
            if hard:
                for s in(3,6,11,14):[put(M,o+s,piano(n+12,round(q*2,4)),.17,SW) for n in c]
            for s,u in(((2,0),(3,0),(6,-5),(10,0),(11,3),(14,5)) if not f2 else ((2,0),(3,0),(6,-5),(9,-2),(10,0),(14,2))):put(B,o+s,organ(lo+u,round(q*1.3,4)),.5,SW);put(B,o+s,sub(lo+u,round(q*1.2,4)),.6)
        elif nm=='rook':
            for s in K:put(D,o+s,kick(.86,.42),1.05)
            for s,g_ in((4,.8),(7,.2),(10,.25),(12,.8),(15,.35)):put(D,o+s,snare(),v(g_*(.7 if hard else .4)))
            if f4:[put(D,o+s,snare(),.25+.1*k) for k,s in enumerate((12,13,14,15))]
            tops(o,.45 if hard else .2,0)
            for s in(2,3,6,7,10,11,14,15):put(B,o+s,sub(lo,round(q*.9,4)),.6);put(B,o+s,reese(lo+12+(3 if f2 and s>13 else 0),round(q*.95,4)),.6 if hard else .3,SW*.5)
            for s in((0,8) if hard else (0,)):put(B,o+s,brass(c[0],round(q*4,4)),.32);put(M,o+s,brass(c[2],round(q*4,4)),.2)
            put(M,o,timp(lo+12),.35)
            if kind=='drop':put(B,o+4,growl(lo,round(q*2,4),3.),.5);put(B,o+12,growl(lo,round(q*2,4),6.),.5)
        elif nm=='queen':
            four(.93,.34,.85)
            if hard:claps(.3)
            for s in(4,12):put(D,o+s,rim(),.4)
            for s in range(16):put(D,o+s,shaker(),v(.4 if s%4==2 else .24),SW)
            for s,f,op in((0,210.,0),(3,280.,1),(5,350.,0),(6,280.,1),(8,210.,0),(10,350.,1),(11,350.,0),(14,280.,1)):put(D,o+s,conga(f,op),v(.34 if hard else .22),SW)
            for s,u in(((0,0),(3,0),(6,7),(10,0),(13,-2)) if not f2 else ((0,0),(3,0),(7,10),(10,7),(13,3))):put(B,o+s,log(lo+u,.45),.85)
            for s in((2,7,10) if not f2 else (2,9)):[put(M,o+s,epiano(n+12,round(q*5,4)),.2,SW) for n in c]
            [put(M,o,pad(n+12,q*16),.17) for n in c]
            if kind=='drop':
                for s,k in((0,3),(3,2),(6,1),(11,3)):put(M,o+s,pluck(c[k]+24,.35,8.),.2,SW)
            if bright:[put(M,o+s,piano(c[k]+24,round(q*3,4)),.2,SW) for s,k in((0,3),(3,2),(6,3),(10,1))]
        elif nm=='king':
            four(1.,.28);claps(.7 if hard else .35);tops(o,.6 if hard else .25)
            for s in range(16):put(D,o+s,hat(),v(.18+.16*(s/16)))
            if f4:[put(D,o+s,timp(lo+12),.38) for s in(8,10,12,13,14,15)]
            F=((0,2),(3,1.5),(6,2),(8,2),(11,1.5),(14,2))if not f2 else((0,2),(4,2),(6,1.5),(8,7))
            if kind!='calm':[put(M,o+s,brass(n+12,round(q*d,4)),.22) for s,d in F for n in c]
            else:[put(M,o+s,pluck(c[int(s)%3]+24,.18,18.),.24,SW) for s in(0,2,3,6,8,10,11,14)];put(M,o,brass(c[0]+12,round(q*6,4)),.16)
            for s,u in((2,0),(3,0),(6,0),(7,12),(10,0),(11,0),(14,7 if f2 else 0)):put(B,o+s,sub(lo+(u if u<12 else 0),round(q*.95,4)),.6);put(B,o+s,rubber(lo+12+u,round(q,4),1100),.5,SW)
            if kind=='drop':put(B,o+2,growl(lo+12,round(q*1.6,4),8.),.45);put(B,o+10,growl(lo+12,round(q*1.6,4),12.),.45)
    return D,B,M
def mix(nm,kind,L):
    D,B,M=section(nm,kind,L);q=60/TR[nm]['bpm']/4;n=len(D);t=np.arange(n)/SR
    if kind!='build':p=1-.66*np.exp(-((t%(4*q)))*11);B=B*p;M=M*(1-(1-p)*.8)
    if kind=='calm':# heard through a wall, and the wall gets thinner
        k=np.clip(t/max(L,1),0,1)*.45;x=D+B+M;lo=flt(x,520 if nm!='creator' else 1100);x=lo*(1-k)+flt(x,3200)*k+flt(M,[400,3500],'band')*.5
    elif kind=='soft':x=flt(D,900)*.55+B*.5+M*1.3
    else:x=D+B*.85+M*1.7
    x=x+flt(x,260,'high')*(.9 if nm!='creator' else .5);x=np.tanh(x*.8);x=x[:int(L*SR)].copy();f=min(len(x),int(.012*SR));x[-f:]*=np.linspace(1,0,f);r=np.sqrt((x**2).mean())+1e-9
    return x/r*{'calm':.8,'soft':.8,'build':.7,'drop':1.1,'bright':1.05}[kind]
# ---- the edit track, second version (owner 2026-12-31: same approach as the big edits, never the same sound). Ours is a chess clock.
# 124 BPM house: a ticking clock, a four on the floor kick, a rolling round bass, muted piano and low strings. No cowbell, no distorted 808, no phonk.
# Before a big line the floor stops for one beat and only the clock is heard. Then someone slaps the clock and everything lands.
EDIT=False;BP=60/124
@once
def tick(hi=0):t=T(.09);f=2350 if hi else 1780;return (np.sin(2*np.pi*f*t)*np.exp(-t*95)+.6*np.sin(2*np.pi*f*2.41*t)*np.exp(-t*160)+.35*np.sin(2*np.pi*310*t)*np.exp(-t*70)+flt(rs('t').standard_normal(len(t)),[3000,9000],'band')*np.exp(-t*420)*.8)*.8
@once
def slap():# the clock button, hit hard: wood, a click, and a low thump under it
    t=T(.7);n=rs('q').standard_normal(len(t));return np.tanh(1.8*(flt(n,[500,3800],'band')*np.exp(-t*55)*1.3+np.sin(2*np.pi*185*t)*np.exp(-t*30)*.8+np.sin(2*np.pi*(44*t+3.2*(1-np.exp(-t*22))))*np.exp(-t*5.5)*1.2))
@once
def roll(m,d):t=T(d);f=hz(m);return np.tanh(1.5*(np.sin(2*np.pi*f*t)+.42*np.sin(4*np.pi*f*t)*np.exp(-t*7)+.18*flt(saw(f*2,t,12),700)*np.exp(-t*10)))*adsr(t,.006,.035)
@once
def strg(m,d):t=T(d);f=hz(m);v=1+.004*np.sin(2*np.pi*5.2*t);x=saw(f,t)+saw(f*1.005,t)+saw(f*.994,t);return flt(x,[180,2400],'band')*adsr(t,.05,.12)*.34
def editsec(k,L,o0=0.):
    """one section. o0 = where we are in the track, so the groove keeps counting instead of starting over at every section"""
    q=BP/4;N=int(L*SR)+2*SR;D=np.zeros(N);B=np.zeros(N);M=np.zeros(N);K=np.zeros(N)
    def put(o,s,a,v=1):
        i=int(round((s*q-o0)*SR));c=0
        if i<0:c=-i;i=0
        n=min(len(a)-c,N-i)
        if n>0 and s*q-o0<L:o[i:i+n]+=a[c:c+n]*v
    R=(38,34,31,33) # D, Bb, G, A minor side of D
    MEL=((0,74),(3,77),(6,76),(10,69)),((0,74),(3,77),(6,81),(12,79)),((0,70),(3,74),(6,77),(10,76)),((0,69),(3,73),(6,76),(8,79),(12,77))
    for b in range(int(o0/(16*q)),int((o0+L)/(16*q))+1):
        o=b*16;r=R[b%4]
        for s in range(0,16,2):put(K,o+s,tick((s//2)%2),.42 if s%4==0 else .30)
        put(M,o,pad(r+24,q*16.6),.62)
        for m,n in MEL[(b)%4]:put(M,o+m,piano(n-12,q*3.4),.50);put(M,o+m,pluck(n,.2,14.),.13)
        for s in(0,10):put(M,o+s,strg(r+12,q*5),.55);put(M,o+s,strg(r+19,q*5),.32)
        fill=k=='drop' and b%2==1 # every second bar the floor steps back for one beat: the clock keeps going, then the slap
        for s,u in((2,0),(3,0),(6,0),(7,12),(10,0),(11,0),(14,0),(15,7 if b%2 else 0)):None if fill and s>=12 else put(B,o+s,roll(r+u,round(q*1.5,4)),.95 if s%4==2 else .62)
        for s in(0,4,8,12):
            if not(fill and s==12):put(D,o+s,kick(1.0,.30),1. if k=='drop' else .72)
        if fill:
            for s in range(12,16):put(K,o+s,tick(s%2),.8)
        if k=='drop' and b%2==0:put(D,o,slap(),.42)
        put(B,o,roll(r,round(q*1.2,4)),.5);put(B,o+8,roll(r,round(q*1.2,4)),.5)
        if k=='drop':
            for s in(4,12):
                if not(fill and s==12):put(D,o+s,clap(),.62)
            for s in(2,6,10,14):put(D,o+s,hat(1),.42)
            for s in range(16):put(D,o+s,shaker(),.34 if s%2 else .2)
    n=int(L*SR);x=D+B*(1. if k=='drop' else .82)+M*(.80 if k=='drop' else 1.0)+K
    if k=='thin':# lighter, not empty. The last beat before the next hit is only the clock and the room of the pad
        z=min(n,int(BP*SR));w=np.ones(len(x));w[n-z:]=0;w=np.convolve(w,np.ones(480)/480,'same');u=np.linspace(0,1,z)
        x=(D+B*.82)*w+M*(.45+.55*w)+K*(1+1.1*(1-w));sw=flt(rs('r').standard_normal(z),[700,6500],'band')*u**2.4*.34;x[n-z:n]+=sw
    x=np.tanh(.92*x)
    if k=='drop' and o0>.2:a=slap();c=min(len(a),n);x[:c]+=a[:c]*.95
    x=x[:n].copy();f=min(288,n//4);x[:f]*=np.linspace(.3,1,f);x[-f:]*=np.linspace(1,.3,f);return x
# ---- one soundtrack per creator (owner 2027-01-01). GothamChess keeps the chess clock above ('edit'). Each has its own tempo, key, bass, lead,
# its own little clock (the sound that keeps going when the floor stops) and its own hit. All written from scratch, instrumental, no samples.
CREATORS=dict(gotham='edit',anna='anna',witty='witty',rosen='rosen',botez='botez',hikaru='hikaru')
@once
def bell(m,d):t=T(d);f=hz(m);return sum(a*np.sin(2*np.pi*f*h*t)*np.exp(-t*k) for h,a,k in((1,1,3.2),(2.76,.45,6),(5.4,.22,11),(8.9,.1,20)))*np.minimum(1,t*600)*np.clip((d-t)*30,0,1)*.6
@once
def clink():t=T(.12);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in((3150,60),(4720,80),(6890,110)))*.3
@once
def crack():t=T(.8);n=rs('ice').standard_normal(len(t));g=sum(np.where(t>=o,np.exp(-(t-o)*q),0)*a for o,q,a in((0,130,1),(.019,190,.7),(.045,90,.6),(.09,40,.3)));return np.tanh(1.7*(flt(n,[1500,9000],'band')*g*1.3+np.sin(2*np.pi*(42*t+3*(1-np.exp(-t*20))))*np.exp(-t*5)*1.2+clinkpad(t)))
def clinkpad(t):return sum(np.sin(2*np.pi*f*t)*np.exp(-t*7) for f in(2210,3370,4930))*.14
@once
def horn(m,d):t=T(d);f=hz(m);x=saw(f,t,14)+saw(f*1.003,t,14);return flt(x,520+f)*adsr(t,min(.16,d/3),min(.3,d/3))*.42
@once
def acid(m,d,cut):
    t=T(d);x=saw(hz(m),t);N=6;k=len(x)//N+1;y=np.zeros(len(x)) # a filter that closes as the note rings
    for i in range(N):
        fc=180+cut*np.exp(-i*.75);w=np.clip(1-np.abs((np.arange(len(x))-(i+.5)*k)/k),0,1);y+=(flt(x,fc,o=3)+1.6*flt(x,[fc*.85,fc*1.15],'band'))*w
    return np.tanh(1.5*y)*adsr(t,.003,.02)*.75
@once
def ufo(m,m2,d):t=T(d);g=np.clip(t/(d*.3),0,1);f=hz(m)*(hz(m2)/hz(m))**(g*g*(3-2*g))*(1+.012*np.sin(2*np.pi*6.1*t)*np.clip(t*3,0,1));p=2*np.pi*np.cumsum(f)/SR;return (np.sin(p)+.22*np.sin(2*p)+.08*np.sin(3*p))*adsr(t,.04,.12)*.5
@once
def radar():t=T(.14);return (np.sin(2*np.pi*(1250*t))+.4*np.sin(2*np.pi*2500*t))*np.exp(-t*32)*.45
@once
def zap():t=T(.8);p=2*np.pi*(70*t+ (2600/17)*(1-np.exp(-t*17)));return np.tanh(1.5*(np.sin(p)*np.exp(-t*9)+.5*np.sin(1.5*p)*np.exp(-t*14)+np.sin(2*np.pi*(40*t+4*(1-np.exp(-t*18))))*np.exp(-t*4.5)))
@once
def kali(m,d=.6):t=T(d);f=hz(m);return (np.sin(2*np.pi*f*t)*np.exp(-t*6)+.3*np.sin(2*np.pi*f*5.9*t)*np.exp(-t*38)+.12*np.sin(2*np.pi*f*2*t)*np.exp(-t*9))*np.minimum(1,t*900)*np.clip((d-t)*20,0,1)*.9
@once
def wood(f=640.):t=T(.1);return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.63*t)*np.exp(-t*40))*np.exp(-t*62)*.7
@once
def snaptrap():t=T(.7);n=rs('trap').standard_normal(len(t));return np.tanh(1.9*(flt(n,[900,7000],'band')*np.exp(-t*90)*1.2+np.sin(2*np.pi*410*t)*np.exp(-t*38)+np.sin(2*np.pi*(45*t+2.6*(1-np.exp(-t*24))))*np.exp(-t*6)*1.2+.5*flt(n,[300,1100],'band')*np.exp(-np.maximum(0,t-.05)*26)*(t>.05)))
@once
def upright(m,d):t=T(d);f=hz(m);return np.tanh(1.3*(np.sin(2*np.pi*f*t)+.55*np.sin(4*np.pi*f*t)*np.exp(-t*6)+.3*np.sin(6*np.pi*f*t)*np.exp(-t*10)+flt(rs('ub').standard_normal(len(t)),[500,2200],'band')*np.exp(-t*120)*.4))*np.exp(-t*2.6)*adsr(t,.004,.04)
@once
def snap():t=T(.13);return flt(rs('fs').standard_normal(len(t)),[1700,4200],'band')*(np.exp(-t*75)+.6*np.where(t>.012,np.exp(-(t-.012)*60),0))*1.3
@once
def ride():t=T(.35);return (flt(rs('rd').standard_normal(len(t)),[5500,13000],'band')*np.exp(-t*12)*.35+np.sin(2*np.pi*3900*t)*np.exp(-t*20)*.06)
@once
def vibes(m,d):t=T(d);f=hz(m);return (np.sin(2*np.pi*f*t)+.28*np.sin(2*np.pi*f*4*t)*np.exp(-t*14))*np.exp(-t*2.4)*(1+.22*np.sin(2*np.pi*5.5*t))*adsr(t,.003,.08)*.62
@once
def mute(m,d):t=T(d);f=hz(m)*(1-.03*np.exp(-t*30));p=2*np.pi*np.cumsum(f)/SR;x=sum(np.sin(h*p)/h**.6 for h in range(1,13));return flt(x,[700,2300],'band')*adsr(t,.02,.05)*.42
@once
def ball():t=T(.05);return np.sin(2*np.pi*2950*t)*np.exp(-t*150)*.55+np.sin(2*np.pi*1400*t)*np.exp(-t*120)*.3
@once
def jackpot():t=T(.9);y=sum(np.where(t>=o,np.sin(2*np.pi*f*(t-o))*np.exp(-np.maximum(0,t-o)*9),0) for o,f in((0,1568),(.055,2093),(.11,2637),(.165,3136)));return np.tanh(1.4*(y*.38+np.sin(2*np.pi*(44*t+3.2*(1-np.exp(-t*22))))*np.exp(-t*5.5)*1.2+flt(rs('jp').standard_normal(len(t)),[700,5000],'band')*np.exp(-t*70)))
@once
def tom(f):t=T(.55);return np.tanh(1.6*(np.sin(2*np.pi*(f*t+2.4*(1-np.exp(-t*26))))*np.exp(-t*7.5)+flt(rs('tm').standard_normal(len(t)),[300,2600],'band')*np.exp(-t*60)*.35))
@once
def lead(m,d):t=T(d);f=hz(m);x=sum(saw(f*q,t) for q in(.991,1,1.009));return flt(x,3400)*adsr(t,.004,.03)*np.exp(-t*3)*.26
@once
def rain():t=T(.07);return flt(rs('rn').standard_normal(len(t)),[2600,7800],'band')*np.exp(-t*70)*.5+np.sin(2*np.pi*980*t)*np.exp(-t*110)*.3
@once
def thunder():t=T(1.5);n=rs('th').standard_normal(len(t));return np.tanh(2*(flt(n,[1200,8000],'band')*np.exp(-t*45)*1.2+flt(n,[40,260],'band',1)*np.exp(-t*3.2)*1.5+np.sin(2*np.pi*(41*t+4*(1-np.exp(-t*20))))*np.exp(-t*4.5)))
CT=dict(
 anna=dict(bpm=122,why='Ice bells and far off horns in a frozen fortress.',R=(30,38,33,28),hit=crack),
 witty=dict(bpm=128,why='Squelching bass and a flying saucer lead.',R=(28,29,28,31),hit=zap),
 rosen=dict(bpm=118,why='Quiet wooden forest groove. Something is waiting in there.',R=(33,31,29,31),hit=snaptrap),
 botez=dict(bpm=126,why='Casino swing with an upright bass and finger snaps.',R=(36,32,29,31),hit=jackpot),
 hikaru=dict(bpm=132,why='Storm arena. Stadium toms and a racing lead.',R=(27,35,30,34),hit=thunder))
def creatorsec(nm,k,L,o0=0.):
    S=CT[nm];BQ=60/S['bpm'];q=BQ/4;N=int(L*SR)+2*SR;D=np.zeros(N);B=np.zeros(N);M=np.zeros(N);K=np.zeros(N);drop=k=='drop';SW=dict(botez=.3,rosen=.18,anna=.1).get(nm,0)
    def put(o,s,a,v=1,sw=0):
        i=int(round(((s+(sw if int(s)%2 else 0))*q-o0)*SR));c=0
        if i<0:c=-i;i=0
        n=min(len(a)-c,N-i)
        if n>0 and s*q-o0<L:o[i:i+n]+=a[c:c+n]*v
    for b in range(int(o0/(16*q)),int((o0+L)/(16*q))+1):
        o=b*16;j=b%4;r=S['R'][j];odd=b%2==1;fill=drop and odd;ok=lambda s:not(fill and s>=12)
        for s in(0,4,8,12):
            if ok(s):put(D,o+s,kick(dict(hikaru=1.06,rosen=.92).get(nm,1.),.3),(1. if drop else .68)*(.85 if nm=='rosen' else 1))
        if nm=='anna':
            for s in range(0,16,2):put(K,o+s,clink(),.34 if s%4 else .2)
            mn=3 if j==0 else 4;c=(r+24,r+24+mn,r+31)
            for n in c:put(M,o,pad(n,q*16.6),.42)
            put(M,o,horn(r+24,q*9),.5);put(M,o+10,horn(r+31,q*5),.36)
            for s,n in(((0,90),(3,88),(6,85),(11,81)),((0,86),(3,90),(6,93),(12,90)),((0,88),(3,85),(6,81),(10,85)),((0,83),(4,88),(7,92),(12,95)))[j]:put(M,o+s,bell(n-12,.9),.46,SW)
            for s,u in((2,0),(3,0),(6,0),(10,0),(11,7),(14,12 if odd else 0)):ok(s) and put(B,o+s,roll(r+u,round(q*1.6,4)),.9 if s%4==2 else .6,SW)
        elif nm=='witty':
            for s in(0,6,12):put(K,o+s,radar(),(.5,.3,.2)[s//6])
            for s,u in enumerate((0,0,12,0,0,13,0,12,0,0,15,0,12,1,0,12)):
                if s not in(4,9) and ok(s):put(B,o+s,acid(r+12+u,round(q*.95,4),(2300 if drop else 750)*(1+.3*np.sin(b*1.3))),.5 if s%4 else .32)
            for s in(2,6,10,14):ok(s) and put(B,o+s,sub(r,round(q*1.7,4)),.72)
            put(M,o,pad(r+24,q*16.6),.45);put(M,o,pad(r+31,q*16.6),.3)
            for s,a_,z_,d in(((0,64,71,10),),((2,71,72,6),(9,72,67,6)),((0,67,76,10),),((0,76,77,5),(6,77,71,9)))[j]:put(M,o+s,ufo(a_,z_,round(q*d,4)),.34)
        elif nm=='rosen':
            for s in(0,3,6,8,11,14):put(K,o+s,wood((640.,760.,540.)[s%3]),.34 if s%8 else .24,SW)
            mn=3 if j==0 else 4;put(M,o,pad(r+24,q*16.6),.4);put(M,o,pad(r+24+mn,q*16.6),.28)
            for s,n in(((0,69),(3,72),(5,76),(8,74),(11,72),(14,67)),((0,71),(3,74),(6,79),(10,76)),((0,69),(3,72),(5,77),(8,76),(11,72),(14,69)),((0,67),(3,71),(6,74),(8,79),(12,76)))[j]:put(M,o+s,kali(n),.55,SW);put(M,o+s+3,kali(n+12),.12,SW)
            for s,u in((0,0),(3,0),(6,7),(10,0),(13,-2 if odd else 5)):ok(s) and put(B,o+s,log(r+u,.5),.85,SW)
            for s,f,op in((2,300.,0),(5,360.,1),(7,300.,0),(10,240.,1),(13,360.,0)):put(D,o+s,conga(f,op),.34 if drop else .2,SW)
        elif nm=='botez':
            for s in range(0,16):put(K,o+s,ball(),.3 if s%4==0 else .15 if s%2==0 else .09,SW)
            W=((0,3,7,10),(12,11,7,4),(0,3,7,8),(0,4,7,10))[j]
            for i,u in enumerate(W):ok(i*4) and put(B,o+i*4,upright(r+u,round(q*3.6,4)),.95)
            for s,u in((7,W[1]),(14,W[3]-1)):ok(s) and put(B,o+s,upright(r+u,round(q*1.4,4)),.5,SW)
            mn=4 if j==3 else 3 if j!=1 else 4;ch=(r+36,r+36+mn,r+43,r+36+(10 if j!=1 else 11))
            for s in((3,10) if not odd else (0,6,11)):[put(M,o+s,vibes(n-12 if n>76 else n,round(q*3.5,4)),.26,SW) for n in ch]
            for s,n,d in(((6,75,1.5),(8,79,1.5),(10,78,1.2),(11,75,3)),(),((4,72,1.5),(6,75,1.5),(8,77,1.3),(9,78,1.2),(10,79,4)),((3,77,1.5),(5,74,1.3),(6,71,4)))[j]:put(M,o+s,mute(n,round(q*d,4)),.5,SW)
            for s in(4,12):put(D,o+s,snap(),.75)
            for s in(0,4,7,8,12,15):put(D,o+s,ride(),.5 if drop else .28,SW)
        elif nm=='hikaru':
            for s in range(0,16,2):put(K,o+s,rain(),.42 if s%4==0 else .28)
            mn=3 if j==0 else 4;c=(r+36,r+36+mn,r+43,r+48)
            put(M,o,pad(r+24,q*16.6),.5);put(M,o,pad(r+31,q*16.6),.35)
            for s,i in enumerate((0,1,2,3,2,1,2,0,1,2,3,2,3,2,1,2)):
                if drop or s%2==0:put(M,o+s,lead(c[i]+(12 if j==3 and s>7 else 0),round(q*1.2,4)),.62 if drop else .36)
            for s,u in((1,0),(2,0),(3,0),(5,0),(6,0),(7,12),(9,0),(10,0),(11,0),(13,0),(14,7),(15,0)):ok(s) and put(B,o+s,roll(r+12+u if r<30 else r+u,round(q*.95,4)),.74 if s%4==2 else .5)
            for s,f in(((3,92.),(6,92.),(11,70.)) if not odd else ((10,110.),(12,110.),(13,92.),(14,80.),(15,66.))):put(D,o+s,tom(f),.6 if drop else .34)
        if fill:
            tk=dict(anna=clink(),witty=radar(),rosen=wood(700.),botez=ball(),hikaru=rain())[nm]
            for s in range(12,16):put(K,o+s,tk,.7)
        if drop:
            if nm!='botez':
                for s in(4,12):ok(s) and put(D,o+s,clap(),dict(anna=.42,rosen=.34).get(nm,.62))
            if nm not in('rosen','botez'):
                for s in(2,6,10,14):put(D,o+s,hat(1),.36)
            for s in range(16):put(D,o+s,shaker(),.3 if s%2 else .18,SW)
            if b%4==0:put(D,o,S['hit'](),.36)
    n=int(L*SR);x=D+B*(1. if drop else .82)+M*(.8 if drop else 1.)+K
    if k=='build':
        t=np.arange(n)/SR;u=t/max(L,.1);x[:n]+=flt(rs('b').standard_normal(n),[600,5000],'band')*u**2*.4
        for s in range(int(L/q)):
            if s/(L/q)>.5 or s%2==0:put(D*0,0,snare()) if 0 else None;i=int(s*q*SR);a=snare()*(.1+.4*(s*q/L)**2);c=min(len(a),n-i);x[i:i+c]+=a[:c]
    if k=='thin':
        z=min(n,int(BQ*SR));w=np.ones(len(x));w[n-z:]=0;w=np.convolve(w,np.ones(480)/480,'same');u=np.linspace(0,1,z)
        x=(D+B*.82)*w+M*(.45+.55*w)+K*(1+1.1*(1-w));x[n-z:n]+=flt(rs('r').standard_normal(z),[700,6500],'band')*u**2.4*.34
    x=np.tanh(.92*x)*dict(anna=1.06,witty=1.17,rosen=1.25,botez=1.19,hikaru=1.1)[nm] # same weight as the clock track under a voice
    if drop and o0>.2:a=S['hit']();c=min(len(a),n);x[:c]+=a[:c]*.85
    x=x[:n].copy();f=min(288,n//4);x[:f]*=np.linspace(.3,1,f);x[-f:]*=np.linspace(1,.3,f);return x
def score(nm,secs,N):
    global EDIT;EDIT=nm=='edit' or nm in CT
    if EDIT:
        x=np.zeros(N)
        for a,z,k in secs:
            i=int(a*SR);y=(creatorsec(nm,k,z-a,a-secs[0][0]) if nm in CT else editsec(k,z-a,a-secs[0][0]))[:max(0,N-i)];x[i:i+len(y)]+=y
        return x
    x=np.zeros(N)
    for a,z,k in secs:
        i=int(a*SR);y=mix(nm,k,z-a)[:max(0,N-i)];x[i:i+len(y)]+=y
    return x
def even(end,mate=None):
    """default plan for a creator edit: base beat throughout, brighter after checkmate"""
    return [[0,mate or end,'drop']]+([[mate+.15,end,'bright']] if mate else [])
if __name__=='__main__':
    import wave
    for nm,S in TR.items():
        b=60/S['bpm']*4;sec=[[0,4*b,'calm'],[4*b,5*b,'build'],[5*b,9*b,'drop'],[9*b,13*b,'bright']] if nm!='creator' else [[0,4*b,'calm'],[4*b,12*b,'drop']]
        x=score(nm,sec,int(sec[-1][1]*SR));x*=.6/np.abs(x).max()*1.0;w=wave.open(f'out/track_{nm}.wav','wb');w.setparams((1,2,SR,len(x),'NONE',''));w.writeframes((x*32767).astype('<i2').tobytes());w.close();F=np.abs(np.fft.rfft(x))**2;f=np.fft.rfftfreq(len(x),1/SR);tot=F.sum();print(nm,round(len(x)/SR,1),'s',[round(100*F[(f>=a)&(f<z)].sum()/tot,1) for a,z in((20,90),(90,250),(250,1000),(1000,4000),(4000,16000))])
