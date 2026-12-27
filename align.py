"""Match a known script to its recording. python3 align.py raw.wav "text ..."  -> [[start,end,word]]
Finds the spoken stretches, then picks the split of words over them that best fits how long each word takes to say."""
import sys,re,wave,numpy as np,pace
def speech(x,sr):
    e=np.sqrt(np.convolve(x**2,np.ones(int(.02*sr))/int(.02*sr),'same'))[::sr//100];th=max(.006,np.percentile(e,95)*.05);v=e>th;s=[];st=None
    for i,b in enumerate(list(v)+[False]):
        if b and st is None:st=i
        if not b and st is not None:s.append([st/100,i/100]);st=None
    m=[]
    for a,b in s:
        if m and a-m[-1][1]<.09:m[-1][1]=b
        elif b-a>.04:m.append([a,b])
    db=lambda a,b:20*np.log10(np.sqrt((x[int(a*sr):int(b*sr)]**2).mean())+1e-6)
    top=max(db(a,b) for a,b in m);return [q for q in m if not(q[1]-q[0]<.3 and db(*q)<top-19)],e
def need(w):
    n=max(1,pace.syl(w));return .06+n*.155*(1.18 if re.search('[A-Z]{3}',w) else 1)+(.07 if re.search(r'[.?!,]$',w) else 0)
def align(x,sr,text):
    W=[];cut=[]
    for t in text.split():
        if t=='...':cut[-1]=2;continue
        W.append(t);cut.append(1 if re.search(r'[.?!]$',t) else .5 if t.endswith(',') else 0)
    S,e=speech(x,sr);D=np.array([need(w) for w in W]);C=np.concatenate([[0],np.cumsum(D)]);tot=sum(b-a for a,b in S);k=tot/C[-1];n,m=len(W),len(S)
    INF=1e9;F=np.full((m+1,n+1),INF);P=np.zeros((m+1,n+1),int);F[0,0]=0
    for j in range(1,m+1):
        d=S[j-1][1]-S[j-1][0];gap=S[j][0]-S[j-1][1] if j<m else 9
        for i in range(j,n+1):
            c=cut[i-1] if i<n else 2;pen={0:1.6,.5:.35,1:.05,2:0}[c]+(1.2 if gap>.45 and c<1 else 0)+(.5 if gap>.8 and c<2 else 0)
            lo=max(j-1,i-22)
            for h in range(lo,i):
                if F[j-1,h]>=INF:continue
                w=(C[i]-C[h])*k;inner=sum(1.5 for q in range(h,i-1) if cut[q]==2)+sum(.12 for q in range(h,i-1) if cut[q]==1);v=F[j-1,h]+(d-w)**2/(w*.12+.03)+pen+inner
                if v<F[j,i]:F[j,i]=v;P[j,i]=h
    i=n;R=[]
    for j in range(m,0,-1):R.append((P[j,i],i));i=P[j,i]
    out=[]
    for (h,i),(a,b) in zip(R[::-1],S):
        seg=e[int(a*100):int(b*100)+1];v=(seg>max(.004,np.percentile(seg,95)*.1)).astype(float)+.02;c=np.cumsum(v);c/=c[-1];g=np.concatenate([[0],np.cumsum(D[h:i])/D[h:i].sum()]);T=np.interp(g,c,a+np.arange(len(c))/100);T[0]=a;T[-1]=b
        out+=[[round(T[q],3),round(T[q+1],3),W[h+q]] for q in range(i-h)]
    return out,F[m,n]/m
def show(o):
    r='';last=None
    for a,b,w in o:
        if last is None or a-last>.09:r+=f'\n {a:5.2f} '
        r+=w+' ';last=b
    return r
def load(f):
    w=wave.open(f);x=np.frombuffer(w.readframes(-1),'<i2')/32768;return x,w.getframerate()
