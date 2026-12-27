"""Honest move ratings from Stockfish: rates(fen, [san..]) -> best great brilliant inaccuracy mistake blunder mate or None for every move"""
import sys,json,os,math,glob,re;sys.path.insert(0,os.environ.get('REFS','/home/claude/refs')+'/python-chess');import chess,chess.engine
SF=os.environ.get('STOCKFISH') or '/home/claude/refs/sf11/src/stockfish';C='gsrc/rates.json';V={1:1,2:3,3:3,4:5,5:9,6:0}
wp=lambda s:1/(1+math.exp(-.00368208*max(-1500,min(1500,s.score(mate_score=3000)))))
def look(e,b,mem):
    k=b.epd()
    if k not in mem:mem[k]=[] if b.is_game_over() else [[i['pv'][0].uci(),round(wp(i['score'].pov(b.turn)),4)] for i in e.analyse(b,chess.engine.Limit(depth=16,time=1.2),multipv=2)]
    return mem[k]
def one(e,b,m,L,mem):
    for u,w in L:
        if u==m.uci():return w
    k=b.epd()+'|'+m.uci()
    if k not in mem:mem[k]=round(wp(e.analyse(b,chess.engine.Limit(depth=16,time=1.2),root_moves=[m])['score'].pov(b.turn)),4)
    return min(mem[k],L[-1][1])
def sac(b,m):
    """a real piece goes where it can be taken for less"""
    p=b.piece_at(m.from_square);x=b.piece_at(m.to_square)
    if p.piece_type in(1,6):return False
    y=b.copy();y.push(m);g=V[p.piece_type]-(V[x.piece_type] if x else 0);A=[q for q in y.attackers(y.turn,m.to_square) if y.is_legal(chess.Move(q,m.to_square))];d=y.attackers(not y.turn,m.to_square)
    return bool(A) and g>=3 and (not d or V[p.piece_type]-min(V[y.piece_at(q).piece_type] for q in A)>=2)
_B=None
def book():
    """every position in the named openings list: a move into one of them is a book move"""
    global _B
    if _B is None:
        _B=set()
        for f in glob.glob(os.environ.get('REFS','/home/claude/refs')+'/chess-openings/?.tsv'):
            for l in open(f).read().split('\n')[1:]:
                if l:
                    b=chess.Board()
                    for w in re.sub(r'\d+\.','',l.split('\t')[2]).split():
                        b.push_san(w);_B.add(b.epd())
    return _B
def rates(fen,sans):
    B=book();mem=json.load(open(C)) if os.path.exists(C) else {};b=chess.Board(fen);o=[]
    with chess.engine.SimpleEngine.popen_uci(SF) as e:
        e.configure({'Hash':128});prev=None
        for s in sans:
            m=b.parse_san(s);L=look(e,b,mem);y=b.copy();y.push(m);r=None
            best=L[0][1];got=1. if y.is_checkmate() else .5 if y.is_game_over() else one(e,b,m,L,mem);loss=best-got;top=m.uci()==L[0][0]
            if y.is_checkmate():r='mate'
            elif y.epd() in B and loss<.09:r='book'
            elif loss>=.22:r='blunder'
            elif loss>=.12:r='mistake'
            elif loss>=.07:r='inaccuracy'
            elif loss<.02 and sac(b,m) and got>.55:r='brilliant'
            elif (top or loss<.005) and len(L)>1 and best-L[1][1]>.15 and m.to_square!=prev and not b.is_check():r='great'
            elif top or loss<.004:r='best'
            elif loss<.02:r='excellent'
            o.append(r);prev=m.to_square;b=y
    os.makedirs('gsrc',exist_ok=True);json.dump(mem,open(C,'w'));return o
if __name__=='__main__':
    for n in sys.argv[1:]:
        for q in json.load(open(f'games/gotham_{n}.json'))['segs']:
            m=q['moves'].split()
            if m:print(n,q['t0'],' '.join(f"{a}{dict(great='!',brilliant='!!',inaccuracy='?!',mistake='?',blunder='??').get(r,'')}"+(f'@{t}' if r not in(None,'best') else '') for a,r,t in zip(m,rates(q['fen'],m),q['T'])))
