"""python3 cover.py NAME...  -> out/cover_NAME.jpg, the designed first frame of lesson NAME
   python3 cover.py finish NAME -> lesson_NAME.mp4 from out/teach_NAME.mp4 with that cover as its first 3 frames (0.1 s). teach.sh calls this."""
import sys,json,re,base64,subprocess,os,cv2,numpy as np
sys.path.insert(0,os.environ.get('REFS','/home/claude/refs')+'/python-chess');import chess
from playwright.sync_api import sync_playwright
# big words, color, face, moves to play first, squares that glow. *word* is the colored one
C=dict(king=('DEAD IN|*4 MOVES?*','RED','rage',5,'f7'),knight=('FREE|*QUEEN?*','RED','rage',1,'d1'),bishop=("DON'T TAKE|*THIS PAWN*",'RED','rage',0,'c4'),london=('LEARN *ONE*|OPENING','MINT','calm',0,'f4'),
 opera=('HE GAVE UP|*HIS QUEEN*','GOLD','rage',1,'b8'),queen=('MATE IN|*4 MOVES*','GOLD','calm',0,'h8'),rook=('2 ROOKS|*CHECKMATE*','GOLD','rage',None,'d8'),pawn=('YOU MISSED|*CHECKMATE*','RED','rage',0,'e8'))
C.update(pawn2=("CAN HE|*CATCH ME?*",'RED','rage',0,'b4 b8'),knight2=('1 TRICK|*2 PIECES*','MINT','calm',3,'f7'),rook2=('BUILD A|*BRIDGE*','MINT','rage',13,'g4'),bishop2=("THE|*FRIED LIVER*",'MINT','calm',11,'f7'),queen2=("DON'T|*DRAW THIS*",'MINT','rage',None,'a8'),king2=('WHO MOVES|*LOSES*','MINT','rage',0,'e5 e7'))
SEG=dict(knight2=1,rook2=1,bishop2=1,queen2=1,knight=0,queen=1)
bold=lambda q:re.sub(r'[*]([^*]+)[*]',r'<b>\1</b>',q)
def lut(k):
    o=[]
    for q in re.findall(r"[rgb]='([^']+)'",open(k+'.txt').read()):
        P=[tuple(map(float,a.split('/'))) for a in q.split()];o.append(np.interp(np.arange(256)/255,*zip(*P))*255)
    return np.array(o).T
def art(ch,mood,k):
    a=cv2.imread(f'art/{ch}_{mood}.png',-1);g=cv2.cvtColor(a[...,:3],cv2.COLOR_BGR2GRAY);g=cv2.normalize(g.astype(np.float32),None,0,255,cv2.NORM_MINMAX);rgb=lut(k)[np.clip(g*1.05,0,255).astype(np.uint8)]
    o=np.dstack([rgb[...,::-1],a[...,3]]).astype(np.uint8);o=cv2.resize(o,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC);return 'data:image/png;base64,'+base64.b64encode(cv2.imencode('.png',o)[1]).decode()
C.update(bishop3=('DO THIS|*FIRST*','MINT','calm',7,'c4 f7 g1'),queen3=('NEVER GO|*ALONE*','GOLD','calm',None,'h7'),king3=('LOOK|*AGAIN*','RED','rage',1,'b6 a4'),
 pawn3=('IS THIS|*CHEATING?*','RED','rage',1,'d6 d5'),knight3=("HE CAN'T|*MOVE*",'MINT','calm',1,'c6 e8'),rook3=('SEVENTH|*ROW*','MINT','calm',3,'d7 c7'))
SEG.update(queen3=1)
C.update(bishop4=('GOOD|*OR BAD?*','MINT','calm',0,'e2 d4'),queen4=('2 JOBS|*FIRED*','GOLD','calm',None,'e8 d5'),king4=("I CAN'T|*DO THIS*",'RED','rage',0,'f1 a6'),pawn4=('LET ME|*THROUGH!*','RED','rage',0,'b5'),knight4=('BEHIND|*HIM*','MINT','calm',1,'d5 d8'),rook4=('GET|*BEHIND IT*','MINT','calm',1,'a1 a4'))
SEG.update(king4=4,rook4=1)
# one against everyone: the hero small and bright, the other five as dark giants behind him (owner's Pinterest board, 2026-12-28). Only where the lesson is about being outnumbered
VS={'pawn4'}
ALL=['bishop','knight','rook','queen','king','pawn']
def army(me,k,y):
    P=[c for c in ALL if c!=me][:5];o=''
    for c,x,h,z in zip(P,(12,88,27,73,50),(560,560,640,660,720),(1,1,2,2,3)):o+=f"<img class=y style='left:{x}%;top:{1130-h+(0 if z<3 else 0)}px;height:{h}px;z-index:{z}' src='{art(c,'rage',k)}'>"
    return o
