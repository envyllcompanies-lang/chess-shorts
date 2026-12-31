"""python3 make.py games/NAME.json            -> out/NAME.mp4
   python3 make.py games/NAME.json 3.2 10     -> test stills at those seconds"""
import time,sys,json,base64,subprocess,os,multiprocessing as mp
from playwright.sync_api import sync_playwright
import beat,pace
FPS=int(os.environ.get('CHESS_FPS',30))
D=os.path.dirname(os.path.abspath(__file__));ARGS=['--allow-file-access-from-files','--ignore-gpu-blocklist']+(['--use-angle=metal','--enable-gpu'] if sys.platform=='darwin' else ['--use-angle=swiftshader','--enable-unsafe-swiftshader'])
CH=dict(channel='chrome') if sys.platform=='darwin' else {}
def note(*a):
    with open(f'{D}/stage.log','a') as o:print(time.strftime('%T'),os.getpid(),*a,file=o)
def page(p,spec):
    b=p.chromium.launch(args=ARGS,**CH);g=b.new_page();err=[];g.on('pageerror',lambda e:err.append(str(e)));g.goto(f'file://{D}/engine.html')
    try:g.evaluate('ready')
    except Exception as e:raise SystemExit(f'{err}\n{e}'[:3000])
    U=lambda f:'data:image/'+('png' if f.endswith('png') else 'jpeg')+';base64,'+base64.b64encode(open(f,'rb').read()).decode()
    if spec.get('duo') or spec.get('face'):
        import glob
        r=spec.get('_r',(0,1e9))
        g.evaluate('x=>loadExtra(x)',dict(duo={k:U(f'{D}/art/players/{k}.png' if os.path.exists(f'{D}/art/players/{k}.png') else f'{D}/art/duo_{k}.png') for k in spec.get('duo',[])},face=[dict(a=a,b=b,im=[U(f) for f in sorted(glob.glob(f'{D}/out/face_{spec["name"]}/{i}_*.jpg'))] if r[0]<b and r[1]>a else []) for i,(a,b) in enumerate(spec.get('face',[]))]))
    info=g.evaluate('s=>setup(s)',spec);assert not err,err;return b,g,info
def part(a):
    spec,i,j,k=a
    spec=dict(spec,_r=(i/FPS-.1,j/FPS+.1))
    with sync_playwright() as p:
        b,g,_=page(p,spec);f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','18','-preset','veryfast',f'{D}/out/_{spec["name"]}{k}.mp4'],stdin=subprocess.PIPE)
        n=i;again=0
        while n<j:
            if FPS==60 and n%2 and n>i and not g.evaluate(f'window.BUSY?BUSY({n/FPS}):true'):f.stdin.write(last);n+=1;continue
            d,lost=g.evaluate(f'[frame({n/FPS}),gl.isContextLost()]')
            if lost: # the graphics chip let go of the page: open it again and redo this frame, never write black
                again+=1;note('GRAPHICS LOST at',round(n/FPS,2),again);assert again<9,'graphics lost too often';b.close();time.sleep(3);b,g,_=page(p,spec);continue
            last=base64.b64decode(d);f.stdin.write(last);n+=1
        f.stdin.close();assert f.wait()==0;b.close()
if __name__=='__main__':
    spec=json.load(open(sys.argv[1]));nm=spec['name'];spec=pace.game(spec) if 'script' in spec else spec;AU=spec.get('audio')
    SIL='env' in spec and not (AU and os.path.exists(AU));SO=os.environ.get('SOUND_ONLY') # GitHub draws the picture of a Gotham video, his voice never leaves home
    if AU and not SIL:spec['env']=beat.envelope(AU);spec.get('lines') and spec.__setitem__('mth',beat.mouth(AU))
    os.makedirs(f'{D}/out',exist_ok=True)
    with sync_playwright() as p:
        b,g,info=page(p,spec if len(sys.argv)>2 else dict(spec,_r=(-1,-1)))
        for t in sys.argv[2:]:
            s=time.time();d=base64.b64decode(g.evaluate(f'frame({t})'));print(t,round(time.time()-s,2),'s');open(f'{D}/out/still_{float(t):06.2f}.jpg','wb').write(d)
        b.close()
    if len(sys.argv)>2:sys.exit()
    n=int(info['END']*FPS);fx=info.get('fx') or {};fx.setdefault('mate',[h[0] for h in info['hits'][-1:]] if '#' in spec.get('moves','') else []);fx.update(blips=[]) if AU else None;fx['rates']=info.get('rates') or [];fx['bolts']=spec.get('flashes',[]);fx['music']=spec.get('music') or dict(track=spec['world'] if spec.get('world') in ('pawn','knight','bishop','rook','queen','king') else 'creator');fx['memes']=spec.get('memes',[]);None if SIL else beat.make(info['END'],info['hits'],f'{D}/out/_b.wav',fx,voice=AU)
    if SO:subprocess.run(['ffmpeg','-y','-loglevel','error','-i',SO,'-i',f'{D}/out/_b.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',f'{D}/out/{nm}.mp4'],check=True);sys.exit()
    W=min(3,int(os.environ['CHESS_W'])) if os.environ.get('CHESS_W') else int( max(2,os.cpu_count() or 2));Z=W if n<60*FPS else max(W,round(n/(8*FPS)));c=[n*i//Z for i in range(Z+1)] # long games go in 8 second pieces, so no page has to hold every face shot
    with mp.Pool(W) as q:q.map(part,[(spec,c[i],c[i+1],i) for i in range(Z)],chunksize=1)
    open(f'{D}/out/_l.txt','w').write(''.join(f'file _{nm}{i}.mp4\n' for i in range(Z)))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i',f'{D}/out/_l.txt',*([] if SIL else ['-i',f'{D}/out/_b.wav','-map','1:a','-c:a','aac','-b:a','192k']),'-map','0:v','-c:v','copy','-movflags','+faststart',f'{D}/out/{nm}.mp4'],check=True)
