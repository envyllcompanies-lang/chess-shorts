"""python3 teach.py [names] -> games/teach_NAME.json. One usable lesson per character, made from the script in takes.py and its recording.
Every sentence is one line. Moves, labels and cuts are pinned to (sentence, word[, offset])."""
import json,sys,re,subprocess,wave,numpy as np,align,takes,sf
SR=48000;FX='highpass=f=70,equalizer=f=330:t=q:w=1:g=-1.5,equalizer=f=3400:t=q:w=1:g=1.5,acompressor=threshold=-22dB:ratio=2.2:attack=8:release=140'
# where the matcher is fooled by a breath: sentence number -> (start, end) in the raw take
FIX=dict(knight={23:(26.36,26.93),24:(27.68,28.62)},king={0:(0,1.28),1:(1.62,3.42),2:(4.31,5.33),3:(5.81,6.45)},bishop={1:(2.97,4.08),2:(5.77,8.14)},rook={19:(32.47,34.75)},queen={},london={11:(20.18,20.72),12:(20.72,21.49),16:[(8,26.89,28.53),(1,28.69,29.04)],17:(29.78,30.36),18:(30.84,31.76)},
 opera={0:(0.04,1.95),1:(2.76,3.75),2:[(1,4.77,5.37),(1,6.07,7.34)],3:[(2,8.22,9.22),(4,9.71,10.75)],4:(11.7,12.42),5:(13.06,14.45),6:(15.34,16.2),7:(16.69,17.54),8:(18.82,19.81),9:(20.67,21.43),10:(21.97,22.32),11:(23.39,24.06),12:(24.68,25.85),13:(27.07,28.55),14:(29.25,30.07),15:(31.16,31.87),16:(32.38,32.69),17:(33.45,34.08),18:[(2,34.98,35.44),(2,36.01,36.81)],19:(37.45,37.85),20:(38.52,39.38),21:(40.45,40.82),22:(41.4,42.15),23:(43.08,44.13),24:[(5,45.44,47.2),(3,47.42,49.16)],25:(51.06,51.7),26:(52.64,53.33)},pawn={4:(6.44,7.02),6:(9.69,10.43),7:(10.64,11.85)})
FIX.update(knight2={26:(38.68,40.87),27:(41.27,42.45)},rook2={0:(.05,2.01),1:(2.53,4.64),31:(54.41,58.08),32:(58.88,59.38),33:(59.94,60.32),34:(60.85,61.22),35:(61.72,62.1)},
 bishop2={1:(5.79,6.35),2:(7.28,7.89),3:(8.31,9.01)},queen2={1:(3.81,6.08),2:(6.36,7.39),7:(16.23,16.93),8:(17.19,17.98),31:[(7,56.92,58.24),(5,58.6,59.83)],32:(60.49,61.06)},king2={0:(.01,2.25),1:(2.66,5.0)})
