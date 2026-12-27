"""Pins for the third set of lessons. Same format as lessons.py."""
from teach_fen import fen
C='calm'
Q1='r1bq1rk1/pp2bppp/2p5/7Q/3PP3/1B6/PP3PPP/RNB2RK1 w - - 0 1';Q2='r1bq1rk1/pp2bppp/2p2n2/8/3PP3/1B6/PP3PPP/RNBQ1RK1 w - - 0 1';Q3='r1bq1rk1/1p2bppp/p1p2n2/8/3PP3/3Q4/PPB2PPP/RNB2RK1 b - - 0 1'
K1='r4rk1/1pq2ppp/p1n5/8/N7/3P4/PPP3PP/R2Q1RK1 b - - 0 1';K2='r5k1/5ppp/8/8/8/3R2N1/5PPP/6K1 b - - 0 1';K3='6k1/5ppp/8/8/5n2/8/5PPP/6K1 b - - 0 1'
P1='4k3/3p4/8/4P3/8/8/8/4K3 b - - 0 1';P3='4k3/3p2pp/8/4P3/8/8/5PPP/4R1K1 b - - 0 1'
N1='4k3/pp3ppp/2n5/8/3P4/8/PP3PPP/4KB2 w - - 0 1'
R1='r5k1/ppp2ppp/8/8/8/8/PPP2PPP/R5K1 w - - 0 1';R2='5rk1/1R1R2pp/8/8/8/8/5PPP/6K1 w - - 0 1'
LS={}
# CONCEPT: how to start any game: middle, pieces, king
LS['bishop3']=dict(char='bishop',side='w',sig=[(16,0)],tag={0:'close',44:'close'},rage=[31,35],mood={31:.4,35:.7,28:.3},
 gap={1:.45,2:.2,3:.12,4:.12,5:.12,6:.5,9:.45,11:.4,14:.45,17:.4,18:.5,19:.1,20:.12,22:.5,24:.6,26:.35,27:.35,28:.45,29:.3,30:.3,31:.45,32:.3,33:.3,34:.55,35:.6,36:.5,37:.15,40:.5,41:.12,42:.12,43:.55},
 segs=[dict(at=0,fen=fen(''),moves='1.e4 e5 2.Nf3 Nc6 3.Bc4 Bc5 4.O-O Nf6',pin=[(8,1),(9,1),(12,0),(14,1),(15,0),(18,1),(21,0),(24,1)],notes={5:dict(rate='best'),7:dict(rate='best')}),
  dict(at=(25,0,-.1),fen=fen(''),moves='1.e4 e5 2.h3 Nf6 3.Qf3 Nc6 4.Qb3 Nd4 5.Qc3 Bb4 6.Qxb4 Nxc2+ 7.Kd1 Nxb4',pin=[(26,0),(26,'end',.02),(27,2),(27,'end',.04),(28,4),(29,1),(30,1),(31,1),(32,1),(33,2),(34,1),(34,'end',.12),(35,1),(35,3)],key=[13],notes={7:dict(rate='mistake'),9:dict(rate='blunder'),10:dict(rate='brilliant',big=1),13:dict(big=1)}),
  dict(at=(37,0,-.1),fen=fen('e4 e5 h3 Nf6 Qf3 Nc6'),moves='4.Nc3',pin=[(40,0,.1)],notes={1:dict(rate='best')})],
 props=[('spot','e4 d4 e5 d5',(3,0),(3,'end',.3)),('path','c4','f7',(16,1),(17,'end')),('path','f3','e5',(13,1),(14,0)),('tag','g1','SAFE',(22,0),(22,'end')),('tag','f1','AWAKE',(22,5),(23,'end')),
  ('path!','d4','b3',(31,0),(31,'end')),('path!','b4','c3',(33,1),(33,'end')),('tag','f3','AWAKE: 1',(38,0),(39,'end')),('tag!','c6','HIS: 2',(38,2),(39,'end'))],
 bar=[(0,.52,'HOW TO START'),((8,1),.54,'THE MIDDLE'),((12,0),.55,'THE PIECES'),((21,0),.56,'THE KING'),((25,0),.5,'THE WRONG WAY'),((31,1),.3,'FREE MOVE'),((35,1),.03,'QUEEN GONE'),((37,0),.4,'COUNT THEM')],
 mus=[(0,(2,0),'drop'),((2,0),(12,0),'calm'),((12,0),(23,0),'bright'),((25,0),(32,0),'build'),((32,0),(36,0),'drop'),((36,0),(41,0),'soft'),((41,0),99,'bright')],memes=[((35,'end',-.02),'boom')])
