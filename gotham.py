"""python3 gotham.py ID -> games/gotham_NAME.json and its sound, in the fixed Gotham format.
gsrc/ID.mp4 + ID.en-orig.json3 come from the fetcher; gsrc/ID.plan.json is the reading of the clip:
 name, fen, moves [[san, second it is played in HIS video]...], extra [[san, second]...] after his last word until the game is over,
 kicker/title, cover, caption, props, zooms, notes, bar, tail captions.
Rules: no @ on screen, his voice at its own speed, every move when he plays it, always play to the end of the game, no caption that puts words in his mouth."""
import os,sys,json,re,subprocess,wave,numpy as np
sys.path.insert(0,'/home/claude/refs/python-chess');import chess
def words(v,fix={}):
    d=json.load(open(f'gsrc/{v}.en-orig.json3'));return [(round((e['tStartMs']+s.get('tOffsetMs',0))/1000,2),fix.get(s['utf8'].strip(),s['utf8'].strip())) for e in d['events'] for s in e.get('segs',[]) if s['utf8'].strip() and s['utf8'].strip() not in('[music]',)]
def caps(W,end):
    """his own words, 1 to 4 at a time, never across a pause or a sentence end"""
    o=[];c=[]
    for i,(t,w) in enumerate(W):
        c.append((t,w));n=W[i+1][0] if i+1<len(W) else end
        if len(c)>=4 or len(' '.join(x[1] for x in c))>17 or n-t>.75 or re.search(r'[.?!,]$',w):o.append([c[0][0],re.sub(r'[.,]$','',' '.join(x[1] for x in c))]);c=[]
    return o+([[c[0][0],' '.join(x[1] for x in c)]] if c else [])
HD='/mnt/user-data/uploads/clipping/var/chess/src/'
def faces(n,src,t0,F,box=None):
    """his own camera at the very same moments, black and white, so his lips match his voice"""
    import shutil
    if not F:return
    o=f'out/face_{n}';shutil.rmtree(o,ignore_errors=True);os.makedirs(o);f=HD+src+'.mp4' if os.path.exists(HD+src+'.mp4') else f'gsrc/{src}.mp4'
    import cv2
    X,Y,CW,CH=box or (.6094,.1778,.3828,.4236) # his whole camera window; the shot follows his head inside it
    for i,(a,b) in enumerate(F):
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t0+a),'-t',str(b-a+.05),'-i',f,'-vf',f'fps=30,crop=iw*{CW}:ih*{CH}:iw*{X}:ih*{Y},format=gray','-q:v','2',f'{o}/w{i}_%04d.png'],check=True)
        L=sorted(q for q in os.listdir(o) if q.startswith(f'w{i}_'));I=[cv2.imread(f'{o}/{q}',0) for q in L];H,W=I[0].shape;px=[]
        for g in I:
            m=(cv2.GaussianBlur(g,(0,0),2)<52).astype(np.uint8);m[int(H*.44):]=0;m[:int(H*.03)]=0;m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((H//22,)*2,np.uint8)) # his hair: the big dark shape against the light wall
            n,l,st,ce=cv2.connectedComponentsWithStats(m);C=[q for q in range(1,n) if st[q,4]>H*W*.008 and st[q,1]<H*.36]
            px.append(None if not C else float(ce[max(C,key=lambda q:st[q,4]-(9*abs(ce[q][0]-px[-1]) if px and px[-1] else 0))][0]))
        k=[j for j,q in enumerate(px) if q is not None];assert k,'no face found in shot %d'%i
        cx=np.interp(range(len(I)),k,[px[j] for j in k]);n5=min(11,len(cx)//2*2-1);cx=np.convolve(np.pad(cx,n5//2,mode='edge'),np.ones(n5)/n5,'valid')
        y0,y1=int(H*.02),int(H*.85);h=y1-y0;w=int(h*.70);print('face',i,'seen in',len(k),'of',len(I),'frames, x',cx.min().round(),cx.max().round(),'of',W)
        for q,g,c in zip(L,I,cx):
            x=float(np.clip(c-w/2,0,W-w));M=np.float32([[1,0,-x],[0,1,0]]);z=cv2.resize(cv2.warpAffine(g,M,(w,H),flags=cv2.INTER_CUBIC)[y0:y1],(int(1560*w/h),1560),interpolation=cv2.INTER_LANCZOS4)
            z=cv2.addWeighted(z,1.9,cv2.GaussianBlur(z,(0,0),2.2),-.9,0);v=np.arange(256)/255;z=cv2.LUT(z,(np.clip((v**(1/1.55)-.5)*1.3+.53,0,1)*255).astype(np.uint8))
            cv2.imwrite(f'{o}/{q[1:-4]}.jpg',z,[1,92]);os.remove(f'{o}/{q}')
def build(v):
    p=json.load(open(f'gsrc/{v}.plan.json'));src=p.get('src',v);t0=p.get('t0',0);n='gotham_'+p['name'];b=chess.Board(p['fen']);S=[];M=[[a,round(t-t0,2)] for a,t in p['moves']]+p.get('extra',[]);sn=b.fullmove_number
    for s,t in M:m=b.parse_san(s);S.append((f'{b.fullmove_number}.' if b.turn else f'{b.fullmove_number}...' if not S else '')+b.san(m));b.push(m)
    T=[t for _,t in M];assert T==sorted(T) and all(y-x>.25 for x,y in zip(T,T[1:])),T
    assert b.is_game_over() or p.get('ends') in('resigns','agreed draw'),'the game must be played to its end'
    W=[(round(t-t0,2),w) for t,w in words(src,p.get('fix',{})) if w and t0-.02<=t<t0+p.get('voice_end',p['stop'])-.15];stop=p['stop'];C=[c for c in caps(W,stop) if c[0]<p.get('voice_end',99)]+p.get('tail',[])
    for a,t in p.get('say',{}).items():C=[c for c in C if c[0]!=float(a)]+([[float(a),t]] if t else [])
    e=p.get('voice_end',stop);subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t0),'-t',str(e),'-i',f'gsrc/{src}.mp4','-vn','-ac','1','-ar','48000','-af',f'afade=t=in:d=0.03,afade=t=out:st={e-.12}:d=0.12,apad=whole_dur={stop+.2}',f'voices/{n}.wav'],check=True)
    d=dict(name=n,side=p.get('side','w'),hud='',kicker=p['kicker'],title=p['title'],hero=p['hero'],hook=[],fen=p['fen'],moves=' '.join(S),T=T,stop=stop,caps=sorted(C),notes=p.get('notes',{}),flashes=[],bar=p['bar'],props=p.get('props',[]),zooms=p.get('zooms',[]),audio=f'voices/{n}.wav',credit='',cover=p['cover'],**{'from':sn-1})
    import beat;d.update({k:p[k] for k in('duo','face','world','fall') if k in p});faces(n,src,t0,p.get('face',[]),p.get('facecam'));d['env']=beat.envelope(d['audio']);json.dump(d,open(f'games/{n}.json','w'));open(f'gsrc/{n}.txt','w').write(p['caption']);print(n,len(T),'moves,',d['moves'],'| over:',b.result());print(d['caps'],'\n',T)
if __name__=='__main__':build(sys.argv[1])
