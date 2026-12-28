"""Pins for the fourth set of lessons. Same format as lessons.py."""
from teach_fen import fen
C='calm'
B1='6k1/pp3ppp/3p4/2p1p3/2PnP3/3P4/PP2BPPP/6K1 w - - 0 1';B2='6k1/1p1b1ppp/p3p3/3pP3/3P4/3B4/PP3PPP/6K1 b - - 0 1'
QA='3r2k1/pp3ppp/8/3q4/8/1Q6/PP3PPP/4R1K1 w - - 0 1'
IT='e4 e5 Nf3 Nc6 Bc4 Bc5'
KC='rnbqk1nr/pppp1ppp/8/4p3/1b2P3/3P1N2/PPP1BPPP/RNBQK2R w KQkq - 0 1';KT='r2qk2r/p1pp1ppp/bpn2n2/4p3/4P3/2N2N2/PPPP1PPP/R1BQK2R w KQkq - 0 1';KI='rnbqk1r1/ppppbp1p/5n2/8/8/5N2/PPPPBP1P/RNBQK2R w KQ - 0 1';KR='rn1qk1nr/pbpp1ppp/1p2p3/8/8/4P1PN/PPPPBP1P/RN1QK2R w KQkq - 0 1'
P='8/ppp5/8/PPP5/6k1/8/8/6K1 w - - 0 1'
N1='3q4/8/8/3k4/8/8/5PPP/R5K1 w - - 0 1';N2='r5k1/p2p1ppp/8/3q4/8/7P/4BPP1/4Q1K1 w - - 0 1';N3='r5k1/p2p1ppp/8/3q4/8/7P/4BP2/4Q1K1 w - - 0 1'
RA='R7/P4pk1/6p1/7p/8/6P1/5PKP/r7 w - - 0 1';RB='8/5pk1/r5p1/7p/8/P5P1/5PKP/R7 w - - 0 1';RC='3R4/6k1/6p1/7p/8/p7/5PPP/6K1 w - - 0 1'
LS={}
# CONCEPT: good bishop, bad bishop
LS['bishop4']=dict(char='bishop',side='w',sig=[(24,0)],tag={1:'close',32:'close'},rage=[6,12],mood={6:.5,12:.5},
 gap={0:.15,1:.6,2:.3,4:.5,6:.6,7:.2,8:.6,9:.2,11:.15,12:.6,13:.2,14:.55,15:.2,18:.4,19:.3,20:.5,22:.6,23:.2,24:.3,25:.6,26:.2,29:.6,30:.6,31:.35},
 segs=[dict(at=0,fen=B1,moves='1.Kf1',pin=[],lose=False),
  dict(at=(15,0,-.1),fen=B2,moves='1...Bb5',pin=[],lose=False),
  dict(at=(23,0,-.1),fen=fen(''),moves='1.d4 d5 2.Bf4 Nf6 3.e3',pin=[(23,1),(23,5),(24,1),(24,'end',.02),(25,1)],notes={3:dict(rate='best',big=1),5:dict(rate='best')}),
  dict(at=(26,0,-.1),fen=B2,moves='1...Bb5 2.Bxb5 axb5',pin=[(27,0),(29,1),(29,5)],notes={1:dict(rate='best',big=1)})],
 props=[('tag','e2','THIS FELLA',(2,1),(3,0)),('spot','c4 e4 d3',(4,1),(5,0)),('x!','c4 e4 d3',(5,0),(6,'end')),('tag!','d4','CANNOT TOUCH HIM',(10,3),(12,'end')),('tag','d3','LIGHT',(16,0),(17,0)),('spot','d4 e5',(17,0),(18,0)),
  ('path','d3','h7',(19,0),(20,'end')),('path','d3','a6',(20,0),(20,'end')),('x!','e6 c6',(22,0),(22,'end')),('tag!','d7','STUCK',(21,4),(22,'end')),('path','f4','c7',(25,0),(25,'end')),('path','b5','d3',(28,0),(29,0))],
 bar=[(0,.4,'TWO BISHOPS'),((7,0),.35,'BAD BISHOP'),((15,0),.7,'GOOD BISHOP'),((23,0),.52,'OUT FIRST'),((26,0),.6,'TRADE HIM')],
 mus=[(0,(2,0),'soft'),((2,0),(9,0),'calm'),((9,0),(13,0),'build'),((13,0),(23,0),'bright'),((23,0),(30,0),'calm'),((30,0),99,'drop')])