def spec(n):
    d=json.load(open(f'games/teach_{n}.json' if os.path.exists(f'games/teach_{n}.json') else f'games/{n}.json'))
    if 'cov' in d:C[n]=tuple(d['cov'][:5]);SEG[n]=d['cov'][5]
    if n in C:
        t,k,m,p,hi=C[n];s=d['segs'][SEG.get(n,0)] if d.get('segs') else d;b=chess.Board(s['fen']);S=re.sub(r'\d+\.+','',s.get('moves','')).split()
        for q in S[:len(S) if p is None else p]:b.push_san(q)
    else:# automatic lesson: the puzzle itself, right after his mistake
        a=json.load(open(f'auto/{n}.json'));F=a['F'];b=chess.Board(F['fen']);b.push_san(re.sub(r'^\d+\.+','',F['moves'].split()[0]));m='rage' if a['char'] in('pawn','king') else 'calm';hi=F['king'] if F['mate'] else F['S'][1]['to']
        won={9:'QUEEN',5:'ROOK'}.get(9 if F['won']>=9 else 5 if F['won']>=5 else 3,'PIECE');k='GOLD' if F['mate'] else 'RED' if a['char']=='pawn' else 'MINT'
        O=[f"MATE IN|*{F['k']} MOVE{'S'*(F['k']>1)}*",'FINISH|*HIM*','CAN YOU|*END IT?*']+(['1 MOVE|*ENDS IT*'] if F['k']==1 else []) if F['mate'] else [f'WIN HIS|*{won}*','WHAT DO|*YOU PLAY?*','1 MOVE|*WINS*','SPOT|*THE TRICK*']
        # the idea itself makes the best title when there is one
        I=dict(fork='1 MOVE|*2 TARGETS*',skewer="WHAT'S|*BEHIND HIM?*",hanging_piece="IT'S|*FREE*",trapped_piece='NOWHERE|*TO GO*',promotion='PAWN TO|*QUEEN*',deflection='DRAG HIM|*AWAY*',attraction='LURE HIM|*IN*',capturing_defender='TAKE THE|*GUARD*',smothered_mate='BOXED|*IN*',back_rank_mate='NO|*ESCAPE*',discovered_attack='THE ONE|*BEHIND IT*',double_check='CHECK|*TWICE*',exposed_king='NO|*COVER*')
        O+=[I[x] for x in F['themes'] if x in I and not(x=='promotion' and not any(q['promo']==5 for q in F['S']))]*2
        import zlib;t=O[zlib.crc32(('b'+n).encode())%len(O)]
    return d,t,k,m,b,hi.split()
