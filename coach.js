// "Coach" episodes: calm -> blunder -> meltdown -> rewind -> right move
let CS,GT=0,SA,SB,now=null;
const clearAll=()=>{for(const a of[P,M,HIT,K,CR,CAP,CALL])a.length=0;MATE=null;SH={}};
const save=()=>({a:[P,M,HIT,K,CR,CAP,CALL].map(x=>x.slice()),MATE,SPEC});
function load(s){if(now===s)return;now=s;clearAll();[P,M,HIT,K,CR,CAP,CALL].forEach((x,i)=>x.push(...s.a[i]));MATE=s.MATE;SPEC=s.SPEC;END=1e3}
const line=()=>{const L=CS.lines;let i=0;while(i<L.length-1&&GT>=L[i+1][0])i++;return L[i]};
const angerAt=t=>{const L=CS.lines;let v=L[0][2];for(const l of L)if(t>=l[0])v=mix(v,l[2],ease((t-l[0])/.25));return v};
const per=l=>{const n=l[1].split(' ').length,i=CS.lines.indexOf(l),e=i<CS.lines.length-1?CS.lines[i+1][0]:CS.t.stop;return Math.min(.2-.07*l[2],(e-l[0])*.62/n)};
// one character, one position, moves pinned to the words. key: moves that get the zoom
function setupScene(c){CS=c;MIR=c.side=='b'?-1:1;CY=.632;TEXT=coachText;const G=c.segs||[c],out={hits:[],mate:[],rates:[],cut:[]};window.SEG=[];
 G.forEach((s,k)=>{clearAll();const n={};s.T.forEach((t,i)=>n[i+1]=Object.assign({t},(s.notes||{})[i+1]||{}));build({fen:s.fen,hero:'e1',hook:[],kicker:'',title:'',hud:'',moves:s.moves||'',notes:n,side:'w'});
  const t0=k?s.t0:0,t1=G[k+1]?G[k+1].t0:c.t.stop+1;K.length=0;const WD=[0,.1*SG,16.6,0,.7];K.push([t0-1,...WD]);if(!k)K.push([0,0,.1*SG,17.2,0,.67],[.9,...WD]);
  for(const i of s.key||[]){const m=M[i-1],T=m[0],mt=m.mate&&!s.lose,[x,y]=sq(m.mate?m.K:m.to),q=(x>0?1:-1)*SG,h=Math.min(mt?1.9:1.15,t1-T-.1),B=K[K.length-1][0];K.push([Math.max(T-.5,B+.02),...WD],[Math.max(T-.08,B+.04),x*.55,y*.55,mt?10.2:10.9,q*.08,mt?.54:.60],[T+h,x*.62,y*.62,mt?9:10.5,q*(mt?.17:.1),mt?.46:.59]);if(T+h+.45<t1)K.push([T+h+.45,...WD])}
  K.push([Math.max(t1,K[K.length-1][0]+1),...(K[K.length-1][0]>t1-.3?K[K.length-1].slice(1):WD)]);if(MATE){MATE.lose=!!s.lose;MATE.m.D=.6;const pp=MATE.m.p.path;pp[pp.length-1][2]=.6;if(!s.lose){out.mate.push(MATE.t);MATE.m.rate='mate';MATE.m.hold=1.6}else{const X=MATE.t+.42;MATE.m.lvl=1;MATE.m.rate=null;CR.push([X,crackSet(41,MATE.k,9),1.1]);HIT.push([X,1.35,MATE.k,2]);MATE.boom=Object.assign([X,null,MATE.k],{to:MATE.k,lvl:2,t:'k',c:MATE.m.p.c=='w'?'b':'w',vt:'x',boom:1,D:.01,hold:2})}}
  for(const x of CR)x[2]=Math.min(x[2],1.1);out.hits.push(...HIT.map(h=>[h[0],h[1],h[3],0]));out.rates.push(...M.map(m=>[m[0],m.rate]));if(k)out.cut.push([t0-.12,t0+.16]);SEG.push([t0,save()])});
 SA=SEG[0][1];now=null;return{END:c.t.stop,moves:out.rates.length,rates:out.rates,hits:out.hits,fx:{fuse:[],fly:[],ding:[],mate:out.mate,pops:c.lines.filter(l=>l[4]=='you').map(l=>l[0]),hz:150,blips:[],mute:c.mute||[],rewind:out.cut}}}