# CONCEPT: the queen needs a helper: queen and bishop on h7
LS['queen3']=dict(char='queen',side='w',sig=[(24,0,-.1)],tag={1:'close',35:'close'},rage=[6,24],mood={6:.4,24:.3},
 gap={0:.15,1:.55,2:.2,4:.35,5:.2,6:.6,8:.5,9:.15,10:.12,11:.12,12:.6,13:.3,14:.2,15:.15,16:.6,17:.15,19:.5,21:.5,22:.15,23:.5,24:.8,25:.2,27:.35,29:.6,30:.25,31:.6,32:.2,33:.7,34:.2},
 segs=[dict(at=0,fen=Q1,moves='1.Qxh7+ Kxh7',pin=[(3,2),(5,2)],notes={1:dict(rate='blunder',big=1)}),
  dict(at=(7,0,-.1),fen=Q2,moves='1.Bc2 a6 2.Qd3 b5 3.e5 Nd5 4.Qxh7#',pin=[(14,0),(14,'end',.02),(15,1),(16,0,.1),(20,1),(22,1),(24,0)],key=[7],notes={5:dict(rate='great'),6:dict(rate='blunder'),7:dict(big=1)}),
  dict(at=(25,0,-.1),fen=Q3,moves='1...g6 2.Bh6',pin=[(26,1),(29,1)],notes={1:dict(rate='best'),2:dict(rate='best')}),
  dict(at=(30,0,-.1),fen=Q3,moves='1...g6',pin=[],lose=False)],
 props=[('tag!','h7','ALONE',(4,0),(4,'end')),('tag','d1','ME',(10,0),(12,'end')),('tag','b3','A HELPER',(11,0),(12,'end')),('spot','h7',(12,1),(12,'end',.2)),('path','d3','h7',(16,0),(17,'end')),('path!','f6','h7',(18,1),(19,0)),('tag!','e4','IN THE WAY',(19,1),(20,0)),
  ('path!','e5','f6',(21,3),(22,0)),('path','d3','h7',(23,0),(24,0)),('x!','f6 h6',(28,2),(29,0)),('path!','f6','h7',(31,0),(31,'end')),('tag!','f6','GUARD',(31,3),(31,'end')),('path','c2','d3',(33,0),(34,'end'))],
 bar=[(0,.6,'WATCH'),((5,2),.03,'QUEEN GONE'),((7,0),.6,'TRY AGAIN'),((13,0),.7,'LINE UP'),((20,1,.2),.85,'ONE PUSH'),((22,1,.2),.97,'NO GUARD'),((24,0,.2),1,'CHECKMATE'),((25,0),.7,'HIS BEST'),((30,0),.7,'CHECK FIRST')],
 mus=[(0,(2,0),'soft'),((2,0),(7,0),'build'),((7,0),(13,0),'calm'),((13,0),(24,0),'build'),((24,0),(30,0,-.1),'drop'),((30,0),99,'soft')],memes=[((6,'end',-.02),'boom')])