# Profile grids cut a cover to 3:4, so only y 240 to 1680 is seen, with a play icon in the top right corner. Everything that matters stays inside, with air around it
TOP=286
FIT="""()=>{const L=[...document.querySelectorAll('.l')];let y=0;L.forEach((e,i)=>{e.style.display='table';e.style.margin='0 auto';e.style.whiteSpace='nowrap';e.style.fontSize='100px';const w=e.getBoundingClientRect().width+17;e.style.fontSize=Math.min(i?212:158,100*(i?930:690)/w)+'px'});return document.querySelector('.t').getBoundingClientRect().bottom}"""
def draw(names):
    with sync_playwright() as p:
        br=p.chromium.launch(**make_CH());g=br.new_page(viewport=dict(width=1080,height=1920))
        for n in names:
            d,t,k,m,b,hi=spec(n);col=dict(RED='#ff2f3f',GOLD='#ffc23d',MINT='#6ff0e6')[k];dk=dict(RED='#2a0008',GOLD='#2a1700',MINT='#02181c')[k];md=dict(RED='#7d0012',GOLD='#8a5200',MINT='#0b5a63')[k]
            T=''.join(f"<div class=l>{bold(q)}</div>" for q in t.split('|'));fs=min(230,int(1000/(max(len(q.replace('*','')) for q in t.split('|'))*.69)))
            G=dict(p='\u265F',n='\u265E',b='\u265D',r='\u265C',q='\u265B',k='\u265A');sq=''
            for i in range(64):
                r,f=divmod(i,8);s=chess.square(f,7-r) if d.get('side','w')=='w' else chess.square(7-f,r);q=b.piece_at(s);h=chess.square_name(s) in hi
                sq+=f"<i class='{'a' if (r+f)%2==0 else 'z'}{' h' if h else ''}'>"+(f"<u class='{'pw' if q.color else 'pb'}{' x' if h else ''}'>{G[q.symbol().lower()]}</u>" if q else '')+'</i>'
            g.set_content(f"""<!doctype html><meta charset=utf8><style>@font-face{{font-family:D;src:url(data:font/ttf;base64,{F64['disp.ttf']});font-weight:100 900}}@font-face{{font-family:P;src:url(data:font/ttf;base64,{F64['pieces.ttf']})}}
*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1920px;overflow:hidden;background:#000;position:relative;font-family:D}}
.r{{position:absolute;inset:-700px;background:repeating-conic-gradient(from 4deg at 50% 49%,{md} 0 7deg,{dk} 7deg 15deg)}}.v{{position:absolute;inset:0;background:radial-gradient(circle at 50% 44%,{col}88 0,{col}22 34%,#0000 55%),linear-gradient(#000c 0,#0000 26%,#0000 62%,#000d 92%)}}
.t{{position:absolute;top:{TOP}px;width:1080px;text-align:center;z-index:5}}.l{{font-weight:900;font-size:{fs}px;line-height:.98;letter-spacing:-.03em;color:#fff;-webkit-text-stroke:.17em #050505;paint-order:stroke fill;filter:drop-shadow(0 12px 0 #000)}}.l b{{color:{col}}}
.q{{position:absolute;inset:0;z-index:1;filter:brightness(.36) saturate(1.3)}}.y{{position:absolute;transform:translateX(-50%)}}.b{{position:absolute;inset:0;z-index:2;background:radial-gradient(ellipse 330px 420px at 50% 52%,#dffffa66 0,#7ff5ea33 45%,#0000 75%)}}.k{{position:absolute;left:0;top:0;width:1080px;height:1268px;overflow:hidden;z-index:2}}.c{{position:absolute;left:50%;transform:translateX(-50%);z-index:4;filter:drop-shadow(0 0 5px #fff) drop-shadow(0 0 42px {col})}}
.w{{position:absolute;left:0;top:1118px;width:1080px;height:560px;perspective:1300px;z-index:3}}.g{{position:absolute;left:90px;top:-150px;width:900px;height:900px;transform:scale(.77) rotateX(54deg);display:grid;grid-template-columns:repeat(8,1fr);border:12px solid #35d6d6;box-shadow:0 0 60px #35d6d6aa,0 26px 0 #127f86;transform-style:preserve-3d}}
i{{transform-style:preserve-3d;position:relative;font-style:normal;height:109.5px}}.a{{background:#b9bec4}}.z{{background:#14171b}}.h{{background:{col};box-shadow:0 0 50px {col},inset 0 0 0 7px #fff;z-index:2}}
u{{position:absolute;left:-30px;bottom:14px;width:calc(100% + 60px);text-align:center;text-decoration:none;font:150px/150px P;transform-origin:50% 100%;transform:rotateX(-46deg);paint-order:stroke fill}}.pw{{color:#fff;-webkit-text-stroke:9px #101418;filter:drop-shadow(0 0 3px #5ff)}}.pb{{color:#0c0e11;-webkit-text-stroke:9px #e9fbff;filter:drop-shadow(0 0 3px #5ff)}}.x{{filter:drop-shadow(0 0 16px {col}) drop-shadow(0 0 34px {col})}}</style>
<div class=r style="{'filter:brightness(.42)' if n in VS else ''}"></div><div class=v></div>{'<div class=q>'+army(d.get('char','pawn'),k,0)+'</div><div class=b></div>' if n in VS else ''}<div class=t>{T}</div><div class=k><img class=c src="{art(d.get('char','pawn'),m,'MINT' if n in VS else k)}"></div><div class=w><div class=g>{sq}</div></div>""")
            g.evaluate('document.fonts.ready');g.wait_for_timeout(200);y=g.evaluate(FIT)-6;(g.evaluate("document.querySelector('.c').style.cssText='top:812px;height:470px'") if n in VS else g.evaluate(f"document.querySelector('.c').style.cssText='top:{y:.0f}px;height:{(1212-y)/H[d.get('char','pawn')]:.0f}px'"));g.wait_for_timeout(200);g.screenshot(path=f'out/cover_{n}.jpg',type='jpeg',quality=95)
        br.close()
