"""Renders every game in queue/ on this Mac, one after another, then hands the finished video to the poster (var/chess/gotham).
queue/NAME.json is the game, voices/NAME.wav his sound, queue/NAME.txt the caption. Log: night.log"""
import os,sys,json,time,subprocess,shutil,fcntl,glob
D=os.path.dirname(os.path.abspath(__file__));os.chdir(D);sys.path.insert(0,D);CH=os.path.dirname(D)
L=open('night.lock','w')
try:fcntl.flock(L,fcntl.LOCK_EX|fcntl.LOCK_NB)
except OSError:sys.exit()
def log(*a):
    with open('night.log','a') as o:print(time.strftime('%F %T'),*a,file=o)
E=dict(os.environ,PATH='/opt/homebrew/bin:/usr/local/bin:'+os.environ.get('PATH','/usr/bin:/bin'),REFS=D,CHESS_SRC=CH+'/src/',CHESS_W=os.environ.get('CHESS_W','4'),PYTHONPATH=D);os.environ.update(E)
for d in('out','games','done'):os.makedirs(d,exist_ok=True)
while q:=sorted(glob.glob('queue/*.json'),key=os.path.getmtime):
    f=q[0];n=os.path.basename(f)[:-5];t=time.time()
    try:
        s=json.load(open(f));shutil.copy(f,f'games/{n}.json');import faces
        if s.get('face_src'):v,F,box=s['face_src'];faces.faces(n,v,0,F,box)
        log(n,'started, faces cut in',round(time.time()-t),'s')
        for c in(['make.py',f'games/{n}.json'],['cover.py',n],['cover.py','finish',n]):
            r=subprocess.run([sys.executable,*c],capture_output=True,text=True,env=E)
            if r.returncode:raise RuntimeError(' '.join(c)+': '+(r.stderr or r.stdout)[-900:])
        g=subprocess.run([sys.executable,'gate.py',f'lesson_{n}.mp4'],capture_output=True,text=True,env=E).stdout.strip().split('\n')[-1]
        log(n,'rendered in',round((time.time()-t)/60,1),'min |',g)
        if 'PASS' not in g:raise RuntimeError('gate: '+g)
        shutil.move(f'lesson_{n}.mp4',f'{CH}/gotham/{n}.new');os.replace(f'{CH}/gotham/{n}.new',f'{CH}/gotham/{n}.mp4');shutil.copy(f'queue/{n}.txt',f'{CH}/gotham/{n}.txt')
        os.replace(f,f'done/{n}.json')
    except Exception as e:
        log(n,'FAILED',str(e)[:1500]);os.replace(f,f'done/{n}.failed')
    shutil.rmtree(f'out/face_{n}',ignore_errors=True)
    for x in glob.glob(f'out/_{n}*.mp4')+[f'out/{n}.mp4']:
        if os.path.exists(x):os.remove(x)
log('nothing left')
