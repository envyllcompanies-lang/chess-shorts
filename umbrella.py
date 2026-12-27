"""The whole channel on one page. python3 umbrella.py checks that every category, puzzle theme and opening family has an owner."""
import re,csv,glob
CAST=dict(
 pawn=dict(owns=['Blunders','Scenarios','Pawn play'],title='The Pawn watches you {x}',themes='hanging_piece advanced_pawn promotion under_promotion en_passant',openings='',
  topics=['hanging a piece','missing checkmate in one','grabbing free pawns','moving the same piece twice','premoving into disaster','getting a pawn to the end','en passant','passed pawns','doubled pawns']),
 knight=dict(owns=['Traps','Tactics'],title='The Knight sells you {x}',themes='fork trapped_piece double_check discovered_attack discovered_check deflection attraction interference self_interference intermezzo overloading',openings='trap',
  topics=['the fake queen giveaway','fork traps','the fried liver','the fishing pole','the Blackburne trap','Stafford tricks','discovered attacks','winning the queen in 10 moves']),
 bishop=dict(owns=['Openings','Gambits'],title='The Bishop preaches {x}',themes='pin_prevents_attack pin_prevents_escape skewer x_ray collinear clearance',openings='all',
  topics=['the London','the Italian','the Caro-Kann','the Sicilian',"the Queen's Gambit","the King's Gambit",'the Danish','the Evans','the Scotch']),
 rook=dict(owns=['Endgames','Famous games','Chess history'],title='The Rook remembers {x}',themes='piece_endgame queen_rook_endgame zugzwang',openings='',
  topics=['two rook checkmate','king and pawn basics','the Lucena','the Philidor','the Opera Game','the Immortal Game','the Evergreen Game','Deep Blue against Kasparov']),
 queen=dict(owns=['Checkmates','Brilliant moves','Attacks'],title='The Queen judges {x}',themes='back_rank_mate anastasia_mate hook_mate arabian_mate boden_or_double_bishop_mate dovetail_mate smothered_mate mate_in sacrifice quiet_move attacking_f2_f7 kingside_attack queenside_attack',openings='',
  topics=['the smothered mate','back rank mate','the Arabian mate','the hook','ladder with a queen','famous queen sacrifices']),
 king=dict(owns=['Lessons','Defense','Rules'],title='The King teaches {x}',themes='check_escape defensive_move castling exposed_king capturing_defender',openings='',
  topics=['stopping the four move checkmate','three ways out of check','when to castle','stalemate','opening principles','what pieces are worth','how to think before a move']))
CREATOR=dict(owns=['Computer against computer','Player against player','Creator games'],title='credit the creator, name the matchup',look='custom world per creator, creator track, no piece characters')
ASKED=['Openings','Gambits','Famous games','Scenarios','Lessons','Traps','Blunders','Checkmates','Endgames','Tactics','Brilliant moves','Defense','Computer against computer','Player against player']
MADE=dict(pawn=['Blunders','Scenarios'],knight=['Traps'],king=['Lessons','Defense'],bishop=['Gambits'],queen=['Checkmates'],rook=['Endgames'],london=['Openings'],opera=['Famous games'])
if __name__=='__main__':
    own=[o for c in CAST.values() for o in c['owns']]+CREATOR['owns'];print('categories without an owner:',[a for a in ASKED if a not in own] or 'none','| owned twice:',[o for o in set(own) if own.count(o)>1] or 'none')
    t=re.findall(r'^def (\w+)\(puzzle',open('/home/claude/refs/lichess-puzzler/tagger/cook.py').read(),re.M);t=[x for x in t if x not in('log','cook')];h=sum((c['themes'].split() for c in CAST.values()),[]);print(len(t),'puzzle themes, no owner:',[x for x in t if x not in h] or 'none','| owned twice:',[x for x in set(h) if h.count(x)>1] or 'none')
    f={r[1].split(':')[0] for p in glob.glob('/home/claude/refs/chess-openings/?.tsv') for r in list(csv.reader(open(p),delimiter='\t'))[1:]};print(len(f),'opening families: all go to the Bishop, named traps to the Knight')
    m=[x for v in MADE.values() for x in v];print('first set covers',sorted(set(m)),'| next up:',[o for o in own if o not in m])