def still(n,s):
    """creator videos: our own best frame, darkened, with the hook on top"""
    import make,beat
    q=s['cover'];s=dict(s,_r=(q['t']-.1,q['t']+.1),caps=[],credit='',hud='',env=beat.envelope(s['audio']) if s.get('audio') else None)
    with sync_playwright() as p:
        b,g,i=make.page(p,s);g.evaluate('window.NOPLATE=1');im=g.evaluate(f"frame({q['t']})");b.close()
        b=p.chromium.launch(**make_CH());g=b.new_page(viewport=dict(width=1080,height=1920));T=''.join('<div class=l>'+re.sub(r'[*]([^*]+)[*]',r'<b>\1</b>',w)+'</div>' for w in q['text'].split('|'));fs=min(250,int(1000/(max(len(w.replace('*','')) for w in q['text'].split('|'))*.69)))
        g.set_content(f'''<!doctype html><meta charset=utf8><style>@font-face{{font-family:D;src:url(data:font/ttf;base64,{F64['disp.ttf']});font-weight:100 900}}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:D;background:#000}}
img{{position:absolute;inset:0;width:1080px;height:1920px;transform:scale(1.02);transform-origin:50% 48%;filter:contrast(1.12) saturate(1.25)}}.v{{position:absolute;inset:0;background:linear-gradient(#000e 0,#000a 26%,#0000 46%,#0000 70%,#000d)}}.t{{position:absolute;top:{TOP}px;width:1080px;text-align:center}}
.l{{font-weight:900;font-size:{fs}px;line-height:.98;letter-spacing:-.03em;color:#fff;-webkit-text-stroke:.16em #050505;paint-order:stroke fill;filter:drop-shadow(0 12px 0 #000)}}.l b{{color:#6ff0e6}}.s{{display:inline-block;margin-top:26px;background:#fff;color:#070707;font-weight:900;font-size:44px;padding:10px 26px;border-radius:14px}}</style>
<img src="data:image/jpeg;base64,{im}"><div class=v></div><div class=t>{T}<div class=s>{q['small']}</div></div>''')
        g.evaluate('document.fonts.ready');g.wait_for_timeout(200);g.evaluate(FIT);g.wait_for_timeout(150);g.screenshot(path=f'out/cover_{n}.jpg',type='jpeg',quality=95);b.close()
def finish(n):
    src=f'out/teach_{n}.mp4' if os.path.exists(f'out/teach_{n}.mp4') else f'out/{n}.mp4'
    if not os.path.exists(f'out/cover_{n}.jpg'):draw([n])
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-i',f'out/cover_{n}.jpg','-filter_complex',"[1]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[c];[0][c]overlay=enable='lt(n,3)',format=yuv420p[v]",'-map','[v]','-map','0:a','-c:v','libx264','-crf','23','-preset','veryfast','-maxrate','14M','-bufsize','28M','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',*(['-c:a','copy'] if os.environ.get('STAMP') else ['-c:a','aac','-b:a','256k']),'-movflags','+faststart',f'out/tmp_{n}.mp4'],check=True);os.replace(f'out/tmp_{n}.mp4',f'lesson_{n}.mp4')
def make_CH():return dict(channel="chrome") if sys.platform=="darwin" else {}
H=dict(king=.60,queen=.52,bishop=.68,knight=.60,rook=.64,pawn=.66,coach=.70)
F64={f:base64.b64encode(open(f,'rb').read()).decode() for f in('disp.ttf','pieces.ttf')}
if __name__=='__main__':
    if sys.argv[1]=='finish':finish(sys.argv[2])
    else:
        for n in sys.argv[1:]:
            if os.path.exists(f'games/{n}.json') and 'cover' in (s:=json.load(open(f'games/{n}.json'))):still(n,s)
            else:draw([n])
