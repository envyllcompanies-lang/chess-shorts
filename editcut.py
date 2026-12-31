"""Cuts a creator's real commentary down to its best lines (owner 2026-12-30). gsrc/NAME.edit.json: src, tempo, cuts [[from,to,text]..] in source seconds.
Every cut is a whole phrase he said, in the order the game goes. It never builds a sentence out of separate words."""
import sys,json,numpy as np,subprocess
SR=48000
def load(v):
    p=subprocess.run(['ffmpeg','-v','error','-i',v,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout;return np.frombuffer(p,'f4').copy()
def cut(name):
    P=json.load(open(f'gsrc/{name}.edit.json'));x=load(f"gsrc/{P['src']}.mp4");W=json.load(open(f"gsrc/{P['words']}"));k=P.get('tempo',1.28)
    h=SR//100;e=np.sqrt(np.add.reduceat(x[:len(x)//h*h]**2,np.arange(0,len(x)//h*h,h))/h);e=np.convolve(e,np.ones(3)/3,'same');th=np.percentile(e,95)*.055
    out=[];o=[];pos=0.;CC=[]
    for c in P['cuts']:# less than .6 s apart in the original: keep them as one run, so he breathes where he breathed
        if CC and 0<=c[0]-CC[-1][1]<.6:CC[-1]=[CC[-1][0],c[1]]+(list(c[2:3]) or [])
        else:CC.append(list(c))
    P['cuts']=CC
    for c in CC:
        a,b=c[0],c[1];gap=c[2] if len(c)>2 else .05
        # start: walk back from the first word to the quiet before it; end: from the last word's start to the quiet after it
        i=int(a*100);lo=max(0,i-22);z=[j for j in range(lo,i+8) if e[j]<th];A=(max(z)+0)/100 if z else (lo+int(np.argmin(e[lo:i+6])))/100
        ws=[t for t,w in W if t<b-.02];lw=ws[-1];nx=next((t for t,w in W if t>=b-.02),b+1);j0=int((lw+.14)*100);j1=int(min(nx+.12,lw+1.3)*100);q=None
        for j in range(j0,j1):
            if e[j:j+5].max()<th:q=j;break
        if q is None:q=j0+int(np.argmin(e[j0:j1]))
        B=q/100+.02;s=x[int(A*SR):int(B*SR)].copy()
        # pauses inside a phrase are tightened to .12 s
        m=e[int(A*100):int(B*100)];keep=np.ones(len(m),bool);run=0
        for t in range(len(m)):
            run=run+1 if m[t]<th*.9 else 0
            if run>17:keep[t]=False
        mp=np.concatenate([[0],np.cumsum(keep)])/100
        seg=[];st=None
        for t in range(len(m)+1):
            on=t<len(m) and keep[t]
            if on and st is None:st=t
            if not on and st is not None:
                y=s[st*h:t*h].copy();f=min(480,len(y)//4);y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f);seg.append(y);st=None
        y=np.concatenate(seg);o.append(dict(A=A,B=B,at=pos,map=mp.tolist(),len=len(y)/SR));out.append(y);g=np.zeros(int(gap*SR));out.append(g);pos+=(len(y)+len(g))/SR
    y=np.concatenate(out)
    # his own room, taken from the quietest stretch of the recording, runs under every join so the background never blinks
    w=50;q=np.convolve(e,np.ones(w)/w,'valid');z=int(np.argmin(np.where(q>1e-5,q,9)))*h;r=x[z:z+w*h].copy();n=len(r)//2;r=r[:n]*np.linspace(1,0,n)**.5+r[n:2*n]*0+r[n:2*n]*np.linspace(0,1,n)**.5;r=np.tile(np.concatenate([r,r[::-1]]),len(y)//(2*n)+2)[:len(y)];y=y+r*.8
    open('/tmp/v.f32','wb').write(y.astype('f4').tobytes())
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','/tmp/v.f32','-af',f'rubberband=tempo={k}:formant=preserved:transients=crisp',f'voices/gotham_{name}.wav'],check=True)
    def m(t,near=None):
        for c in o:
            if c['A']-.12<=t<=c['B']+.02:
                i=min(len(c['map'])-1,max(0,int(round((t-c['A'])*100))));return round((c['at']+c['map'][i])/k,3)
    C=[(m(t),w) for t,w in W if m(t) is not None and any(c['A']-.1<=t<c['B']-.07 for c in o)]
    return P,o,k,m,C,pos/k
if __name__=='__main__':
    P,o,k,m,C,T=cut(sys.argv[1]);print('length',round(T,1),'cuts',len(o))
    for c in o:print(round(c['at']/k,1),round(c['A'],2),round(c['B'],2),' '.join(w for t,w in C if c['at']/k-.01<=t<(c['at']+c['len'])/k))