function setupCoach(c){CS=c;CY=.632;TEXT=coachText;const W0=c.t.wrong;
 build({fen:c.fen,hero:'e5',hook:[],kicker:'',title:'',hud:'',moves:c.wrong,notes:{1:{big:1,t:W0[0]},2:{big:1,t:W0[1]}}});
 MATE.lose=true;{const m=MATE.m,X=MATE.t+1.4;m.lvl=1;m.D=.62;m.p.path[m.p.path.length-1][2]=.62;HIT[1][1]=.18;HIT[1][3]=1;for(let i=CR.length;i--;)if(CR[i][0]>=MATE.t)CR.splice(i,1);CR.push([X,crackSet(41,MATE.k,9),1.1]);HIT.push([X,1.35,MATE.k,2]);MATE.boom=Object.assign([X,null,MATE.k],{to:MATE.k,lvl:2,t:'k',c:m.p.c=='w'?'b':'w',vt:'x',boom:1,D:.01,hold:2})}K.length=0;{const a=W0[0],b=W0[1];const WD=[0,.1,16.6,0,.7];K.push([0,0,.1,17.4,0,.66],[1,...WD],[a-.55,...WD],[a-.12,-1.9,.95,11,-.08,.62],[a+1.1,-1.95,.95,10.6,-.10,.62],[a+1.55,...WD],[b+.62,...WD],[b+1.02,1.6,-1.9,10.6,.08,.56],[b+1.5,1.65,-1.9,10.3,.09,.56],[b+1.95,...WD],[c.t.end,...WD]);}M[0].D=.85;M[0].p.path[M[0].p.path.length-1][2]=.85;M[0].rate='blunder';M[0].hold=2.6;M[M.length-1].rate=null;for(const x of CR)x[2]=Math.min(x[2],1.2);SA=save();
 clearAll();build({fen:c.fen,hero:'e5',hook:[],kicker:'',title:'',hud:'',moves:c.right,notes:{1:{big:1,t:c.t.right}}});
 K.length=0;const WD=[0,.1,16.6,0,.7];K.push([0,...WD],[c.t.right-.5,...WD],[c.t.right-.08,1.0,2.1,10.4,.08,.54],[c.t.right+.75,1.4,2.3,9.2,.15,.47],[c.t.right+1.7,1.5,2.3,8.9,.18,.45],[c.t.right+2.15,...WD],[c.t.stop-c.t.end-c.t.rewind,...WD]);M[0].D=.7;M[0].p.path[M[0].p.path.length-1][2]=.7;M[0].rate='mate';M[0].hold=1.35;for(const x of CR)x[2]=Math.min(x[2],1);SB=save();now=null;
 const b0=c.t.end+c.t.rewind,bl=[];for(const l of c.lines)if(l[4]!='you')l[1].split(' ').forEach((w,i)=>{if(/\w/.test(w))for(let k=0;k<Math.min(2,Math.ceil(w.length/5));k++)bl.push([lineT(l)[i][0]+k*.08,l[4]=='you'?-.22:l[2]])});
 return{END:c.t.stop,moves:3,hits:[...SA.a[2].map((h,i)=>[h[0],h[1],h[3],i!=1?1:0]),...SB.a[2].map(h=>[h[0]+b0,h[1],2,0])],fx:{fuse:[[W0[1]+.1,W0[1]+1.4]],fly:[W0[1]+1.45],ding:[W0[1]+2.38],mate:[b0+c.t.right],pops:c.lines.filter(l=>l[4]=='you').map(l=>l[0]),hz:CS.hz||150,blips:bl,mute:(c.mute||[[W0[0]+.02,W0[1]-.45]]).concat([[c.t.end,b0+c.t.right-.05]]),rewind:[[c.t.end,b0]]}}}