# RULES: three ways out of check, and the order to look
LS['king3']=dict(char='king',side='w',sig=[(17,0)],tag={0:'close',15:'close',48:'close'},rage=[0,1,15,16,18,19,29,47,48],mood={0:.9,1:.6,2:.7,15:1,16:.8,17:.7,18:.8,19:.9,29:.8,46:.2,47:.7,48:.6},
 gap={0:.15,2:.5,3:.2,5:.25,8:.4,9:.55,10:.12,11:.3,13:.12,14:.6,15:.1,16:.15,17:.5,18:.15,19:.6,20:.1,21:.6,22:.12,24:.55,25:.12,26:.3,27:.3,28:.12,29:.6,30:.2,33:.6,34:.15,35:.45,36:.12,39:.55,40:.15,41:.15,42:.2,43:.6,45:.55,46:.15,47:.35},
 segs=[dict(at=0,fen=K1,moves='1...Qb6+ 2.Kh1',pin=[(11,1),(13,1)],notes={2:dict(rate='blunder',big=1)}),
  dict(at=(15,'end',.02),fen=K1,moves='1...Qb6+ 2.Nxb6',pin=[(16,0),(17,4)],key=[2],notes={2:dict(rate='best',big=1)}),
  dict(at=(22,0,-.1),fen=K2,moves='1...Ra1+ 2.Rd1 Rxd1+',pin=[(26,1),(27,1),(28,1)],notes={2:dict(rate='blunder')}),
  dict(at=(30,0,-.1),fen=K2,moves='1...Ra1+ 2.Nf1',pin=[(30,0,.1),(31,2)],notes={2:dict(rate='best',big=1)}),
  dict(at=(34,0,-.1),fen=K3,moves='1...Ne2+ 2.Kf1',pin=[(34,3),(39,4)],notes={2:dict(rate='best')})],
 props=[('path!','b6','g1',(11,3),(12,'end')),('path','a4','b6',(17,0),(17,3)),('tag','b6','FREE QUEEN',(18,0),(19,'end')),('path!','a1','g1',(26,3),(27,0)),('tag','f1','PROTECTED',(32,0),(33,'end')),('path','g1','f1',(32,1),(33,'end')),
  ('path!','e2','g1',(36,0),(38,'end')),('tag!','e2','HE JUMPS',(37,0),(38,'end'))],
 bar=[(0,.55,'CHECK!'),((11,1),.55,'WHAT NOW?'),((17,4),.98,'FREE QUEEN'),((22,0),.7,'BLOCK IT'),((28,1),.2,'NOT PROTECTED'),((31,2),.8,'PROTECTED'),((34,0),.3,'RUN')],
 mus=[(0,(3,0),'drop'),((3,0),(10,0),'calm'),((10,0),(15,0),'build'),((15,0),(20,0),'drop'),((20,0),(25,0),'bright'),((25,0),(34,0),'build'),((34,0),(40,0),'calm'),((40,0),99,'drop')],memes=[((29,'end',-.02),'boom')])
