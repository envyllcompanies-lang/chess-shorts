"""The analysis bar, straight from Stockfish: python3 evalbar.py NAME.. rewrites games/NAME.json eval as [second, share of the side at the bottom, word, number like chess.com].
One value for every position on the board, changing the moment the piece lands. Words stay as written for lessons."""
import sys,json,os,math,re;sys.path.insert(0,os.environ.get('REFS','/home/claude/refs')+'/python-chess');import chess,chess.engine
SF=os.environ.get('STOCKFISH') or '/home/claude/refs/sf11/src/stockfish';C='gsrc/bar_%s.json'
def val(e,b,mem):
    if b.is_checkmate():return [0. if b.turn else 1.,'1-0' if not b.turn else '0-1']
    if b.is_stalemate() or b.is_insufficient_material():return [.5,'DRAW']
    k=b.epd()
    if k not in mem:
        s=e.analyse(b,chess.engine.Limit(depth=20,time=.8))['score'].white();m=s.mate()
        if m is not None:mem[k]=[.995 if m>0 else .005,f'M{abs(m)}']
        else:
            c=s.score();c=0 if abs(c)<8 else c;mem[k]=[round(1/(1+math.exp(-.00368208*max(-1500,min(1500,c)))),4),'0.0' if not c else f'{c/100:+.1f}' if abs(c)<3000 else ('+' if c>0 else '-')+'30']
    return mem[k]
def show(v):
    """level and number on chess.com's scale, fitted to its own bar on 99 settled positions (Dec 27)"""
    c=math.log(v/(1-v))/.00368208;q=.0022*c+2.9e-5*c*abs(c);x=.6*c/100;return 1/(1+math.exp(-q)),'0.0' if abs(x)<.05 else f'{x:+.1f}'
def positions(d):
    """[second, board] for everything the viewer sees"""
    o=[];S=d['segs']
    for k,s in enumerate(S):
        b=chess.Board(s['fen']);end=S[k+1]['t0'] if k+1<len(S) else 1e9
        t0=s['t0'] if k else 0;o.append([t0,b.copy()])
        for w,t in zip(re.sub(r'\d+\.+','',s['moves']).split(),s['T']):
            b.push_san(w)
            if t<end:o.append([t,b.copy()])
    return o
def bar(d,name):
    f=C%name;mem=json.load(open(f)) if os.path.exists(f) else {};side=d.get('side','w');o=[]
    with chess.engine.SimpleEngine.popen_uci(SF) as e:
        for t,b in positions(d):
            v,n=val(e,b,mem)
            if n[0] in'+-0' and n not in('0-1',):v,n=show(v)
            v=v if side=='w' else 1-v
            if not o or abs(o[-1][1]-v)>.004 or o[-1][3]!=n:o.append([round(t,2),round(min(.985,max(.015,v)) if n not in('1-0','0-1') else v,3),'',n])
    json.dump(mem,open(f,'w'));return o
def put(d,name):
    """engine level for every position; the lesson's words ride on top. A word that asks a question hides the bar, so it never gives the answer away"""
    words=[[q[0],q[2]] for q in d['eval'] if q[2]];B=bar(d,name)
    if words:
        T=sorted({q[0] for q in B}|{w[0] for w in words});W=lambda t:next((w[1] for w in reversed(words) if w[0]<=t+1e-6),'');V=lambda t:next((q for q in reversed(B) if q[0]<=t+1e-6),B[0]);B=[[t,V(t)[1],W(t),V(t)[3]] for t in T]
        while len(B)>1 and B[0][2].endswith('?'):B.pop(0)
    d['eval']=B;return d
def confirm(d,name,keep=()):
    """second opinion: where the shown rating and the bar disagree, look deeper and let the deeper look decide. keep = moves he rated himself"""
    mem=json.load(open(C%name));out=[]
    W=lambda s:1/(1+math.exp(-.00368208*max(-1500,min(1500,s.score(mate_score=3000)))))
    with chess.engine.SimpleEngine.popen_uci(SF) as e:
        for s in d['segs']:
            b=chess.Board(s['fen']);v0=val(e,b,mem)[0]
            for i,w in enumerate(re.sub(r'\d+\.+','',s['moves']).split()):
                m=b.parse_san(w);who=b.turn;y=b.copy();y.push(m);v1=val(e,y,mem)[0];loss=(v0-v1) if who else (v1-v0);n=s['notes'].get(str(i+1)) or s['notes'].get(i+1);r=n.get('rate') if n else None
                if r and w not in keep and r not in('book','mate') and (r in('best','great','excellent','brilliant') and loss>.05 or r in('mistake','blunder','inaccuracy') and not {'inaccuracy':.05,'mistake':.1,'blunder':.2}[r]<loss<{'inaccuracy':.14,'mistake':.25,'blunder':2}[r]):
                    L=chess.engine.Limit(depth=24,time=4);A=e.analyse(b,L);a=W(A['score'].pov(who));g=a if A['pv'][0]==m else (W(e.analyse(b,L,root_moves=[m])['score'].pov(who)) if not y.is_game_over() else v1 if who else 1-v1);l=a-g
                    q='best' if A['pv'][0]==m else 'excellent' if l<.03 else None if l<.07 else 'inaccuracy' if l<.12 else 'mistake' if l<.22 else 'blunder'
                    if r in('great','brilliant') and l<.03:q=r
                    if q!=r:
                        out.append((w,r,q,round(l,2)))
                        if q:n['rate']=q
                        else:n.pop('rate')
                        if n.get('big') and q not in('blunder','brilliant'):n.pop('big')
                b=y;v0=v1
    print(name,'corrected',out);return d
if __name__=='__main__':
    for n in sys.argv[1:]:
        f=f'games/{n}.json';d=json.load(open(f));d=put(d,n);d=confirm(d,n) if d.get('duo') else d;json.dump(d,open(f,'w'));print(n,len(d['eval']),'bar values',d['eval'][:3])
