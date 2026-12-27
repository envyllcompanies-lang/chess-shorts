"""python3 captions.py [NAME...]  -> post caption per video. Pieces: the name of the lesson, gambit, trap or game. Gotham: names with real ratings, or names and a hook."""
import sys,json,os
N=dict(king="Scholar's Mate: How to Stop It",knight='Legal Trap',bishop="Queen's Gambit",london='London System',opera='The Opera Game: Paul Morphy, 1858',queen='Smothered Mate',rook='Ladder Checkmate',pawn='Back Rank Checkmate',pawn2='The Square Rule',knight2='How to Spot a Fork',rook2='Lucena Position: Build a Bridge',bishop2='Fried Liver Attack',queen2='King and Queen Checkmate',king2='The Opposition')
T=dict(smothered_mate='Smothered Mate',back_rank_mate='Back Rank Checkmate',anastasia_mate="Anastasia's Mate",arabian_mate='Arabian Mate',hook_mate='Hook Mate',boden_or_double_bishop_mate="Boden's Mate",dovetail_mate='Dovetail Mate',double_check='Double Check',fork='The Fork',skewer='The Skewer',discovered_check='Discovered Check',discovered_attack='Discovered Attack',
 capturing_defender='Removing the Defender',deflection='Deflection',attraction='Attraction',trapped_piece='Trapped Piece',promotion='Pawn Promotion',pin_prevents_escape='The Pin',pin_prevents_attack='The Pin',intermezzo='The In Between Move',x_ray='X Ray Attack',zugzwang='Zugzwang',exposed_king='Exposed King',piece_endgame='Winning Endgame',defensive_move='Defend and Attack',en_passant='En Passant',hanging_piece='Hanging Piece',quiet_move='The Quiet Move',sacrifice='The Sacrifice')
def lesson(n):
    if n in N:return N[n]
    F=json.load(open(f'auto/{n}.json'))['F'];t=next((T[x] for x in T if x in F['themes'] and not(x=='sacrifice' and not F['sac'])),None);m=f"Checkmate in {F['k']}" if F['mate'] else None
    return f'{t}: {m}' if t and m and 'ate' not in t else t or m or 'Win a Piece'
def gotham(a,b,hook=None,ea=None,eb=None):return f'{a} ({ea}) vs {b} ({eb})' if ea and eb else f'{a} vs {b}'+(f': {hook}' if hook else '')
if __name__=='__main__':
    for n in sys.argv[1:] or [*N]:print(n,'|',lesson(n))
    print(gotham('AlphaZero','Stockfish','Queen in Jail'))