# RULE: en passant, when you can, when you can't, and why you want it
LS['pawn3']=dict(char='pawn',side='w',sig=[(12,0)],tag={11:'close',30:'close',44:'close'},rage=[0,9,10,11,25,27,30,41,43,44],mood={0:.6,5:.4,9:.8,10:.9,11:1,12:.6,19:.2,23:.5,25:1,27:.9,29:.4,30:1,35:.7,39:.9,41:.8,43:.8,44:1},
 gap={0:.15,2:.6,3:.15,5:.55,7:.55,8:.15,9:.25,10:.5,11:.3,12:.2,13:.6,14:.2,16:.6,17:.2,18:.12,19:.5,20:.12,21:.5,22:.12,23:.15,25:.55,26:.12,27:.7,28:.15,29:.35,30:.8,31:.15,32:.3,33:.3,34:.3,35:.55,36:.3,37:.3,38:.3,39:.7,41:.6,42:.15,43:.15},
 segs=[dict(at=0,fen=P1,moves='1...d5 2.exd6',pin=[(9,2),(12,1)],key=[2],notes={2:dict(rate='brilliant',big=1)}),
  dict(at=(17,0,-.1),fen=P1,moves='1...d5 2.exd6',pin=[(21,1),(23,2)],key=[2],notes={2:dict(rate='best',big=1)}),
  dict(at=(26,0,-.1),fen=P1,moves='1...d5 2.Kd2 Ke7',pin=[(26,0,.05),(26,2),(27,0,.2)],notes={2:dict(rate='miss')}),
  dict(at=(31,0,-.1),fen=P3,moves='1...d5 2.exd6+ Kf7 3.d7 Kf6 4.d8=Q+',pin=[(33,1),(34,1),(36,1),(37,1),(38,2),(39,1)],key=[2],notes={2:dict(rate='brilliant',big=1),6:dict(big=1)})],
 props=[('tag','e5','ME',(3,0),(5,'end')),('tag!','d7','STILL IN BED',(5,0),(7,'end')),('path!','e5','d6',(6,4),(7,'end')),('path','d7','d5',(10,1),(11,0)),('tag','e5','FIFTH ROW',(19,0),(20,0)),('path','a5','h5',(19,3),(20,0)),('tag!','d5','NEXT TO ME',(21,5),(22,0)),
  ('x!','d6',(26,5),(30,'end')),('tag!','d5','TOO LATE',(27,0),(30,'end')),('path','e1','e8',(32,1),(32,'end')),('path!','e1','e8',(35,0),(36,0)),('tag','d8','QUEEN',(39,1,.2),(40,2))],
 bar=[(0,.5,'CHEATING?'),((9,2),.4,'HE JUMPS'),((12,1,.2),.8,'EN PASSANT'),((17,0),.5,'THREE RULES'),((26,0),.5,'TOO LATE'),((31,0),.6,'WATCH THIS'),((34,1,.2),.9,'CHECK'),((39,1,.2),1,'QUEEN')],
 mus=[(0,(3,0),'drop'),((3,0),(9,0),'build'),((9,0),(14,0),'drop'),((14,0),(17,0),'soft'),((17,0),(26,0),'calm'),((26,0),(31,0,-.1),'build'),((31,0),(40,0),'drop'),((40,0),99,'bright')],memes=[((30,'end',-.02),'boom')])
# CONCEPT: the pin, the real one and the fake one
FK='e4 e5 d3 Nf6 g3 Bc5'
LS['knight3']=dict(char='knight',side='w',sig=[(4,2)],tag={1:'close',30:'close',39:'close'},rage=[7,23,30],mood={7:.4,15:.4,23:.6,28:.5,30:.6},
 gap={1:.6,2:.15,3:.5,4:.55,6:.15,7:.55,8:.15,10:.6,11:.2,13:.5,14:.15,15:.7,16:.15,17:.55,18:.2,20:.55,21:.15,22:.25,23:.55,24:.25,25:.2,26:.35,27:.35,28:.7,29:.15,30:.8,31:.15,32:.12,33:.3,34:.12,35:.6,36:.2,37:.2,38:.6},
 segs=[dict(at=0,fen=N1,moves='1.Bb5 h6 2.d5 a6 3.dxc6 bxc6 4.Bxc6+',pin=[(4,2),(6,0),(11,2),(13,1),(14,1),(15,2),(16,0,-.1)],key=[5],notes={1:dict(rate='great',big=1),5:dict(rate='best',big=1)}),
  dict(at=(17,0,-.05),fen=fen(FK),moves='4.Bg5 Nc6 5.a3 Nxe4 6.Bxd8 Bxf2+ 7.Ke2 Nd4#',pin=[(17,2),(19,0),(22,1),(23,2),(24,1),(26,0),(27,1),(28,0)],key=[8],lose=True,notes={3:dict(rate='mistake'),4:dict(rate='brilliant',big=1),5:dict(rate='blunder'),8:dict(big=1)}),
  dict(at=(31,0,-.1),fen=fen(FK+' Bg5 Nc6'),moves='5.Bxf6 Qxf6',pin=[(39,0,.2),(39,'end',-.05)],notes={})],
 props=[('tag','c6','THIS GUY',(2,1),(3,0)),('tag!','e8','HIS KING',(3,0),(3,'end')),('path!','b5','e8',(4,6),(7,'end')),('tag!','c6','FROZEN',(5,1),(7,'end')),('path!','d5','c6',(12,0),(13,'end')),('path','g5','d8',(18,0),(20,'end')),('tag!','d8','QUEEN',(18,4),(20,'end')),
  ('path','g5','d8',(32,0),(38,'end')),('tag','f6','MIGHT JUMP',(35,0),(36,0)),('tag','d8','SAME LINE',(37,0),(38,'end'))],
 bar=[(0,.7,'WATCH'),((4,2,.2),.75,'PINNED'),((14,1,.2),.95,'FREE KNIGHT'),((17,0),.45,'A FAKE PIN'),((23,2,.2),.3,'HE JUMPS'),((28,0,.2),0,'CHECKMATE'),((31,0),.45,'ASK FIRST')],
 mus=[(0,(2,0),'drop'),((2,0),(8,0),'calm'),((8,0),(14,0),'build'),((14,0),(16,0),'drop'),((16,0),(23,0),'soft'),((23,0),(29,0),'drop'),((29,0),(36,0),'calm'),((36,0),99,'bright')],memes=[((30,'end',-.02),'boom')])