# CONCEPT: the overloaded piece
LS['queen4']=dict(char='queen',side='w',sig=[(9,0)],tag={1:'close',29:'close'},rage=[12,24],mood={12:.3},
 gap={0:.2,1:.6,2:.15,3:.45,4:.15,5:.6,6:.12,7:.15,8:.6,9:.6,10:.55,11:.3,12:.8,13:.3,14:.2,15:.6,16:.6,17:.2,18:.2,19:.25,20:.6,21:.2,22:.3,23:.2,24:.65,25:.25,26:.6,27:.12,28:.15},
 segs=[dict(at=0,fen=QA,moves='1.Qxd5 Rxd5 2.Re8#',pin=[(9,2),(10,4),(11,1)],key=[1,3],notes={1:dict(rate='brilliant',big=1),2:dict(rate='blunder'),3:dict(big=1)}),
  dict(at=(13,0,-.1),fen=QA,moves='1.Qxd5 Rf8',pin=[(13,1),(14,1)],key=[1],notes={1:dict(rate='best')}),
  dict(at=(16,0,-.1),fen=QA,moves='1.Qxd5',pin=[],lose=False),
  dict(at=(21,0,-.1),fen=QA,moves='1.Re8+ Rxe8',pin=[(22,1),(23,1)],notes={1:dict(rate='blunder',big=1)}),
  dict(at=(25,0,-.1),fen=QA,moves='1.Qxd5 Rxd5 2.Re8#',pin=[(25,1),(25,'end',.0),(26,1)],key=[1,3],notes={3:dict(big=1)})],
 props=[('tag!','d8','TWO JOBS',(0,1),(1,'end')),('path!','d8','d5',(3,0),(3,'end')),('path!','d8','e8',(5,0),(5,'end')),('spot','d5 e8',(8,0),(8,'end')),('path','e1','e8',(10,7),(11,1)),('tag!','d8','OVERLOADED',(16,2),(17,0)),
  ('path!','d8','d5',(20,0),(20,'end')),('path!','d8','e8',(20,1),(20,'end')),('tag!','d8','STILL HOME',(24,1),(24,'end'))],
 bar=[(0,.55,'WATCH THE ROOK'),((9,2,.2),.95,'QUEEN TAKEN'),((11,1,.2),1,'CHECKMATE'),((13,1,.2),.95,'FREE QUEEN'),((16,0),.6,'FIND IT'),((22,1,.2),.1,'TOO EARLY'),((25,1,.2),.95,'GUARD GONE'),((26,1,.2),1,'CHECKMATE')],
 mus=[(0,(2,0),'soft'),((2,0),(9,0),'build'),((9,0),(13,0),'drop'),((13,0),(17,0),'bright'),((17,0),(21,0),'calm'),((21,0),(25,0),'build'),((25,0),99,'drop')],memes=[((24,'end',-.02),'boom')])
