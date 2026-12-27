"""python3 patch.py NAME -> draws only the face shots again and lays them over out/gotham_NAME.mp4, then the cover"""
import sys,json,base64,subprocess,os,make
from playwright.sync_api import sync_playwright
n='gotham_'+sys.argv[1];s=json.load(open(f'games/{n}.json'));C=[]
with sync_playwright() as p:
    b,g,_=make.page(p,s)
    for i,(a,e) in enumerate(s['face']):
        A=int(-(-a*30//1));E=int(-(-e*30//1));f=f'out/pt_{n}_{i}.mkv';q=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','14','-preset','veryfast',f],stdin=subprocess.PIPE)
        for k in range(A,E):q.stdin.write(base64.b64decode(g.evaluate(f'frame({k/30})')))
        q.stdin.close();q.wait();C.append((f,A,E))
    b.close()
fc=[];z=0
for i,(f,A,E) in enumerate(C):fc+=[f'[0:v]trim=start_frame={z}:end_frame={A},setpts=PTS-STARTPTS[a{i}]',f'[{i+1}:v]setpts=PTS-STARTPTS,format=yuv420p[p{i}]'];z=E
fc=';'.join(fc+[f'[0:v]trim=start_frame={z},setpts=PTS-STARTPTS[z]',''.join(f'[a{i}][p{i}]' for i in range(len(C)))+f'[z]concat=n={2*len(C)+1}:v=1:a=0,fps=30[v{len(C)}]'])
subprocess.run(['ffmpeg','-y','-v','error','-i',f'out/{n}.mp4',*sum([['-i',c[0]] for c in C],[]),'-filter_complex',fc,'-map',f'[v{len(C)}]','-map','0:a','-c:v','libx264','-crf','17','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','copy',f'out/{n}_p.mp4'],check=True);os.replace(f'out/{n}_p.mp4',f'out/{n}.mp4')
subprocess.run([sys.executable,'cover.py','finish',n],check=True)
