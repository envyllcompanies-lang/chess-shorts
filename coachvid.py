"""python3 coachvid.py NAME -> games/gotham_NAME.json: a creator LESSON. His real voice, whole and at its own speed, spoken by the teacher rook.
gsrc/NAME.lesson.py holds: SRC, TEXT (his words with punctuation, sentence by sentence), and the usual lesson plan (segs, props, bar, mus, ...) in seconds of his video."""
import sys,json,re,subprocess,numpy as np,runpy,sf,evalbar
def build(n):
    c=runpy.run_path(f'gsrc/{n}.lesson.py');v=c['SRC'];d=json.load(open(f'gsrc/{v}.en.json3'))
    W=[];[W.append([(e['tStartMs']+s.get('tOffsetMs',0))/1000+c.get('LAG',0),x]) for e in d['events'] for s in e.get('segs',[]) for x in s['utf8'].split()]
    S=c['TEXT'];Q=[(i,w) for i,s in enumerate(S) for w in s.split()];nz=lambda w:re.sub(r'\W','',w.lower());import difflib
    m=difflib.SequenceMatcher(None,[nz(w) for _,w in Q],[nz(w) for _,w in W],autojunk=False);T=[None]*len(Q)
    for a,b,k in m.get_matching_blocks():
        for j in range(k):T[a+j]=W[b+j][0]
    ix=[i for i,t in enumerate(T) if t is not None];T=np.interp(range(len(T)),ix,[T[i] for i in ix]);T[0]=c.get('START',T[0])
    for i,t in c.get('PIN',{}).items():T[i]=t
    stop=c['STOP'];L=[];k=0
    for i,s in enumerate(S):
        ws=s.split();t=[float(x) for x in T[k:k+len(ws)]];nx=float(T[k+len(ws)]) if k+len(ws)<len(T) else stop;k+=len(ws);e=t[1:]+[min(nx,t[-1]+.55)]
        L.append([round(t[0],3),s,c.get('mood',{}).get(i,0),'rage' if i in c.get('rage',[]) else 'calm',c.get('tag',{}).get(i),[[round(a,3),round(min(.7,max(.08,b-a)),3)] for a,b in zip(t,e)]])
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'gsrc/{v}.mp4','-t',str(stop),'-vn','-ac','1','-ar','48000','-af',f'afade=t=in:d=0.02,afade=t=out:st={stop-.1}:d=0.1,apad=whole_dur={stop+.2}',f'voices/gotham_{n}.wav'],check=True)
    segs=[]
    for q in c['segs']:
        if q['moves']:sf.play(re.sub(r'\d+\.+','',q['moves']),q['fen'])
        segs.append(dict(t0=q['at'],fen=q['fen'],moves=q['moves'],T=q['pin'] or [stop+5],key=q.get('key',[]),notes=q.get('notes',{}),lose=False))
    P=[]
    for q in c['props']:
        p=q[0].rstrip('!');r=dict(p=p,red=q[0][-1]=='!')
        if p=='tag':r.update(on=q[1],text=q[2],a=q[3],b=q[4],**{'s':.74,'z':1.38 if q[1][1]=='8' else 1.05,**(q[5] if len(q)>5 else {})})
        elif p in('x','spot'):r.update(on=q[1].split(),a=q[2],b=q[3])
        elif p=='fork':r.update(a=q[1],b=q[2])
        else:r.update({'from':q[1],'to':q[2]},a=q[3],b=q[4])
        P.append(r)
    N='gotham_'+n;o=dict(name=N,type='scene',char='coach',world='creator',side='w',segs=segs,lines=L,props=P,t=dict(stop=stop,end=1e6,rewind=1,right=0,wrong=[0,0]),eval=[list(x) for x in c['bar']],flashes=[],audio=f'voices/{N}.wav',music=dict(track='creator',sections=[[a,min(b,stop),k] for a,b,k in c['mus']]),cov=c['COV'],memes=c.get('memes',[]),sig=c.get('sig',[]),mute=[],T=[],fen=segs[0]['fen'],moves=segs[0]['moves'])
    evalbar.put(o,N);json.dump(o,open(f'games/{N}.json','w'),indent=1);open(f'gsrc/{N}.txt','w').write(c['CAPTION']);print(N,stop,[(l[0],l[1][:30]) for l in L],o['eval'])
if __name__=='__main__':build(sys.argv[1])