function seek(T){GT=T;if(CS.type=='scene'){let i=SEG.length-1;while(i&&T<SEG[i][0])i--;SA=SEG[i][1];load(SA);return T}const e=CS.t.end,b=e+CS.t.rewind;if(T<e){load(SA);return T}if(T<b){load(SA);return mix(e,CS.t.wrong[0]-1.15,ease((T-e)/CS.t.rewind))}load(SB);return T-b}
const rewinding=()=>GT>=CS.t.end&&GT<CS.t.end+CS.t.rewind;
function rr(x,y,w,h,r){g.beginPath();g.roundRect(x,y,w,h,r)}
// original character: a living black king
function portrait(X,Y,S,a,talk){const j=a>.6?(a-.6)*9:0;g.save();rr(X,Y,S,S,34);g.fillStyle='#101010';g.fill();g.clip();
 const bg=g.createRadialGradient(X+S/2,Y+S*.5,10,X+S/2,Y+S*.5,S*.75);bg.addColorStop(0,`rgb(${110+90*a},${110+90*a},${110+90*a})`);bg.addColorStop(1,'#141414');g.fillStyle=bg;g.fillRect(X,Y,S,S);
 g.translate(X+S/2+Math.sin(GT*83)*j,Y+S/2+Math.cos(GT*71)*j+Math.sin(GT*2.2)*3);g.scale(S/300,S/300);const sc=1+a*.07;g.scale(sc,sc);g.lineJoin=g.lineCap='round';g.strokeStyle='#050505';g.lineWidth=9;
 const fill=(c,f)=>{f();g.fillStyle=c;g.fill();g.stroke()};
 fill('#3a3a3a',()=>{g.beginPath();g.moveTo(-120,170);g.quadraticCurveTo(-105,98,-52,88);g.lineTo(52,88);g.quadraticCurveTo(105,98,120,170);g.closePath()}); // shoulders
 fill('#8f8f8f',()=>rr(-66,78,132,26,12));
 fill('#4c4c4c',()=>{g.beginPath();g.moveTo(-72,-42);g.quadraticCurveTo(-84,52,-44,84);g.lineTo(44,84);g.quadraticCurveTo(84,52,72,-42);g.closePath()}); // head
 fill('#dcdcdc',()=>{g.beginPath();g.moveTo(-80,-38);g.lineTo(-98,-104);g.lineTo(-50,-76);g.lineTo(0,-116);g.lineTo(50,-76);g.lineTo(98,-104);g.lineTo(80,-38);g.closePath()}); // crown
 fill('#f4f4f4',()=>rr(-8,-146,16,40,4));fill('#f4f4f4',()=>rr(-20,-136,40,14,4));
 const blink=(GT%2.9)<.12&&a<.6?.12:1,eh=mix(15,20,a)*blink;g.save();g.shadowColor='#fff';g.shadowBlur=14+30*a;g.fillStyle='#fff';for(const s of[-1,1]){g.beginPath();g.ellipse(s*32,2,17,eh,0,0,7);g.fill()}g.restore();
 g.fillStyle='#050505';for(const s of[-1,1]){g.beginPath();g.arc(s*32-s*3,4,6.5-2.5*a,0,7);if(blink==1)g.fill()}
 g.lineWidth=13;g.strokeStyle='#070707';for(const s of[-1,1]){g.beginPath();g.moveTo(s*56,mix(-24,-34,a));g.lineTo(s*12,mix(-22,-6,a));g.stroke()} // brows
 const mo=talk*(8+24*a)+3+a*5,mw=26+16*a;g.fillStyle='#050505';g.beginPath();g.ellipse(0,50-a*2,mw,mo,0,0,7);g.fill();if(a>.4&&mo>12){g.fillStyle='#fff';g.fillRect(-mw*.62,50-a*2-mo*.78,mw*1.24,7)}
 if(a>.7){g.strokeStyle='#fff';g.lineWidth=6;for(const s of[-1,1])for(let i=0;i<3;i++){const p=((GT*2.4+i/3)%1);g.globalAlpha=1-p;g.beginPath();g.arc(s*(104+p*26),-60-p*46,5+p*13,0,7);g.stroke()}}
 g.restore();g.save();rr(X,Y,S,S,34);g.lineWidth=6;g.strokeStyle='#fff';g.shadowColor='#fff';g.shadowBlur=10+30*a;g.stroke();g.restore()}
