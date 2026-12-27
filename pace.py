"""Natural speech timing, shared by every video. Speech comes first; moves are pinned to words.
   Script format:  "He gives up [19]the knight. {.6}Wow."   [19] = move 19 lands on the next word, {.6} = extra pause in seconds
   With a real recording, pass word times instead (see from_words)."""
import re,json,sys
ONE={'e8':2,'e4':2,'d8':2,'b8':2,'b3':2,'b5':2,'e6':2,'g6':2,'d5':2,'d6':2,'1858':4,"you're":1,"he's":1,'opera':3,'queen':1,'pieces':2,'morphy':2,'legal':2,'free':1,'move':1,'moves':1,'takes':1,'one':1,'gives':1,'gave':1,'before':2,'checkmate':2,'square':1,'whole':1,'leave':1,'leaves':1,'people':2,'normal':2,'little':2,'castles':2,'black':1,'game':1,'here':1,'there':1,'because':2,'defends':2,'joins':1,'once':1,'white':1,'loses':2,'needed':2,'never':2,'mistake':2,'more':1,'have':1,'cousins':2,'cousin':2}
def syl(w):
    w=re.sub(r"[^a-z0-9']",'',w.lower())
    if not w:return 0
    if w in ONE:return ONE[w]
    n=len(re.findall(r'[aeiouy]+',re.sub(r"(es|ed|e)$",'',w.replace("'",'')) or w));return max(1,n)
def word(w,energy=0):
    """seconds to say it: about 5 syllables a second, slower on stressed words and before a pause"""
    n=syl(w)
    if n==0:return .4
    d=.065+n*.142
    if re.search(r'[A-Z]{3}',w):d*=1.22
    if re.search(r'[.,?!]$',w):d*=1.18
    return d*(1-.08*energy)
def pause(w):return .45 if w.endswith('...') else .29 if re.search(r'[.?!]$',w) else .12 if w.endswith((',',':')) else 0
def speak(text,t=0,energy=0):
    """-> [[start,dur,word]], {move: time}, end"""
    W=[];M={};pend=[]
    for tok in re.findall(r'\[\d+\]|\{[\d.]+\}|[^\s\[\]{}]+',text):
        if tok[0]=='[':pend.append(int(tok[1:-1]));continue
        if tok[0]=='{':t+=float(tok[1:-1]);continue
        d=word(tok,energy)
        for p in pend:M[p]=round(t+.04,3)
        pend=[];W.append([round(t,3),round(d,3),tok]);t+=d+pause(tok)*(1-.35*energy)
    return W,M,t
def phrases(W,mx=4):
    """captions: short groups that break where the speaker breathes"""
    out=[];cur=[]
    for i,w in enumerate(W):
        cur.append(w);brk=re.search(r'[.,?!]$',w[2]);long=sum(len(x[2])+1 for x in cur)>19
        if brk or len(cur)>=mx or long:out.append(cur);cur=[]
    if cur:out.append(cur)
    return out
def game(spec):
    W,M,end=speak(' '.join(spec['script']),.12) if 'words' not in spec else from_words(spec)
    n=len([x for x in re.findall(r'\S+',re.sub(r'\d+\.','',spec['moves'])) if x])
    miss=[i for i in range(1,n+1) if i not in M];assert not miss,('moves without a word',miss)
    T=[M[i] for i in range(1,n+1)];assert T==sorted(T),'moves out of order'
    spec['T']=T;spec['caps']=[[p[0][0],' '.join(x[2] for x in p),[x[0] for x in p]] for p in phrases(W)];spec['words_t']=W;spec['stop']=round(end+1.0,2)
    wpm=len(W)/(W[-1][0]+W[-1][1])*60;print(f"{spec['name']}: {len(W)} words, {spec['stop']} s, {wpm:.0f} words a minute, closest moves {min(b-a for a,b in zip(T,T[1:])):.2f} s");return spec
def from_words(spec):
    """words: [[start,end,text]] from a real recording, pins: {move: word index}"""
    W=[[a,b-a,w] for a,b,w in spec['words']];return W,{int(k):W[v][0]+.04 for k,v in spec['pins'].items()},W[-1][0]+W[-1][1]
