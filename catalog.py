"""python3 catalog.py -> catalog.json: every finished lesson the poster may use, with its piece and its own caption.
A video counts as finished when it is in the "videos" release (it only gets there past gate.py). hold.txt keeps one out."""
import json,os,urllib.request,captions
def assets():
    o=[];k=1;h={'Authorization':'Bearer '+os.environ['GH_TOKEN']} if os.environ.get('GH_TOKEN') else {};U='https://api.github.com/repos/envyllcompanies-lang/chess-shorts/releases/'
    i=json.load(urllib.request.urlopen(urllib.request.Request(U+'tags/videos',headers=h)))['id']
    while 1:
        a=json.load(urllib.request.urlopen(urllib.request.Request(f'{U}{i}/assets?per_page=100&page={k}',headers=h)));o+=a;k+=1
        if len(a)<100:return sorted(o,key=lambda x:x['updated_at'])
if __name__=='__main__':
    C=json.load(open('catalog.json')) if os.path.exists('catalog.json') else [];hold=set(open('hold.txt').read().split());have={x['name'] for x in C};A=[a['name'][7:-4] for a in assets() if a['name'].startswith('lesson_')]
    A.sort(key=lambda n:n not in captions.N) # the eight full lessons go first
    for n in A:
        g=f'games/teach_{n}.json'
        if n in have or f'lesson_{n}.mp4' in hold or not os.path.exists(g):continue
        c=captions.lesson(n);k=sum(x['base']==c for x in C)+1;C.append(dict(name=n,kind=json.load(open(g)).get('char','pawn'),base=c,caption=c if k==1 else f'{c} (Part {k})'))
    C=[x for x in C if f"lesson_{x['name']}.mp4" not in hold];json.dump(C,open('catalog.json','w'),indent=1);print(len(C),'videos')
