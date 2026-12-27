"""python3 gotham.py ID -> games/gotham_NAME.json and its sound, in the fixed Gotham format.
gsrc/ID.mp4 + ID.en-orig.json3 come from the fetcher; gsrc/ID.plan.json is the reading of the clip:
 name, fen, moves [[san, second it is played in HIS video]...], extra [[san, second]...] after his last word until the game is over,
 kicker/title, cover, caption, props, zooms, notes, bar, tail captions.
Rules: no @ on screen, his voice at its own speed, every move when he plays it, always play to the end of the game, no caption that puts words in his mouth."""
import sys,json,re,subprocess,wave,numpy as np
sys.path.insert(0,'/home/claude/refs/python-chess');import chess
def words(v,fix={}):
    d=json.load(open(f'gsrc/{v}.en-orig.json3'));return [(round((e['tStartMs']+s.get('tOffsetMs',0))/1000,2),fix.get(s['utf8'].strip(),s['utf8'].strip())) for e in d['events'] for s in e.get('segs',[]) if s['utf8'].strip() and s['utf8'].strip() not in('[music]',)]
def caps(W,end):
    """his own words, 1 to 4 at a time, never across a pause or a sentence end"""
    o=[];c=[]
    for i,(t,w) in enumerate(W):
        c.append((t,w));n=W[i+1][0] if i+1<len(W) else end
        if len(c)>=4 or len(' '.join(x[1] for x in c))>17 or n-t>.75 or re.search(r'[.?!,]$',w):o.append([c[0][0],re.sub(r'[.,]$','',' '.join(x[1] for x in c))]);c=[]
    return o+([[c[0][0],' '.join(x[1] for x in c)]] if c else [])
def build(v):
    p=json.load(open(f'gsrc/{v}.plan.json'));n='gotham_'+p['name'];b=chess.Board(p['fen']);S=[];M=p['moves']+p.get('extra',[]);sn=b.fullmove_number
    for s,t in M:m=b.parse_san(s);S.append((f'{b.fullmove_number}.' if b.turn else f'{b.fullmove_number}...' if not S else '')+b.san(m));b.push(m)
    T=[t for _,t in M];assert T==sorted(T) and all(y-x>.25 for x,y in zip(T,T[1:])),T
    assert b.is_game_over() or p.get('ends') in('resigns','agreed draw'),'the game must be played to its end'
    W=words(v,p.get('fix',{}));stop=p['stop'];C=[c for c in caps(W,stop) if c[0]<p.get('voice_end',99)]+p.get('tail',[])
    for a,t in p.get('say',{}).items():C=[c for c in C if c[0]!=float(a)]+([[float(a),t]] if t else [])
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'gsrc/{v}.mp4','-vn','-ac','1','-ar','48000','-af',f"apad=whole_dur={stop+.2},afade=t=out:st={p.get('voice_end',stop)-.12}:d=.12" if p.get('voice_end') else f'apad=whole_dur={stop+.2}','-t',str(stop+.2),f'voices/{n}.wav'],check=True)
    d=dict(name=n,side=p.get('side','w'),hud='',kicker=p['kicker'],title=p['title'],hero=p['hero'],hook=[],fen=p['fen'],moves=' '.join(S),T=T,stop=stop,caps=sorted(C),notes=p.get('notes',{}),flashes=[],bar=p['bar'],props=p.get('props',[]),zooms=p.get('zooms',[]),audio=f'voices/{n}.wav',credit='',cover=p['cover'],**{'from':sn-1})
    json.dump(d,open(f'games/{n}.json','w'),indent=1);open(f'gsrc/{n}.txt','w').write(p['caption']);print(n,len(T),'moves,',d['moves'],'| over:',b.result());print(d['caps'])
if __name__=='__main__':build(sys.argv[1])