const chn=p=>{const c=CS.char||'pawn';return c=='pawn'?'pawn_'+p:c+'_'+(p=='rage'?'rage':'calm')};
// ---- acting. Each character moves its own way on the words that hit, and has one signature move. The Pawn keeps his own rage.
const beats=()=>{if(CS._b)return CS._b;const o=[];let k=0;for(const l of CS.lines)if(l[4]!='you')lineT(l).forEach((x,i)=>{const w=x[2],hot=/[A-Z]{2}/.test(w)&&w==w.toUpperCase()||/!$/.test(w);if(hot||i==0)o.push([x[0],hot?1:.4,k++%2?1:-1])});return CS._b=o};
const beatAt=t=>{let b=null,v=0;for(const q of beats())if(t>=q[0]){const s=q[1]*Math.exp(-(t-q[0])*2.2);if(!b||s>=v*Math.exp(-(q[0]-b[0])*2.2)||s>v){b=q;v=s}}return b?{d:t-b[0],s:b[1],dir:b[2]}:{d:9,s:0,dir:1}};
const hopU=(d,n)=>d<n?4*(d/n)*(1-d/n):0,SIGT={pawn:1.3,knight:.95,rook:1.5,bishop:2.1,queen:1.05,king:1.75};
function act(){const c=CS.char,o={dx:0,dy:0,tilt:0,sx:1,sy:1,pow:0,dis:0,shake:0};if(!c||CS.type!='scene')return o;const b=beatAt(GT),d=b.d,s=b.s,E=k=>Math.exp(-d*k),t=GT;
 if(c=='pawn'){const r=s>.9?1:0;o.dy=-40*s*hopU(d,.26)-16*r*hopU(d-.26,.16)*(d>.26);o.dx=Math.sin(t*61)*9*r*E(3.2);o.tilt=b.dir*.06*s*E(5)+Math.sin(t*53)*.03*r*E(3.5);o.sy=1+.05*r*E(6);o.shake=r*.75*E(6);o.pow=.4*r*E(4)}
 if(c=='knight'){o.dx=Math.sin(t*2.7)*20+b.dir*26*s*hopU(d,.55);o.tilt=Math.sin(t*2.7+.5)*.032+b.dir*.085*s*E(4.5);o.dy=-42*s*hopU(d,.3)-14*s*hopU(d-.3,.18)*(d>.3)}
 if(c=='rook'){o.tilt=Math.sin(t*1.1)*.012;if(s>.9){o.dy=-44*hopU(d,.24);if(d>.24){const u=d-.24;o.sy=1-.085*Math.exp(-u*10);o.sx=1+.05*Math.exp(-u*10);o.shake=.55*Math.exp(-u*9)}}else o.sy=1-.03*E(9)}
 if(c=='bishop'){o.dy=-13-11*Math.sin(t*1.5)-24*s*E(1.7);o.dx=Math.sin(t*.8)*15;o.tilt=Math.sin(t*.8+1)*.022;o.pow=.45*(s>.9?1:.2)*E(2.4)}
 if(c=='queen'){o.dx=Math.sin(t*.95)*17+b.dir*13*s*E(3);o.tilt=Math.sin(t*.95+.7)*.02+b.dir*.075*s*E(3.2);o.pow=.3*(s>.9?1:0)*E(4)}
 if(c=='king'){o.dx=Math.sin(t*41)*1.8*(1+2*s*E(2))+Math.sin(t*1.9)*8;o.dy=-40*s*hopU(d,.26);o.tilt=.075*s*Math.cos(d*24)*E(5)+Math.sin(t*1.9)*.015;o.sy=1+.03*s*E(8)}
 const q=(CS.sig||[]).find(x=>t>=x&&t<x+SIGT[c]);if(q!=null){const u=t-q;
  if(c=='pawn'){const k=ease(u/.12)*(1-ease((u-1.05)/.2));o.sx=o.sy=1+.2*k;o.dx=Math.sin(t*67)*17*k;o.tilt=Math.sin(t*59)*.05*k;o.dy=-30*hopU(u,.2);o.shake=1.9*k*Math.exp(-u*1.1);o.pow=.9*k}
  if(c=='knight'){o.dx=o.tilt=0;if(u<.14){o.sy=1-.17*ease(u/.14);o.sx=1.08;o.dy=0}else if(u<.46){o.dy=-1250*((u-.14)/.32)**1.4;o.sy=1.14;o.sx=.92}else if(u<.62){o.dy=-1250*(1-((u-.46)/.16)**1.6);o.sy=1.14;o.sx=.92}else{const v=u-.62;o.dy=0;o.sy=1-.2*Math.exp(-v*11)*Math.cos(v*20);o.sx=1+.12*Math.exp(-v*11);o.shake=2.6*Math.exp(-v*7);o.pow=1.3*Math.exp(-v*6)}}
  if(c=='rook'){if(u<.34){o.dy=-86*ease(u/.34);o.tilt=0}else{const v=u-.34;o.dy=-86*Math.max(0,1-v/.07)-26*hopU(v-.3,.2)*(v>.3);o.sy=1-.13*Math.exp(-v*8);o.sx=1+.08*Math.exp(-v*8);o.shake=v>.06?3.4*Math.exp(-(v-.06)*4.2)+(v>.5?1.3*Math.exp(-(v-.5)*7):0):0;o.pow=1.1*Math.exp(-v*4)}}
  if(c=='bishop'){const k=ease(u/.55)*(1-ease((u-1.55)/.5));o.dy=-20-46*k;o.sx=o.sy=1+.07*k;o.pow=1.25*k*(.85+.15*Math.sin(t*17));o.tilt=Math.sin(u*3)*.03*k}
  if(c=='queen'){o.dis=u<.2?1.1*ease(u/.2):u<.55?1.1:1.1*(1-ease((u-.55)/.28));o.pow=u<.55?.8*(u/.55):1.4*Math.exp(-(u-.55)*5);o.dx=u<.35?-60*ease(u/.35):-60*(1-ease((u-.5)/.4))}
  if(c=='king'){const k=ease(u/.13)*(1-ease((u-1.5)/.13));o.dy=250*k-46*hopU(u-1.6,.15)*(u>1.6);o.dx=Math.sin(t*47)*5*k;o.tilt=Math.sin(t*39)*.012*k}}
 return o}
