"""python3 cycle.py [videos folder] [gotham folder] -> queue.json, the posting order: Pawn, Knight, Bishop, Gotham, Rook, Queen, King, Gotham, one every 15 minutes.
A character with nothing left gives its turn to the next one. A Gotham clip is used once, ever (posted.txt)."""
import sys,json,glob,os,datetime as dt,captions
ORDER=['pawn','knight','bishop','GOTHAM','rook','queen','king','GOTHAM'];EVERY=15
def build(have,start):
    have={k:list(v) for k,v in have.items()};o=[];t=start;i=0;miss=0
    while any(have.values()) and miss<len(ORDER):
        k=ORDER[i%len(ORDER)];i+=1
        if not have.get(k):miss+=1;continue
        miss=0;o.append(dict(at=t.isoformat(),kind=k,file=have[k].pop(0)));t+=dt.timedelta(minutes=EVERY)
    return o
if __name__=='__main__':
    V=sys.argv[1] if len(sys.argv)>1 else '.';G=sys.argv[2] if len(sys.argv)>2 else 'gotham';done=set(open('posted.txt').read().split('\n')) if os.path.exists('posted.txt') else set();done|=set(open('hold.txt').read().split()) if os.path.exists('hold.txt') else set();have={k:[] for k in ORDER}
    for f in sorted(glob.glob(V+'/**/lesson_*.mp4',recursive=True)):
        n=os.path.basename(f)[7:-4];
        if not os.path.exists(f'games/teach_{n}.json'):continue
        c=json.load(open(f'games/teach_{n}.json')).get('char','pawn')
        if os.path.basename(f) not in done:have[c].append(f)
    have['GOTHAM']=[f for f in sorted(glob.glob(G+'/*.mp4')) if os.path.basename(f) not in done]
    q=build(have,dt.datetime.now(dt.timezone.utc).replace(second=0,microsecond=0));
    for x in q:
        n=os.path.basename(x['file'])[7:-4];g=os.path.splitext(x['file'])[0]+'.txt';x['caption']=open(g).read().strip() if x['kind']=='GOTHAM' and os.path.exists(g) else captions.lesson(n) if x['kind']!='GOTHAM' else ''
    json.dump(q,open('queue.json','w'),indent=1);print(len(q),'in the queue:',' '.join(x['kind'] for x in q[:16]))