FIX.update(king3={0:(.01,.41),1:(1.02,2.5),24:(34.97,37.01),25:(37.52,37.74),26:(38.34,39.48)},pawn3={11:(14.89,16.4),12:(16.78,17.47)},queen3={28:(58.79,61.76),29:[(4,62.8,63.62),(3,64.24,65.02)]})
FIX.update(queen4={12:(26.06,26.65),13:(27.36,28.77)},king4={0:(.05,2.36),3:(5.81,7.35),5:(11.61,13.93),6:(14.21,14.84),10:(20.01,21.26),16:(28.68,30.55),18:(32.27,33.73),26:(45.35,46.95),29:(49.98,51.14),36:(61.08,62.24)},knight4={29:(38.4,38.96),30:(39.36,41.33)},rook4={20:(40.24,42.63),21:(43.5,44.15),22:(44.55,45.13)})
def sents(t):return re.findall(r'[^.?!]+[.?!]+',t.replace(' ... ',' '))
def take(n):
    x,sr=align.load(f'voices/raw/teach_{n}.wav');W,_=align.align(x,sr,takes.T[n]);S=[s.strip() for s in sents(takes.T[n])];o=[];k=0
    for i,s in enumerate(S):
        c=len(s.split());w=W[k:k+c];k+=c;a,b=w[0][0],w[-1][1]
        if i in FIX.get(n,{}):
            F=FIX[n][i];F=F if isinstance(F,list) else [(c,*F)];w=[];Q=s.split();assert sum(f[0] for f in F)==c,(n,i,s)
            for m,A,B in F:
                q0=Q[len(w):len(w)+m];g=np.cumsum([0]+[align.need(q) for q in q0]);g=A+(B-A)*g/g[-1];w+=[[g[j],g[j+1],q] for j,q in enumerate(q0)]
            a,b=w[0][0],w[-1][1]
        o.append((s,a,b,w))
    p=1.07 if n=='pawn' or L.get(n,{}).get('char')=='pawn' else 1;pp=f'aresample={SR},asetrate={int(SR*p)},aresample={SR},atempo={1/p},' if p!=1 else ''
    subprocess.run(['ffmpeg','-y','-v','error','-i',f'voices/raw/teach_{n}.wav','-af',pp+FX,'-ar',str(SR),'-ac','1',f'/tmp/t_{n}.wav'],check=True);w=wave.open(f'/tmp/t_{n}.wav');return o,np.frombuffer(w.readframes(-1),'<i2')/32768
G,C,R='gold','calm','rage'
L={}
def lines(n,cfg):
    S,x=take(n);V=np.zeros(SR*120);t=.05;o=[];say=0
    for i,(s,a,b,w) in enumerate(S):
        for c in cfg.get('chat',{}).get(i,[]):o.append([round(t,3),c[0],.4,C,'you',[[t,c[1]]]]);t+=c[1]+.12
        a0,b0=max(0,a-.02),b+.07;y=x[int(a0*SR):int(b0*SR)].copy();f=int(.012*SR);y[:f]*=np.linspace(0,1,f);y[-3*f:]*=np.linspace(1,0,3*f);k=int(t*SR);V[k:k+len(y)]+=y
        an=cfg.get('mood',{}).get(i,0);o.append([round(t,3),s,an,R if i in cfg.get('rage',[]) else cfg.get('pose',{}).get(i,C),cfg.get('tag',{}).get(i),[[round(t+max(0,q[0]-a0)*(j>0),3),round(q[1]-q[0]+(0 if j else q[0]-a0),3)] for j,q in enumerate(w)],i])
        t+=len(y)/SR+cfg.get('gap',{}).get(i,.22)
    stop=round(t+cfg.get('tail',.15),2);v=V[:int(stop*SR)]
    # even out sentence loudness a little, keep the acting
    v=v/np.abs(v).max()*.9;w=wave.open(f'voices/teach_{n}.wav','wb');w.setparams((1,2,SR,len(v),'NONE',''));w.writeframes((v*32000).astype('<i2').tobytes());w.close();return o,stop