const poseAt=()=>{const l=line(),p=l[3]||'calm';if(CS.char&&CS.type=='scene'&&p=='calm'&&l[4]!='close'){const b=beatAt(GT);if(b.s>.9&&b.d<.62)return['rage',b.d]}return[p,GT-l[0]]};
function giant(){const[po,dt]=poseAt(),l=line(),a=angerAt(GT),im=IM[chn(po)],e=pr(0,4.3,0)||[W/2,830],talk=l[4]!='you'&&lineT(l).some(x=>GT>=x[0]&&GT<x[0]+x[1]&&/\w/.test(x[2]))?Math.abs(Math.sin(GT*15)):0;
 const A=act(),pop=1+(CS.char&&CS.char!='pawn'?.075:.045)*Math.exp(-dt*9)*Math.cos(dt*22),sq=1+talk*(.012+.012*a),j=a>.6?(a-.6)*22:0,x=clamp(e[0],440,620),bx=(x-W/2)/FL,D=cs(0,6.4,-.6)[2],b=pr(-1.1,6.4,-.6),top=452-44*a+Math.sin(GT*1.7)*6,bot=Math.max(b?b[1]:1000,1015),h=(bot-top)*pop;return{im,x:x+Math.sin(GT*83)*j+A.dx,y:bot+A.dy,h:h*sq*A.sy,ww:h*im.width/im.height/Math.sqrt(sq)*A.sx,a,z:D,tilt:Math.sin(GT*1.3)*.02+talk*Math.sin(GT*7)*.02*(.4+a)+A.tilt,act:A,bx:x}}
function world(){const y=Math.sin(GT*.22)*26,s=1.42+GT*.0035,w=W*s,h=w*IM.world.height/W;return{x:-190-y,y:-10-GT*1.2,w,h,mx:-190-y+640*s,my:-10-GT*1.2+340*s,r:142*s}}
function back(){const b=world(),a=angerAt(GT),p=giant();g.globalAlpha=1;g.drawImage(IM.world,b.x,b.y,b.w,b.h);g.fillStyle=`rgba(0,0,0,${.3-.08*a})`;g.fillRect(0,0,W,H);
 g.save();g.globalCompositeOperation='screen';const m=g.createRadialGradient(b.mx,b.my,b.r*.6,b.mx,b.my,b.r*3.2);m.addColorStop(0,`rgba(255,255,255,${.16+.3*a})`);m.addColorStop(1,'#fff0');g.fillStyle=m;g.fillRect(0,0,W,H);g.restore();
 g.save();g.shadowColor='#fff';g.shadowBlur=26+50*a;g.drawImage(p.im,p.x-p.ww/2,p.y-p.h,p.ww,p.h);g.restore();
 const fy=Math.min(p.y,1080),f=g.createLinearGradient(0,fy-230,0,fy+140);f.addColorStop(0,'#0000');f.addColorStop(1,'#0d0d0dee');g.fillStyle=f;g.fillRect(0,fy-230,W,H);
 for(let i=0;i<5;i++){const x=((i*331+GT*(26+i*9))%(W+700))-350,y=fy-30+i*34,r=250+i*30,q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,'#ffffff1c');q.addColorStop(1,'#fff0');g.save();g.translate(0,y*.62);g.scale(1,.38);g.fillStyle=q;g.fillRect(x-r,y-r,2*r,2*r);g.restore()}}
const BM=document.createElement('canvas');BM.width=W;BM.height=H;
function backMask(t){const a=ease((angerAt(GT)-.3)/.6);if(a<=0)return null;const x=BM.getContext('2d'),keep=swap(x);g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.fillStyle='#000';g.fillRect(0,0,W,H);const b=world(),p=giant();
 const m=g.createRadialGradient(b.mx,b.my,b.r*.9,b.mx,b.my,b.r*2.6);m.addColorStop(0,'#fff');m.addColorStop(1,'#fff0');g.globalAlpha=a;g.fillStyle=m;g.fillRect(0,0,W,H);g.globalAlpha=a*.88;g.drawImage(p.w,p.x-p.ww/2,p.y-p.h,p.ww,p.h);g.globalAlpha=1;
 if(poly([[-4.25,-4.25,0],[4.25,-4.25,0],[4.25,4.25,0],[-4.25,4.25,0]])){g.fillStyle='#000';g.fill()}
 for(const q of P){if(t>=q.dead)continue;const o=posOf(q,t),c=cs(o[0],o[1],0);if(c[2]>.7){const S=SP[q.c+q.t];if(!S.k){const k=document.createElement('canvas');k.width=S.s.width;k.height=S.s.height;const y=k.getContext('2d');y.drawImage(S.s,0,0);y.globalCompositeOperation='source-in';y.fillRect(0,0,k.width,k.height);S.k=k}sprite(S.k,o[0],o[1],o[2],HGT[q.t])}}
 swap(keep);return BM}
