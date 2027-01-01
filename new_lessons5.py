"""Pins for the fifth set of lessons. Same format as lessons.py."""
import sf
from teach_fen import fen
ST='rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1'
GK='r1b2rk1/pp1nqppp/2n1p3/2ppP3/3P4/2PB1N2/PP3PPP/R1BQ1RK1 w - - 0 1' # no guard on f6
GN='r1b2rk1/pp2qppp/2n1pn2/2pp4/3P4/2PB1N2/PP3PPP/R1BQ1RK1 w - - 0 1' # the knight guards h7
LS={}
# CONCEPT: the Greek Gift, and when not to give it
LS['bishop5']=dict(char='bishop',side='w',sig=[(18,0)],tag={1:'close',36:'close'},rage=[18,25],mood={18:.6,25:.5},
 gap={0:.15,1:.6,2:.6,3:.15,4:.5,5:.25,6:.55,7:.15,8:.25,9:.6,10:.6,11:.2,12:.6,13:.3,14:.55,15:.15,16:.6,17:.25,18:.9,19:.25,20:.2,21:.65,22:.25,23:.25,24:.65,25:.3,26:.2,27:.6,28:.2,29:.65,30:.2,31:.2,32:.2,33:.4,34:.6,35:.35},
 segs=[dict(at=0,fen=GK,moves='1.Bxh7+ Kxh7 2.Ng5+ Kg8 3.Qh5 Re8 4.Qh7+ Kf8 5.Qh8#',pin=[(3,1),(5,1),(7,3),(9,2),(10,2),(13,2),(15,1),(16,'end',.1),(18,0)],key=[1,9],notes={1:dict(rate='brilliant',big=1),5:dict(rate='best'),9:dict(big=1)}),
  dict(at=(19,0,-.1),fen=GK,moves='1.Bxh7+ Kxh7',pin=[(21,2),(21,'end',.1)],notes={}),
  dict(at=(22,0,-.1),fen=sf.play('Bxh7+ Kxh7 Ng5+',GK).fen(),moves='2...Kg6 3.Qd3+',pin=[(22,4),(23,2)],notes={2:dict(rate='best')}),
  dict(at=(25,0,-.1),fen=GN,moves='1.Bxh7+ Nxh7',pin=[(28,0),(28,'end',.05)],notes={1:dict(rate='blunder',big=1)}),
  dict(at=(30,0,-.1),fen=GK,moves='1.Bxh7+',pin=[(35,5)],notes={1:dict(rate='brilliant')})],
 props=[('path','d3','h7',(0,2),(3,1)),('path!','h5','h7',(11,0),(12,'end')),('x!','e8 e7',(17,0),(17,'end')),('tag','h7','FRONT DOOR',(20,1),(21,2)),('tag!','g6','OUTSIDE',(24,0),(24,'end')),
  ('tag!','f6','THE GUARD',(26,1),(27,'end')),('path!','f6','h7',(27,0),(28,0)),('path','d3','h7',(31,0),(32,0)),('path','f3','g5',(32,0),(33,0)),('path','d1','h5',(33,0),(34,0)),('spot','f6',(34,0),(34,'end'))],
 bar=[(0,.55,'WATCH THIS'),((3,1,.2),.6,'THE GIFT'),((7,3,.2),.75,'ALL IN'),((10,2,.2),.97,'WINNING'),((18,0,.2),1,'CHECKMATE'),((19,0),.6,'WHY IT WORKS'),((22,0),.7,'HIS BEST TRY'),((23,2,.2),.8,'STILL GOOD'),((25,0),.5,'LOOK FIRST'),((28,0,.2),.1,'A DONATION'),((30,0),.6,'THE CHECKLIST')],
 mus=[(0,(3,0),'soft'),((3,0),(10,0),'build'),((10,0),(13,0),'calm'),((13,0),(18,0),'build'),((18,0),(22,0),'drop'),((22,0),(25,0),'bright'),((25,0),(30,0),'soft'),((30,0),(35,0),'bright'),((35,0),99,'drop')],memes=[((29,'end',-.02),'boom')])
