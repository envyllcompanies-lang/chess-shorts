"""Stockfish check for every lesson: python3 sf.py. Uses python-chess (GPL) and Stockfish (GPL) as tools."""
import sys,os;REFS=os.environ.get('REFS','/home/claude/refs');sys.path.insert(0,REFS+'/python-chess')
import chess,chess.engine,csv,glob
E=None
def eng():
    global E
    E=E or chess.engine.SimpleEngine.popen_uci(os.environ.get('STOCKFISH','./stockfish11'));return E
def ev(b,d=20,n=1):
    r=eng().analyse(b,chess.engine.Limit(depth=d),multipv=n);return [(b.san(x['pv'][0]),str(x['score'].white()),b.variation_san(x['pv'][:6])) for x in r]
def play(s,fen=chess.STARTING_FEN):
    b=chess.Board(fen)
    for t in s.replace('...',' ').split():
        t=t.split('.')[-1]
        if t:b.push_san(t)
    return b
OP={}
def opening(b0):
    """longest named opening in the lichess-org list that the moves run through"""
    if not OP:
        for f in glob.glob(REFS+'/chess-openings/?.tsv'):
            for r in list(csv.reader(open(f),delimiter='\t'))[1:]:
                b=chess.Board();[b.push_san(t) for t in r[2].split() if t[0].isalpha()];OP[b.epd()]=(r[0],r[1])
    b=chess.Board();o=None
    for m in b0.move_stack:b.push(m);o=OP.get(b.epd(),o)
    return o
if __name__=='__main__':
    L='e4 e5 Nf3 d6 Bc4 Bg4 Nc3 g6';b=play(L);print('KNIGHT',opening(b),'\n best',ev(b,20,2));b=play(L+' Nxe5');print(' replies',ev(b,20,3));b=play('e4 e5 Nf3 Nc6 Bc4 d6 Nc3 Bg4 Nxe5');print(' with Nc6',ev(b,20,2))
    b=play('e4 e5 Qh5 Nc6 Bc4');print('KING',opening(b),'\n replies',ev(b,20,4));b=play('e4 e5 Qh5 Nc6 Bc4 g6 Qf3 Nf6');print(' end',ev(b,20))
    b=play('d4 d5 c4 dxc4 e3 b5 a4 c6 axb5 cxb5 Qf3');print('BISHOP',opening(b),'\n replies',ev(b,20,4))
    b=play('d4 d5 c4 dxc4 e3 b5 a4');print(' after a4',ev(b,20,3))
    f='4r2k/pp4pp/1q6/6N1/2Q5/8/5PPP/6K1 w - - 0 1';b=chess.Board(f);print('QUEEN',b.is_valid(),ev(b,20,2));b=play('Nf7+ Kg8 Nh6+ Kh8 Qg8+ Rxg8 Nf7#',f);print(' mate',b.is_checkmate())
    f='8/8/8/4k3/8/8/8/RR5K w - - 0 1';b=play('Ra4 Kd5 Rb5+ Kd6 Ra6+ Kc7 Rh5 Kb7 Rg6 Kc7 Rh7+ Kd8 Rg8#',f);print('ROOK mate',b.is_checkmate())
    f='6k1/5ppp/8/p3R3/8/8/1r3PPP/6K1 w - - 0 1';print('PAWN',ev(chess.Board(f),20,2),play('Rxa5 Rb1#',f).is_checkmate())
    eng().quit()