# RULES: castling, all five, and what people get wrong
LS['king4']=dict(char='king',side='w',sig=[(27,0)],tag={1:'close',21:'close',37:'close'},rage=[1,11,12,21,24,27],mood={1:.7,2:.4,11:.8,12:.7,18:.5,21:1,24:.6,27:.7,28:.4},
 gap={0:.2,1:.2,2:.6,3:.2,4:.55,5:.2,6:.6,7:.3,8:.15,9:.3,10:.12,11:.12,12:.6,13:.15,14:.6,15:.15,16:.6,17:.15,18:.25,19:.15,20:.25,21:.6,22:.15,23:.15,24:.6,25:.25,26:.25,27:.12,28:.6,29:.2,30:.2,31:.15,32:.25,33:.6,34:.15,35:.55,36:.2},
 segs=[dict(at=0,fen=fen(IT),moves='4.O-O',pin=[(4,1)],notes={1:dict(rate='best',big=1)}),
  dict(at=(8,0,-.1),fen=fen(IT),moves='4.Ke2 Nf6 5.Ke1',pin=[(10,1),(11,0),(12,2)],notes={1:dict(rate='blunder')}),
  dict(at=(13,0,-.1),fen=fen('e4 e5'),moves='2.Nf3',pin=[],lose=False),
  dict(at=(15,0,-.1),fen=KC,moves='1.c3',pin=[],lose=False),
  dict(at=(17,0,-.1),fen=KT,moves='1.d3',pin=[],lose=False),
  dict(at=(22,0,-.1),fen=KI,moves='1.d3',pin=[],lose=False),
  dict(at=(25,0,-.1),fen=KR,moves='1.O-O',pin=[(28,1)],notes={1:dict(rate='best',big=1)}),
  dict(at=(29,0,-.1),fen=KT,moves='1.d3 d6 2.O-O',pin=[(31,0),(32,0),(33,1)],key=[1],notes={1:dict(rate='best',big=1),3:dict(rate='best')})],
 props=[('tag','g1','SAFE',(5,0),(6,'end')),('tag','f1','AWAKE',(5,4),(6,'end')),('x!','g1 c1',(12,3),(12,'end',.4)),('x!','f1 g1',(14,0),(14,'end')),('path!','b4','e1',(16,0),(16,'end')),('path!','a6','f1',(19,0),(21,'end')),('x!','f1',(20,4),(21,'end')),
  ('path!','g8','g1',(23,0),(24,'end')),('x!','g1',(23,3),(24,'end')),('path!','b7','h1',(26,0),(28,0)),('path!','a6','f1',(29,0),(30,0)),('tag','d3','CLOSED',(32,2),(33,0))],
 bar=[(0,.55,'CASTLING'),((8,0),.55,'RULE 1'),((11,0),.4,'GONE'),((13,0),.55,'RULE 2'),((15,0),.55,'RULE 3'),((17,0),.55,'RULE 4'),((22,0),.5,'RULE 5'),((25,0),.6,'THIS IS FINE'),((29,0),.55,'FIX IT')],
 mus=[(0,(3,0),'drop'),((3,0),(8,0),'calm'),((8,0),(17,0),'build'),((17,0),(22,0),'drop'),((22,0),(25,0),'soft'),((25,0),(29,0),'bright'),((29,0),(34,0),'calm'),((34,0),99,'drop')],memes=[((21,'end',-.02),'boom')])
