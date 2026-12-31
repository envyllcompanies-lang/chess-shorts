"""python3 redo.py NAME 0 1 3 : render only those 8 second pieces again and join everything with a fresh soundtrack"""
import sys,json,multiprocessing as mp,subprocess,os,make,beat
from playwright.sync_api import sync_playwright
nm=sys.argv[1];K=[int(k) for k in sys.argv[2:]];spec=json.load(open(f'games/{nm}.json'))
if __name__=='__main__':
    with sync_playwright() as p:b,g,info=make.page(p,dict(spec,_r=(-1,-1)));b.close()
    n=int(info['END']*make.FPS);W=max(2,os.cpu_count() or 2);Z=max(W,round(n/(8*make.FPS)));c=[n*i//Z for i in range(Z+1)]
    if K:
     with mp.Pool(W) as q:q.map(make.part,[(spec,c[i],c[i+1],i) for i in K],chunksize=1)
    fx=info.get('fx') or {};fx.setdefault('mate',[]);fx.update(blips=[]);fx['rates']=info.get('rates') or [];fx['bolts']=spec.get('flashes',[]);fx['music']=spec['music'];fx['memes']=[];beat.make(info['END'],info['hits'],'out/_b.wav',fx,voice=spec['audio'])
    open('out/_l.txt','w').write(''.join(f'file _{nm}{i}.mp4\n' for i in range(Z)))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i','out/_l.txt','-i','out/_b.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',f'out/{nm}.mp4'],check=True);print('done',n/make.FPS)