def build(n):
    c=L[n];o,stop=lines(n,c);by={l[6]:l for l in o if len(l)>6}
    def at(p):
        if isinstance(p,(int,float)):return round(min(p,stop),2)
        l=by[p[0]];w=l[5];j=p[1];v=w[-1][0]+w[-1][1] if j=='end' else w[j][0];return round(float(v+(p[2] if len(p)>2 else 0)),2)
    segs=[]
    for s in c['segs']:
        T=[at(p) for p in s['pin']] if s['pin'] else [stop+5];assert T==sorted(T) and all(b-a>.28 for a,b in zip(T,T[1:])),(n,T)
        sf.play(re.sub(r'\d+\.+','',s['moves']),s['fen'])  # raises on an illegal move
        segs.append(dict(t0=at(s['at']),fen=s['fen'],moves=s['moves'],T=T,key=s.get('key',[]),notes=s.get('notes',{}),lose=s.get('lose',False)))
    P=[]
    for q in c['props']:
        k=q[0].rstrip('!');r=dict(p=k,red=q[0][-1]=='!')
        if k in('tag',):r.update(on=q[1],text=q[2],a=at(q[3]),b=at(q[4]),s=.74,z=1.38 if q[1][1]==('8' if c['side']=='w' else '1') else 1.05,**(q[5] if len(q)>5 else {}))
        elif k in('x','spot'):r.update(on=q[1].split(),a=at(q[2]),b=at(q[3]))
        else:r.update({'from':q[1],'to':q[2]},a=at(q[3]),b=at(q[4]))
        P.append(r)
    d=dict(name='teach_'+n,type='scene',char=c.get('char',n),world=c.get('char',n),side=c['side'],segs=segs,lines=[l[:6] for l in o],props=P,t=dict(stop=stop,end=1e6,rewind=1,right=0,wrong=[0,0]),eval=[[at(a),b,k] for a,b,k in c['bar']],flashes=[],audio=f'voices/teach_{n}.wav',music=dict(track=c.get('char',n),sections=[[at(a),at(b),k] for a,b,k in c['mus']]),memes=[[at(a),k] for a,k in c.get('memes',[])],sig=[at(a) for a in c.get('sig',[])],mute=[],T=[],fen=segs[0]['fen'],moves=segs[0]['moves'])
    import evalbar;evalbar.put(d,'teach_'+n);json.dump(d,open(f'games/teach_{n}.json','w'),indent=1);print(n,stop,'s,',len(o),'lines, moves at',[s['T'] for s in segs]);return d