# CONCEPT: the pawn breakthrough
LS['pawn4']=dict(char='pawn',side='w',sig=[(9,0)],tag={3:'close',15:'close',35:'close'},rage=[3,9,10,11,15,19,20,22,34,35],mood={3:.6,9:.9,10:1,11:1,13:.4,14:.3,15:.9,19:.9,20:.8,21:.7,22:1,24:.4,27:.6,34:.7,35:1},
 gap={0:.12,1:.2,2:.12,3:.6,4:.2,5:.55,6:.2,7:.15,8:.45,9:.5,10:.12,11:.6,12:.45,13:.15,14:.12,15:.6,16:.25,17:.15,18:.45,19:.12,20:.12,21:.25,22:.75,23:.25,24:.15,25:.5,26:.12,27:.75,28:.6,29:.25,30:.65,31:.15,32:.2,33:.6,34:.2,35:.5},
 segs=[dict(at=0,fen=P,moves='1.b6 axb6 2.c6 bxc6 3.a6 Kf3 4.a7 Ke2 5.a8=Q',pin=[(9,0),(10,1),(12,4),(13,1),(19,0),(19,0,.36),(20,0,.2),(21,0,.2),(22,2)],key=[1,3],notes={1:dict(rate='brilliant',big=1),3:dict(rate='brilliant',big=1),9:dict(big=1)}),
  dict(at=(23,0,-.1),fen=P,moves='1.b6 cxb6 2.a6 bxa6 3.c6',pin=[(23,1),(23,4),(25,0),(26,1),(27,1)],key=[3],notes={3:dict(rate='best',big=1)}),
  dict(at=(28,0,-.1),fen=P,moves='1.a6 b6',pin=[(29,3),(30,1)],notes={1:dict(rate='mistake',big=1)}),
  dict(at=(31,0,-.1),fen=P,moves='1.b6',pin=[(32,1)],notes={})],
 props=[('spot','a5 b5 c5',(0,0),(1,0)),('spot','a7 b7 c7',(1,0),(2,0)),('tag','b5','ME',(7,0),(9,0)),('path','a5','a8',(16,2),(19,0)),('tag','a8','QUEEN',(22,2,.2),(23,0,-.2)),('path','c6','c8',(27,2),(27,'end',.4)),('x!','b6',(30,2),(30,'end')),('tag!','g4','FAR AWAY',(33,0),(33,'end'))],
 bar=[(0,.5,'STUCK?'),((9,0,.2),.6,'FORWARD'),((12,4,.2),.8,'KEEP PUSHING'),((19,0),.95,'RUN'),((22,2,.2),1,'QUEEN'),((23,0),.8,'THE OTHER WAY'),((28,0),.5,'WRONG PAWN'),((31,0),.6,'MIDDLE FIRST')],
 mus=[(0,(4,0),'build'),((4,0),(9,0),'soft'),((9,0),(16,0),'drop'),((16,0),(19,0),'build'),((19,0),(23,0),'drop'),((23,0),(28,0),'bright'),((28,0),(34,0),'calm'),((34,0),99,'drop')],memes=[((30,'end',-.02),'boom')])
# CONCEPT: the skewer
LS['knight4']=dict(char='knight',side='w',sig=[(15,0)],tag={2:'close',28:'close',35:'close'},rage=[10,28],mood={10:.5,15:.3,28:.7},
 gap={0:.15,1:.15,2:.6,3:.25,4:.6,5:.12,6:.2,7:.15,8:.55,9:.15,10:.55,11:.12,12:.12,13:.55,14:.25,15:.7,16:.2,17:.15,18:.55,19:.2,20:.12,21:.5,22:.7,23:.12,24:.15,25:.55,26:.3,27:.12,28:.7,29:.2,30:.2,31:.6,32:.12,33:.3,34:.12},
 segs=[dict(at=0,fen=N1,moves='1.Rd1+ Ke6 2.Rxd8',pin=[(9,2),(11,3),(15,0)],key=[1,3],notes={1:dict(rate='brilliant',big=1),3:dict(rate='best',big=1)}),
  dict(at=(16,0,-.1),fen=N2,moves='1.Bf3 Qd6 2.Bxa8',pin=[(19,2),(20,3),(22,2)],key=[1],notes={1:dict(rate='brilliant',big=1),3:dict(rate='best',big=1)}),
  dict(at=(23,0,-.1),fen=N2,moves='1.Bf3',pin=[(23,1)],notes={}),
  dict(at=(26,0,-.1),fen=N3,moves='1.Bf3 Qxf3',pin=[(26,0,.05),(26,4)],notes={1:dict(rate='blunder',big=1)}),
  dict(at=(29,0,-.1),fen=N1,moves='1.Rd1+',pin=[(32,0)],notes={})],
 props=[('tag!','d5','BIG GUY',(4,3),(5,0)),('spot','d5',(6,0),(7,0)),('tag!','d8','QUEEN',(7,0),(8,'end')),('path','d1','d8',(8,0),(9,2)),('path!','d1','d8',(10,0),(11,0)),('tag!','d5','QUEEN',(17,0),(18,'end')),('tag!','a8','ROOK',(18,0),(18,'end')),('path!','f3','a8',(19,'end',.1),(20,3)),
  ('path','g2','f3',(24,0),(25,'end')),('tag','g2','PROTECTS HIM',(25,0),(25,'end')),('path','d1','d8',(30,0),(32,0))],
 bar=[(0,.7,'WATCH'),((9,2,.2),.7,'SKEWER'),((15,0,.2),.98,'FREE QUEEN'),((16,0),.4,'AGAIN'),((19,2,.2),.6,'SKEWER'),((22,2,.2),.7,'FREE ROOK'),((23,0),.5,'CAREFUL'),((26,4,.2),.05,'A SNACK'),((29,0),.5,'FIND THE LINE')],
 mus=[(0,(3,0),'drop'),((3,0),(9,0),'calm'),((9,0),(14,0),'build'),((14,0),(16,0),'drop'),((16,0),(22,0),'bright'),((22,0),(26,0),'soft'),((26,0),(29,0),'build'),((29,0),99,'drop')],memes=[((28,'end',-.02),'boom')])