# BLUNDER: the fastest checkmate there is, and how to never lose to it
LS['pawn5']=dict(char='pawn',side='w',sig=[(10,0)],tag={1:'close',12:'close',36:'close'},rage=[1,2,8,10,12,17,24,25,32,36],mood={0:.3,1:.8,2:.9,7:.5,8:1,10:1,12:.9,16:.6,17:1,20:.4,23:.5,24:.8,25:.9,31:.5,32:.9,35:.4,36:.9},
 gap={0:.15,1:.12,2:.5,3:.2,4:.45,5:.2,6:.5,7:.25,8:.45,9:.2,10:1.0,11:.2,12:.6,13:.25,14:.6,15:.25,16:.25,17:.65,18:.25,19:.2,20:.6,21:.2,22:.45,23:.2,24:.2,25:.65,26:.25,27:.65,28:.3,29:.3,30:.55,31:.25,32:.9,33:.2,34:.6,35:.3},
 segs=[dict(at=0,fen=ST,moves='1.f3 e5 2.g4 Qh4#',pin=[(4,2),(5,1),(7,3),(9,2)],key=[4],lose=True,notes={3:dict(rate='blunder',big=1),4:dict(big=1)}),
  dict(at=(13,0,-.1),fen=fen('f3 e5 g4'),moves='2...Qh4#',pin=[(13,1)],lose=False,notes={}),
  dict(at=(18,0,-.1),fen=fen('f3 e5'),moves='2.e4 Qh4+ 3.g3 Qe7',pin=[(20,1),(21,2),(23,2),(25,2)],key=[3],notes={3:dict(rate='best',big=1)}),
  dict(at=(26,0,-.1),fen=ST,moves='1.e4 e5',pin=[(27,0),(27,'end',.05)],notes={1:dict(rate='best')}),
  dict(at=(28,0,-.1),fen=fen('e4'),moves='1...f6 2.d4 g5 3.Qh5#',pin=[(29,1),(29,'end',.02),(30,2),(31,1)],key=[4],notes={3:dict(rate='blunder'),4:dict(big=1)}),
  dict(at=(33,0,-.1),fen=ST,moves='1.e4',pin=[],lose=False)],
 props=[('tag','f2','MY BROTHER',(3,0),(4,2)),('tag','g2','ME',(6,0),(7,3)),('path!','h4','e1',(14,0),(15,0)),('spot','f2',(15,0),(16,0)),('spot','g3',(16,0),(17,0)),('tag','g2','HOME',(20,0),(21,0)),
  ('x!','f2',(24,0),(25,0)),('path!','g3','h4',(25,0),(25,2)),('tag','e4','THE MIDDLE',(27,2),(27,'end',.4)),('tag!','f7','HIS DOOR',(28,3),(29,1)),('path','d1','h5',(30,'end',.05),(31,1)),('spot','f2 g2',(34,0),(35,0)),('tag','g2','ME',(35,0),(36,'end'))],
 bar=[(0,.5,'TWO MOVES'),((4,2,.2),.45,'OH NO'),((7,3,.2),0,'NOT THAT ONE'),((9,2,.2),0,'CHECKMATE'),((13,0),0,'WHY IT LOST'),((18,0),.45,'FIX IT'),((24,0),.5,'SAFE'),((26,0),.53,'EVEN BETTER'),((28,0),.6,'YOUR TURN'),((31,1,.2),1,'CHECKMATE'),((33,0),.5,'REMEMBER')],
 mus=[(0,(3,0),'drop'),((3,0),(7,0),'soft'),((7,0),(9,0),'build'),((9,0),(13,0),'drop'),((13,0),(18,0),'calm'),((18,0),(23,0),'build'),((23,0),(26,0),'bright'),((26,0),(31,0),'calm'),((31,0),(35,0),'drop'),((35,0),99,'soft')],memes=[((8,'end',-.02),'boom')])
