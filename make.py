"""python3 make.py games/NAME.json            -> out/NAME.mp4
   python3 make.py games/NAME.json 3.2 10     -> test stills at those seconds"""
import time,sys,json,base64,subprocess,os,multiprocessing as mp
from playwright.sync_api import sync_playwright
import beat,pace
D=os.path.dirname(os.path.abspath(__file__));ARGS=['--allow-file-access-from-files','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
def page(p,spec):
    b=p.chromium.launch(args=ARGS);g=b.new_page();err=[];g.on('pageerror',lambda e:err.append(str(e)));g.goto(f'file://{D}/engine.html')
    try:g.evaluate('ready')
    except Exception as e:raise SystemExit(f'{err}\n{e}'[:3000])
    U=lambda f:'data:image/'+('png' if f.endswith('png') else 'jpeg')+';base64,'+base64.b64encode(open(f,'rb').read()).decode()
    if spec.get('duo') or spec.get('face'):
        import glob
        g.evaluate('x=>loadExtra(x)',dict(duo={k:U(f'{D}/art/duo_{k}.png') for k in spec.get('duo',[])},face=[dict(a=a,b=b,im=[U(f) for f in sorted(glob.glob(f'{D}/out/face_{spec["name"]}/{i}_*.jpg'))]) for i,(a,b) in enumerate(spec.get('face',[]))]))
    info=g.evaluate('s=>setup(s)',spec);assert not err,err;return b,g,info
def part(a):
    spec,i,j,k=a
    with sync_playwright() as p:
        b,g,_=page(p,spec);f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','18','-preset','veryfast',f'{D}/out/_{spec["name"]}{k}.mp4'],stdin=subprocess.PIPE)
        for n in range(i,j):f.stdin.write(base64.b64decode(g.evaluate(f'frame({n/30})')))
        f.stdin.close();assert f.wait()==0;b.close()
if __name__=='__main__':
    spec=json.load(open(sys.argv[1]));nm=spec['name'];spec=pace.game(spec) if 'script' in spec else spec;AU=spec.get('audio')
    SIL='env' in spec and not (AU and os.path.exists(AU));SO=os.environ.get('SOUND_ONLY') # GitHub draws the picture of a Gotham video, his voice never leaves home
    if AU and not SIL:spec['env']=beat.envelope(AU)
    os.makedirs(f'{D}/out',exist_ok=True)
    with sync_playwright() as p:
        b,g,info=page(p,spec)
        for t in sys.argv[2:]:
            s=time.time();d=base64.b64decode(g.evaluate(f'frame({t})'));print(t,round(time.time()-s,2),'s');open(f'{D}/out/still_{float(t):06.2f}.jpg','wb').write(d)
        b.close()
    if len(sys.argv)>2:sys.exit()
    n=int(info['END']*30);fx=info.get('fx') or {};fx.setdefault('mate',[h[0] for h in info['hits'][-1:]] if '#' in spec.get('moves','') else []);fx.update(blips=[]) if AU else None;fx['rates']=info.get('rates') or [];fx['bolts']=spec.get('flashes',[]);fx['music']=spec.get('music') or dict(track=spec['world'] if spec.get('world') in ('pawn','knight','bishop','rook','queen','king') else 'creator');fx['memes']=spec.get('memes',[]);None if SIL else beat.make(info['END'],info['hits'],f'{D}/out/_b.wav',fx,voice=AU)
    if SO:subprocess.run(['ffmpeg','-y','-loglevel','error','-i',SO,'-i',f'{D}/out/_b.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',f'{D}/out/{nm}.mp4'],check=True);sys.exit()
    W=max(2,os.cpu_count() or 2);c=[n*i//W for i in range(W+1)]
    with mp.Pool(W) as q:q.map(part,[(spec,c[i],c[i+1],i) for i in range(W)])
    open(f'{D}/out/_l.txt','w').write(''.join(f'file _{nm}{i}.mp4\n' for i in range(W)))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i',f'{D}/out/_l.txt',*([] if SIL else ['-i',f'{D}/out/_b.wav','-map','1:a','-c:a','aac','-b:a','192k']),'-map','0:v','-c:v','copy','-movflags','+faststart',f'{D}/out/{nm}.mp4'],check=True)
