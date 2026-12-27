"""python3 layout.py games/NAME.json  -> checks every label, bubble, badge and piece through the whole video:
overlaps, screen margins (YouTube's buttons and title), and how much neighboring pieces cover each other."""
import json,sys,make,collections
from playwright.sync_api import sync_playwright
s=json.load(open(sys.argv[1]))
if 'script' in s:
    import pace;s=pace.game(s)
import beat;s['env']=beat.envelope(s['audio']) if s.get('audio') else None
if s['env'] is None:s.pop('env')
A=lambda b:max(0,b[3]-b[1])*max(0,b[4]-b[2])
def ov(a,b):return max(0,min(a[3],b[3])-max(a[1],b[1]))*max(0,min(a[4],b[4])-max(a[2],b[2]))
R=collections.defaultdict(list);side=[]
with sync_playwright() as p:
    b,g,i=make.page(p,s);t=.1
    while t<i['END']-.1:
        B=[x for x in g.evaluate(f'boxes({t:.2f})') if x[5]>.5];U=[x for x in B if x[0]!='piece'];P=[x for x in B if x[0]=='piece']
        seen=set();U=[x for x in U if not (x[0] in seen or seen.add(x[0]))]
        for k,x in enumerate(U):
            if x[0]!='character head' and (x[1]<44 or x[3]>1036):R[f'{x[0]}: closer than 44 px to the screen edge'].append(t)
            if x[0] in('speech','player') and x[3]>900:R[f"{x[0]}: under YouTube's right side buttons"].append(t)
            if x[4]>1530:R[f'{x[0]}: under the video title'].append(t)
            if x[2]<120:R[f'{x[0]}: too close to the top'].append(t)
            for y in U[k+1:]:
                o=ov(x,y)/max(1,min(A(x),A(y)))
                if o>.06 and {x[0],y[0]}!={'bar','bar label'}:R[f'{x[0]} covers {y[0]} (up to {{:.0f}}%)'].append((t,100*o))
        Q=sorted(P,key=lambda x:x[4]);
        for k,x in enumerate(Q):
            for y in Q[k+1:]:
                if abs(x[4]-y[4])<14:side.append((ov(x,y)/max(1,min(A(x),A(y)))*100,t))
                elif ov(x,y)/A(x)>.62:R['piece hidden more than 62% by the one in front'].append(t)
        t+=.25
    b.close()
print('side by side pieces, worst overlap: %.0f%% at %.1f s'%max(side or [(0,0)]))
for k,v in sorted(R.items(),key=lambda z:-len(z[1])):
    T=[x[0] if isinstance(x,tuple) else x for x in v];m=max([x[1] for x in v if isinstance(x,tuple)] or [0]);print(f'{len(v)*.25:5.1f} s ',k.format(m) if '{' in k else k,'| from',round(min(T),1),'to',round(max(T),1))
if not R:print('nothing else overlaps or leaves the safe area')