function you(l){// the player's words: a round text message with a face, sliding in from the right
 const ws=l[1],k=out((GT-l[0])/.18);g.save();g.globalAlpha=k;g.font='800 60px Disp';const tw=g.measureText(ws).width,w=tw+84,h=112,x=872-w-104,y=CS.type=='scene'?868:ws.length>6?772:696;g.translate((1-k)*90,0);
 bx_('player',x,y,w+104,h);g.fillStyle=AC;g.beginPath();g.roundRect(x,y,w,h,56);g.fill();g.beginPath();g.moveTo(x+w-52,y+h-34);g.quadraticCurveTo(x+w-6,y+h-8,x+w+20,y+h+4);g.quadraticCurveTo(x+w-30,y+h+8,x+w-74,y+h-6);g.closePath();g.fill();
 g.fillStyle='#0a0a0a';g.textAlign='left';g.fillText(ws,x+42,y+76);
 const X=x+w+60,Y=y+h-34;g.fillStyle='#0a0a0a';g.strokeStyle='#34e8e2';g.lineWidth=5;g.beginPath();g.arc(X,Y,42,0,7);g.fill();g.stroke();g.fillStyle='#fff';g.textAlign='center';g.font='900 27px Disp';g.fillText('YOU',X,Y+10);g.restore()}
const isClose=()=>line()[4]=='close';
const calmClose=()=>CS.type=='scene'&&angerAt(GT)<.3&&!(MATE&&!MATE.lose&&seek(GT)>MATE.t);
function closeup(m){const l=line(),dt=GT-l[0],im=talkingPawn(l[3]||'rage',l,angerAt(GT)),FM=CS.char&&CS.char!='pawn'?MOUTH[chn(l[3]||'rage')]:0,z=1+.16*Math.exp(-dt*9)+dt*.035,k=dt/per(l),tk=k<l[1].split(' ').length?Math.abs(Math.sin(GT*16)):0,FS=FM?{knight:2.75,bishop:3.35,rook:2.35,queen:3.0,king:3.1}[CS.char]:0,h=(FM?790*FS:1950)*z*(1+tk*.01),w=h*im.width/im.height,x=FM?w/2+W/2-FM[0]*w/im.width+Math.sin(GT*91)*10+(CS.char=='knight'?120:0):W/2+Math.sin(GT*91)*16-w*.02,y=FM?1270-FM[1]*h/790:470;
 g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;if(m){g.fillStyle=calmClose()?'#000':'#fff';g.fillRect(0,0,W,H);return}
 g.fillStyle='#1c1c1c';g.fillRect(0,0,W,H);g.save();g.translate(W/2,1000);g.rotate(GT*.25);for(let i=0;i<26;i++){g.rotate(Math.PI*2/26);g.fillStyle=i%2?'#4a4a4a':'#262626';g.beginPath();g.moveTo(0,0);g.lineTo(1700,-118);g.lineTo(1700,118);g.closePath();g.fill()}g.restore();
 const r=rng(Math.floor(GT*15)+3);g.strokeStyle='#ffffff55';for(let i=0;i<34;i++){const a=r()*6.283,d=620+r()*260;g.lineWidth=3+r()*7;g.beginPath();g.moveTo(W/2+Math.cos(a)*d,1000+Math.sin(a)*d*1.35);g.lineTo(W/2+Math.cos(a)*1700,1000+Math.sin(a)*2300);g.stroke()}
 g.save();g.shadowColor='#fff';g.shadowBlur=60;g.drawImage(im,x-w/2,y+Math.cos(GT*77)*12,w,h);g.restore();g.save();g.globalCompositeOperation='multiply';{const q=g.createLinearGradient(0,500,0,1800);q.addColorStop(0,'#bdbdbd');q.addColorStop(.5,'#c8c8c8');q.addColorStop(1,'#8c8c8c');g.fillStyle=q;g.fillRect(0,0,W,H)}g.restore();if(calmClose()){g.save();g.globalCompositeOperation='color';const q=g.createLinearGradient(0,300,0,1900);q.addColorStop(0,'#5fe9e2');q.addColorStop(1,'#1f8f9c');g.fillStyle=q;g.fillRect(0,0,W,H);g.globalCompositeOperation='multiply';g.fillStyle='#b4d2d6';g.fillRect(0,0,W,H);g.restore()}const v=g.createRadialGradient(W/2,1000,560,W/2,1000,1250);v.addColorStop(0,'#0000');v.addColorStop(1,'#000c');g.fillStyle=v;g.fillRect(0,0,W,H)}