# CONCEPT: rooks go behind passed pawns
LS['rook4']=dict(char='rook',side='w',sig=[(20,0)],tag={2:'close',38:'close'},rage=[8],mood={8:.4,9:.3},
 gap={0:.25,1:.2,2:.6,3:.2,4:.15,5:.2,6:.55,7:.2,8:.15,9:.65,10:.6,11:.3,12:.2,13:.3,14:.2,15:.6,16:.15,17:.15,18:.6,19:.2,20:.6,21:.15,22:.3,23:.15,24:.6,25:.15,26:.3,27:.2,28:.5,29:.3,30:.2,31:.7,32:.25,33:.6,34:.2,35:.2,36:.6,37:.25},
 segs=[dict(at=0,fen=RA,moves='1.Rb8 Rxa7',pin=[(7,2),(7,6)],notes={1:dict(rate='mistake')}),
  dict(at=(10,0,-.1),fen=RB,moves='1.a4 Kf6 2.a5 Ke6',pin=[(11,1),(12,2),(13,1),(14,0)],notes={1:dict(rate='best'),3:dict(rate='best')}),
  dict(at=(25,0,-.1),fen=RC,moves='1.Rd7+ Kf6 2.Ra7 Ke6 3.Rxa3',pin=[(29,0),(30,0,.3),(30,'end',.0),(31,0,.05),(31,3)],key=[5],notes={1:dict(rate='best'),3:dict(rate='great'),5:dict(rate='best',big=1)}),
  dict(at=(32,0,-.1),fen=RA,moves='1.h4',pin=[],lose=False)],
 props=[('tag','a7','THE PAWN',(0,1),(1,0)),('tag','a8','ME',(4,1),(6,'end')),('path!','a1','a7',(7,5),(8,0)),('path','a1','a3',(10,3),(11,0)),('path','a1','a4',(12,0),(13,0)),('path','a1','a5',(14,0,.3),(15,'end')),('tag!','a6','STUCK',(16,1),(18,'end')),
  ('path','a1','a5',(20,2),(22,'end')),('path!','a3','a1',(26,0),(27,'end')),('path!','a7','a3',(30,'end'),(31,3)),('tag!','a8','DOORSTOP',(33,2),(33,'end'))],
 bar=[(0,.7,'WHERE DO I STAND?'),((7,6,.2),.5,'USELESS'),((10,0),.9,'BEHIND HIM'),((25,0),.9,'CHASE IT'),((31,3,.2),.98,'GOT IT'),((32,0),.7,'IN THE WAY')],
 mus=[(0,(3,0),'soft'),((3,0),(10,0),'calm'),((10,0),(16,0),'build'),((16,0),(19,0),'bright'),((19,0),(25,0),'drop'),((25,0),(32,0),'build'),((32,0),99,'soft')],memes=[((9,'end',-.02),'boom')])
