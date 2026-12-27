"""python3 rateall.py NAME.. : adds honest Stockfish ratings to a lesson's moves that have none yet (good ones for you, all kinds for him). Zooms follow the ratings by themselves (coach.js)."""
import sys,json,re,rate
for n in sys.argv[1:]:
    f=f'games/teach_{n}.json';s=json.load(open(f));me=s.get('side','w')
    if s.get('type')!='scene':continue
    for q in s.get('segs') or [s]:
        mv=re.sub(r'\d+\.+','',q.get('moves') or '').split()
        if not mv:continue
        fen=q.get('fen') or 'rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1';nt=q.setdefault('notes',{});tn=fen.split()[1]
        for i,r in enumerate(rate.rates(fen,mv)):
            who=tn if i%2==0 else 'wb'[tn=='w'];g=(q['T'][i+1] if i+1<len(mv) else 9e9)-q['T'][i];d=nt.setdefault(str(i+1),{})
            if not d.get('rate') and r in(('best','great') if who==me else ('best','great','mistake','blunder')) and g>.75 and not(r=='best' and len(mv)>9 and i<6):d['rate']=dict(blunder='mistake').get(r,r)
            if not d:del nt[str(i+1)]
    json.dump(s,open(f,'w'));print(n,'rated')
