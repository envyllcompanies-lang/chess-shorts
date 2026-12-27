"""python3 fetch.py NAME... : newest render from GitHub, safety check, 8 frames each into out/p_c.jpg"""
import sys,subprocess as s,cv2,numpy as np,os
R=[]
for n in sys.argv[1:]:
    f=f'lesson_{n}.mp4';s.run(['curl','-sfL','-o',f+'.new','https://github.com/envyllcompanies-lang/chess-shorts/releases/download/videos/'+f],check=True);os.replace(f+'.new',f)
    print(s.run(['python3','gate.py',f],capture_output=True,text=True).stdout.strip().split('\n')[-1])
    D=float(s.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout);I=[]
    for k in range(8):
        s.run(['ffmpeg','-v','error','-y','-ss',str(k*(D-1.2)/7),'-i',f,'-frames:v','1','-vf','scale=240:-1','out/_f.jpg'],check=True);I.append(cv2.imread('out/_f.jpg'))
    R.append(np.hstack(I))
cv2.imwrite('out/p_c.jpg',np.vstack(R),[1,84])