window.SHK=()=>{const a=angerAt(GT),q=act().shake;return q+( a>.7&&line()[4]!='you'?a*(.95*Math.exp(-(GT-line()[0])*5)+.08):0)};
function coachText(t){if(line()[4]=='you'){you(line());return}const l=line(),a=angerAt(GT),ws=l[1].split(' '),p=per(l),k=(GT-l[0])/p,tw=lineT(l),n=tw.filter(x=>GT>=x[0]).length,sh=a>.6?(a-.6)*12:0,B0=392;let bx=60,bw=820;const tx=clamp(giant().bx,300,740),pop=1-.05*Math.exp(-(GT-l[0])*14);
 let fs=l[1].length<22?88:72,R;for(;;fs-=2){g.font=`900 ${fs}px Disp`;R=[[]];let x=0;const sp=g.measureText(' ').width;ws.forEach((w,i)=>{const m=g.measureText(w).width;if(x+m>bw-68&&x){R.push([]);x=0}R[R.length-1].push([w,x,i,m]);x+=m+sp});if((R.length*fs*1.14<172&&R.every(q=>q[q.length-1][1]+q[q.length-1][3]<=bw-64))||fs<34)break}
 const lh=fs*1.14;let nl=0;R.forEach((q,j)=>{const s=tw[q[0][2]][0];nl+=j?ease((GT-s+.12)/.12):1});const S=nl*lh+46,Y=B0-S;bw=clamp(Math.max(...R.map(q=>q[q.length-1][1]+q[q.length-1][3]))+76,230,820);bx=clamp(tx-bw/2,60,880-bw);
 g.save();g.translate(W/2+Math.sin(GT*97)*sh,Y+S/2+Math.cos(GT*89)*sh);g.scale(pop,pop);g.translate(-W/2,-Y-S/2);g.fillStyle='#070707e8';g.strokeStyle=a>.6?'#fff':'#30e4de';g.lineWidth=5;bx_('speech',bx,Y,bw,S);g.beginPath();g.moveTo(bx+34,Y);g.arcTo(bx+bw,Y,bx+bw,Y+S,34);g.arcTo(bx+bw,Y+S,tx+30,Y+S,34);g.lineTo(tx+30,Y+S);g.lineTo(tx-4,Y+S+38);g.lineTo(tx-30,Y+S);g.arcTo(bx,Y+S,bx,Y,34);g.arcTo(bx,Y,bx+bw,Y,34);g.closePath();g.fill();g.stroke();
 const y0=Y+23+lh/2+fs*.35;g.textAlign='left';g.fillStyle='#fff';R.forEach((q,j)=>q.forEach(([w,x,i])=>{if(i<n||l===CS.lines[0]&&GT<.3){const e=l===CS.lines[0]&&GT<.3?1:out((GT-tw[i][0])/.08);g.globalAlpha=e;const hot=w==w.toUpperCase()&&/[A-Z]{2}/.test(w);const kw=/^(checkmate|check|win)\W*$/i.test(w)?'#ffff00':/^(e8|winning|cousins?|queen|bishop|rooks?|knight|pawn|king)\W*$/i.test(w)?AC:0;g.fillStyle=a<.6&&(kw||hot&&now!==SB&&AC)||'#fff';g.shadowBlur=0;g.fillText(w,bx+36+x,y0+j*lh+(1-e)*14)}}));
 g.restore();}
function badge(t,mk){const m=[...M].reverse().find(m=>t>=m[0]+.3);if(!m||now===SA&&m!==M[0])return;const[x,y]=sq(m.to),b=pr(x,y,HGT[m.t]*.95);if(!b)return;const k=out((t-m[0]-.12)/.2),s=FL/b[2]*.2*mix(2,1,k);g.save();g.globalAlpha=k;g.translate(b[0]+s*1.5,b[1]);g.shadowColor='#fff';g.shadowBlur=24;g.fillStyle='#d8d8d8';g.beginPath();g.arc(0,0,s*1.25,0,7);g.fill();g.shadowBlur=0;g.fillStyle=mk?'#fff':'#000';g.textAlign='center';g.font=`900 ${s*1.35}px Disp`;g.fillText(now===SA?'??':'!!',0,s*.48);g.restore()}
const FXC=document.createElement('canvas');FXC.width=W;FXC.height=H;
function rewindFx(isMask){const k=(GT-CS.t.end)/CS.t.rewind,x=FXC.getContext('2d');x.drawImage(cv,0,0);const r=rng(Math.floor(GT*30)*7+1);for(let i=0;i<9;i++){const y=600+r()*1250,h=14+r()*70,d=(r()-.5)*170;g.drawImage(FXC,0,y,W,h,d,y,W,h);if(!isMask){g.fillStyle=`rgba(255,255,255,${.05+r()*.16})`;g.fillRect(0,y,W,3+r()*7)}}
 if(!isMask){g.fillStyle='#0003';for(let y=0;y<H;y+=6)g.fillRect(0,y,W,2);g.fillStyle='#fff';g.shadowColor='#fff';g.shadowBlur=40;g.globalAlpha=(GT*6%1)<.7?1:.35;for(const o of[-110,10]){g.beginPath();g.moveTo(W/2+o,1150);g.lineTo(W/2+o+100,1080);g.lineTo(W/2+o+100,1220);g.closePath();g.fill()}g.globalAlpha=1;g.shadowBlur=0}}