ST='rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1'
fen=lambda s,f=ST:sf.play(s,f).fen()
if sys.argv[1:]!=["list"]:from lessons import LS;L=dict(LS);import new_lessons;L.update(new_lessons.LS);import new_lessons3;L.update(new_lessons3.LS);import new_lessons4;L.update(new_lessons4.LS)
def pawn():
    """The blunder episode keeps its own shape: trust, blunder, rage, loss, rewind, right move."""
    S,x=take('pawn');V=np.zeros(SR*120);o=[];st={'t':.05};r=lambda v:round(float(v),2)
    def say(i,ang,pose,gap,tag=None):
        s,a,b,w=S[i];a0=max(0,a-.02);y=x[int(a0*SR):int((b+.07)*SR)].copy();f=int(.012*SR);y[:f]*=np.linspace(0,1,f);y[-3*f:]*=np.linspace(1,0,3*f);t=st['t'];k=int(t*SR);V[k:k+len(y)]+=y
        o.append([round(t,3),s,ang,pose,tag,[[round(t+max(0,q[0]-a0)*(j>0),3),round(q[1]-q[0]+(0 if j else q[0]-a0),3)] for j,q in enumerate(w)]]);st['t']=t+len(y)/SR+gap;return o[-1]
    def chat(s,d,gap=.12):o.append([round(st['t'],3),s,.55,'shock','you',[[st['t'],d]]]);st['t']+=d+gap;return o[-1]
    C,R='calm','rage'
    a0=say(0,0,C,.2);a1=say(1,0,C,.15);a2=say(2,0,C,.35);a3=say(3,0,C,.12);a4=say(4,0,C,.4);w0=r(st['t']);st['t']=w0+.25
    r5=say(5,1,R,.25);f=chat('it was free',1.0);r6=say(6,1,R,.1);r7=say(7,1,R,.25);c8=say(8,1,R,.12,'close');c9=say(9,1,R,.4,'close')
    n10=say(10,.6,'shock',.15);n11=say(11,.6,'shock',.1);w1=r(st['t']);st['t']=w1+.55;wt=chat('wait',.95,0);boom=w1+1.4;st['t']=boom+.6
    say(12,.2,C,.4);end=r(st['t']);b1=say(13,.9,R,.08);b2=say(14,.9,R,.1);rw=r(max(1.25,st['t']-end));b0=end+rw;st['t']=b0+.2
    k15=say(15,.1,C,.3);k16=say(16,.1,C,.9);right=r(k16[5][3][0]-b0+.05);e17=say(17,0,C,.25);e18=say(18,0,C,.4);e19=say(19,0,C,.15);stop=r(st['t'])
    v=V[:int(stop*SR)];v=v/np.abs(v).max()*.9;w=wave.open('voices/teach_pawn.wav','wb');w.setparams((1,2,SR,len(v),'NONE',''));w.writeframes((v*32000).astype('<i2').tobytes());w.close()
    d=json.load(open('games/pawn_backrank.json'));q=lambda l,j:l[5][j][0];E=lambda l:l[5][-1][0]+l[5][-1][1];T=lambda on,tx,a,b,**k:dict(p='tag',on=on,text=tx,s=.74,a=r(a),b=r(b),**k);Y=lambda f_,t_,a,b,red=False:{'p':'path','from':f_,'to':t_,'a':r(a),'b':r(b),'red':red}
    d.update(name='teach_pawn',audio='voices/teach_pawn.wav',t=dict(wrong=[w0,w1],end=end,rewind=rw,right=right,stop=stop),lines=o,mute=[[w0+.02,r(r5[0]+.45)],[r(f[0]-.05),r(r6[0])],[r(n10[0]),r(end-.05)]],
     props=[T('e5','YOUR ROOK',.05,E(a0),red=False,z=1.05,dx=-150),{'p':'arrow','from':'e5','to':'e8','a':r(a1[0]+.1),'b':r(E(a2))},T('g8','HIS KING',a1[0],a2[0]-.05,red=False,z=1.38),Y('e8','g8',a2[0]-.1,E(a2)+.25),T('g8','TRAPPED',a2[0],E(a2)+.25,red=False,z=1.38),T('a5','COUSIN',a4[0],w0-.05,z=.98),Y('e5','a5',a3[0]+.4,f[0],True),
      T('b2','HIS ROOK',n11[0]-.1,w1-.03,z=1.02),Y('b2','b1',n11[0],w1+.05,True),Y('b1','g1',w1+.05,boom,True),{'p':'x','on':['f1','h1'],'red':True,'a':r(w1+.3),'b':r(boom)},dict(p='tag',on='g1',text='YOUR KING IS TRAPPED',s=.8,z=2.0,a=r(w1+.2),b=r(boom))],
     props2=[{'p':'arrow','from':'e5','to':'e8','a':.05,'b':r(right-.45)},Y('e8','g8',right+.4,E(e17)-b0,True),{'p':'x','on':['f8','h8'],'red':True,'a':r(e17[0]-b0),'b':r(E(e18)-b0+.1),'up':.8},{'p':'spot','on':['f7','g7','h7'],'a':r(e18[0]-b0),'b':r(E(e18)-b0+.2)},T('g8','NO WAY OUT',e18[0]-b0,E(e18)-b0+.2,z=1.38),{'p':'path','from':'e5','to':'e8','a':r(q(e19,3)-b0),'b':r(stop-b0)}],
     eval=[[.2,.98,'WINNING'],[r(w0+.15),.02,'LOSING'],[r(w1+.05),0,'YOU LOST'],[r(b0),.98,'WINNING'],[r(b0+right+.05),1,'YOU WIN']],flashes=[.1,r(r6[0]+.03),r(c8[0]+.03),r(boom),r(b2[0])],
     music=dict(track='pawn',sections=[[0,r(w0-.02),'calm'],[r(r5[0]+.45),r(f[0]-.04),'drop'],[r(r6[0]),r(n10[0]-.02),'drop'],[r(end+.04),r(b0+right-.1),'build'],[r(b0+right),r(e19[0]-.05),'bright'],[r(e19[0]),stop,'drop']]),memes=[[r(f[0]+.4),'boom'],[r(n10[0]-.02),'scratch']])
    json.dump(d,open('games/teach_pawn.json','w'),indent=1);print('pawn',stop,'s',d['t']);return d
if __name__=='__main__':
    if sys.argv[1:]==['list']:
        for n in takes.T:print(n,*[f'\n  {i} {s} {a:.2f}-{b:.2f}' for i,(s,a,b,w) in enumerate(take(n)[0])])
    else:[pawn() if n=='pawn' else build(n) for n in (sys.argv[1:] or [*L,'pawn'])]
