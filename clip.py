# clip.py NAME t0 t1 : a short silent sample of one moment, for looking at new effects
import sys,json,base64,make,subprocess
from playwright.sync_api import sync_playwright
n,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]);s=json.load(open(f'games/gotham_{n}.json'))
f=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -framerate 30 -c:v mjpeg -i - -c:v libx264 -crf 19 -preset veryfast -pix_fmt yuv420p out/clip_{n}.mp4'.split(),stdin=subprocess.PIPE)
with sync_playwright() as p:
    br,g,i=make.page(p,s)
    for k in range(int((b-a)*30)):f.stdin.write(base64.b64decode(g.evaluate(f'frame({a+k/30})')))
f.stdin.close();f.wait()