function coachMask(t){mask(t);g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;cam(t);{const b=backMask(t);if(b){g.globalCompositeOperation='lighten';g.drawImage(b,0,0);g.globalCompositeOperation='source-over'}}
 if(now===SA&&MATE&&t>MATE.t){cam(t);const b=pr(...sq(MATE.k),0),a=t-MATE.t;if(b){const R=FL/b[2]*2.5*out(a/.3);g.save();g.translate(b[0],b[1]-FL/b[2]*.4);const q=g.createRadialGradient(0,0,R*.25,0,0,R);q.addColorStop(0,'#fff');q.addColorStop(1,'#fff0');g.fillStyle=q;g.fillRect(-R,-R,2*R,2*R);g.restore();const w=170,c=g.createLinearGradient(b[0]-w,0,b[0]+w,0);c.addColorStop(0,'#fff0');c.addColorStop(.5,'#fff');c.addColorStop(1,'#fff0');g.fillStyle=c;g.fillRect(b[0]-w,0,2*w,b[1])}
  if(a<.38){g.fillStyle=`rgba(255,255,255,${.95*(1-a/.38)})`;g.fillRect(0,0,W,H)}}
 g.drawImage(textLayer(t),0,0);
 if(now===SA&&!rewinding()&&!isClose()&&t>M[0][0]+.12){const m=M[0],[x,y]=sq(m.to),b=pr(x,y,HGT.r*.95);if(b){const s=FL/b[2]*.2;g.fillStyle='#fff';g.beginPath();g.arc(b[0]+s*1.5,b[1],s*1.5*Math.max(1,2-(t-m[0])*4),0,7);g.fill()}}}
{const s0=window.setup;window.setup=s=>s.type=='coach'?setupCoach(s):s.type=='scene'?setupScene(s):(()=>{CY=.50;const r=s0(s);
 // the whole board stays in view. Only a big move leans in, and never far enough to crop it
 if(s.steady!==false){K.length=0;const WD=[0,.1*SG,17.2,0,.8],V=M.filter(m=>m.mate||/brilliant|blunder/.test(m.rate));K.push([0,...WD]);
  V.forEach((m,i)=>{const T=m[0],[x,y]=sq(m.mate?m.K:m.to),[u,w]=sq(m.to),nx=V[i+1]?V[i+1][0]:1e9,hold=m.mate?1.7:1.15,s=(x>0?1:-1)*SG,L=K[K.length-1][0];
   if(T-.5>L)K.push([T-.5,...WD]);K.push([Math.max(L+.05,T-.1),mix(u,x,.4),mix(w,y,.4),m.mate?8.6:9,s*.10,m.mate?.52:.58]);
   if(m.mate)K.push([T+.7,x*.75,y*.75,9.2,s*.16,.48]);K.push([T+hold,x*.75,y*.75,m.mate?8.9:10.6,s*(m.mate?.18:.11),m.mate?.46:.61]);if(T+hold+.95<nx)K.push([T+hold+.45,...WD])});
  for(const z of s.zooms||[]){const[x,y]=sq(z.on),q=(x>0?1:-1)*SG;K.push([z.a-.4,...WD],[z.a,x*.93,y*.93,z.d||6.4,q*.06,.5],[z.b,x*.95,y*.95,(z.d||6.4)*.93,q*.14,.46],[z.b+.5,...WD])}K.sort((p,q)=>p[0]-q[0]);
  const L=K[K.length-1][0];K.push([Math.max(L+.1,r.END),...(L>r.END-.2?K[K.length-1].slice(1):WD)])}
 // bar and props can be pinned to move numbers instead of seconds
 if(s.bar)s.eval=[[2.4,.52,'']].concat(s.bar.map(([n,v,l])=>[M[n-1][0]+(M[n-1].lvl==2?.15:.03),v,l||'']));for(const p of s.props||[])if(p.m){const T=M[p.m-1][0];p.a=T+p.a;p.b=T+p.b;p.m=0}return r})()}