# CONCEPT: open file, then the seventh row
LS['rook3']=dict(char='rook',side='w',sig=[(8,0)],tag={0:'close',11:'close',37:'close'},rage=[11,27],mood={1:.3,11:.5,13:.4,27:.5,29:.4},
 gap={0:.25,1:.6,2:.15,3:.6,4:.3,6:.5,7:.2,8:.6,9:.2,11:.7,13:.6,14:.2,15:.4,16:.6,17:.15,19:.7,20:.2,21:.4,22:.15,23:.7,24:.6,25:.25,26:.3,27:.3,28:.3,29:.15,30:.9,32:.7,33:.15,34:.15,35:.8,36:.25},
 segs=[dict(at=0,fen=R1,moves='1.Rd1 h6 2.Rd7 b6 3.Rxc7 a5 4.Rb7 a4 5.Rxb6',pin=[(6,1),(6,'end',.05),(8,0),(9,0,-.05),(15,0),(15,'end',.05),(16,2),(16,'end',.05),(17,0,.1)],notes={1:dict(rate='best'),3:dict(rate='great',big=1),5:dict(rate='best')}),
  dict(at=(20,0,-.1),fen=R1.replace(' w ',' b '),moves='1...Rd8',pin=[(21,1)],notes={1:dict(rate='best')}),
  dict(at=(24,0,-.1),fen=R2,moves='1.Rxg7+ Kh8 2.Rxh7+ Kg8 3.Rbg7#',pin=[(25,0),(26,1),(27,0),(28,1),(29,5)],key=[5],notes={5:dict(big=1)}),
  dict(at=(31,0,-.1),fen=R1,moves='1.Rd1',pin=[(33,0)],notes={})],
 props=[('tag','a1','ME',(0,0),(1,'end')),('path','d1','d8',(4,1),(5,'end')),('tag','d4','OPEN FILE',(5,1),(5,'end')),('path','d1','d7',(7,0),(8,0)),('path!','d7','c7',(12,0),(14,0)),('path!','d7','b7',(13,0),(14,0)),('tag!','g8','STUCK',(18,0),(19,'end')),('path','a7','h7',(19,0),(19,'end')),
  ('path!','d8','d1',(21,2),(22,0)),('path','a7','h7',(24,3),(24,'end')),('tag!','a1','ASLEEP',(32,0),(32,'end')),('path','d1','d7',(34,0),(35,'end'))],
 bar=[(0,.52,'WHERE DO I GO?'),((6,1),.56,'OPEN FILE'),((8,0,.3),.65,'SEVENTH ROW'),((15,0,.2),.8,'EATING'),((20,0),.5,'HIS BEST'),((24,0),.98,'TWO ROOKS'),((29,5,.2),1,'CHECKMATE'),((31,0),.52,'WAKE HIM UP')],
 mus=[(0,(2,0),'soft'),((2,0),(9,0),'calm'),((9,0),(17,0),'drop'),((17,0),(24,0),'calm'),((24,0),(25,0),'build'),((25,0),(31,0),'drop'),((31,0),99,'soft')],memes=[((30,'end',-.02),'boom')])
