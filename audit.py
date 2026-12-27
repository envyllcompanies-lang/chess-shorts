import json,re,glob,sys,random,subprocess,numpy as np,pickle,os
sys.path.insert(0,'/home/claude/refs/python-chess');import chess,readboard as rb,evalbar
from rate import sac
G=sys.argv[1:];T,P=pickle.load(open('gsrc/pieces.pkl','rb'));random.seed(7)
for n in G:
    d=json.load(open(f'games/gotham_{n}.json'));p=json.load(open(f'gsrc/{n}.full.json'));mem=json.load(open(f'gsrc/bar_gotham_{n}.json'));out=[]
    # ratings
    bad=[];cnt={};caps=0;mv=0;shown=[]
    import chess.engine
    e=chess.engine.SimpleEngine.popen_uci(evalbar.SF)
    for s in d['segs']:
        b=chess.Board(s['fen']);v0=evalbar.val(e,b,mem)[0]
        for i,(w,t) in enumerate(zip(re.sub(r'\d+\.+','',s['moves']).split(),s['T'])):
            m=b.parse_san(w);who=b.turn;caps+=b.is_capture(m);mv+=1;b.push(m);v1=evalbar.val(e,b,mem)[0];loss=(v0-v1) if who else (v1-v0);r=(s['notes'].get(str(i+1)) or {}).get('rate');v0=v1
            if r:cnt[r]=cnt.get(r,0)+1
            if r in('best','great','excellent','brilliant') and loss>.06 or r in('mistake','blunder') and loss<.07 or r=='inaccuracy' and not .03<loss<.2 or loss>.22 and r not in('blunder','mistake'):bad.append((round(t,1),w,r,round(loss,2)))
    e.quit()
    # board against his picture at random seconds
    cuts=sorted(p.get('cuts',[]));keep=[];x=p['span'][0]
    for c,q in cuts:keep.append([x,c]);x=q
    keep.append([x,p['span'][1]]);inv=lambda u:next((c+u-o for (c,q),o in zip(keep,np.cumsum([0]+[q-c for c,q in keep])) if u<=o+q-c),None)
    Q=evalbar.positions(d);ok=no=0;miss=[]
    for u in sorted(random.uniform(1,Q[-1][0]+1) for _ in range(18)):
        t=inv(u)
        if t is None:continue
        near=min(abs(u-q[0]) for q in Q)
        if near<.35:continue
        raw=subprocess.run(['ffmpeg','-v','error','-threads','1','-ss',f'{t:.3f}','-i',f"gsrc/{p['src']}.mp4",'-frames:v','1','-vf','crop=720:720:46:0','-pix_fmt','bgr24','-f','rawvideo','-'],capture_output=True).stdout;f=np.frombuffer(raw,np.uint8).reshape(720,720,3);r=rb.fen(rb.read(f,P,T),p.get('flip_from') is not None and t>=p['flip_from'])
        me=[q for q in Q if q[0]<=u][-1][1].board_fen()
        if r==me:ok+=1
        else:no+=1;miss.append((round(u,1),r[:40],me[:40]))
    print(n,'| moves',mv,'captures',caps,'| board matches',ok,'of',ok+no,miss[:3],'| ratings',cnt,'| doubtful',bad,flush=True)
