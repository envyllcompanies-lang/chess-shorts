# sh.sh OUT t t t ... : a contact sheet of plain frames
cd /home/claude/chess; o=$1; shift; rm -f out/still_*.jpg; python3 make.py games/${G:-gotham_jail}.json "$@" >/tmp/mk.log 2>&1 || tail -5 /tmp/mk.log; python3 - "$o" <<'P'
import glob,cv2,numpy as np,sys
f=sorted(glob.glob('out/still_*.jpg'));I=[]
for p in f:
    i=cv2.resize(cv2.imread(p),(330,587),interpolation=cv2.INTER_AREA);cv2.putText(i,p[-10:-4],(4,580),0,.5,(255,255,0),1);I.append(i)
while len(I)%8:I.append(np.zeros_like(I[0]))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[k:k+8]) for k in range(0,len(I),8)]),[1,85])
P
