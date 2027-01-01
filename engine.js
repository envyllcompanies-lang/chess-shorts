const W=1080,H=1920,cv=document.getElementById('c'),dummy=0;let g=cv.getContext('2d');
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,k)=>a+(b-a)*k,ease=k=>{k=clamp(k);return k*k*(3-2*k)},out=k=>1-Math.pow(1-clamp(k),3);
const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
let MIR=1;const sq=s=>[(s.charCodeAt(0)-97-3.5)*MIR,(+s[1]-4.5)*MIR];
// ---- game, timing and camera all come from the game file
const BX=[],bx_=(n,x,y,w,h)=>{const m=g.getTransform(),P=[[x,y],[x+w,y],[x,y+h],[x+w,y+h]].map(p=>[m.a*p[0]+m.c*p[1]+m.e,m.b*p[0]+m.d*p[1]+m.f]);BX.push([n,Math.min(...P.map(p=>p[0])),Math.min(...P.map(p=>p[1])),Math.max(...P.map(p=>p[0])),Math.max(...P.map(p=>p[1])),g.globalAlpha])};
const HGT={p:.72,n:.90,b:.94,r:.82,q:1.0,k:1.06},WMAX=.80,NM={p:'PAWN',n:'KNIGHT',b:'BISHOP',r:'ROOK',q:'QUEEN',k:'KING'};
const P=[],M=[],HIT=[],K=[],CR=[],CAP=[],CALL=[];let END=0,SPEC,HERO,MATE=null,SG=1;
const last=p=>p.path[p.path.length-1][1];
function build(spec){SPEC=spec;SG=spec.side=='b'?-1:1;const b0=spec.fen?fenBoard(spec.fen):newBoard(),G=parseGame(spec.moves,b0,spec.fen?spec.fen.split(' ')[1]:'w');
 for(const q in b0)P.push({c:b0[q][0],t:b0[q][1],path:[[0,q]],dead:1e9});const on=q=>P.find(p=>p.dead>1e8&&last(p)==q);HERO=on(spec.hero);
 const Q=x=>Math.round(x*4)/4;let T=2.5+Math.max(0,(spec.hook||[]).length-3)*.75;
 (spec.hook||[]).forEach((h,k)=>spec.T||CAP.push([.1+k*.8,h]));
 G.forEach((m,i)=>{const n=(spec.notes||{})[i+1]||{},major=m.vt&&'qr'.includes(m.vt),rate=m.mate?'mate':n.rate||(i<(spec.book||0)?'book':null),big=!!(n.big||m.mate||rate=='brilliant'||rate=='blunder'||!rate&&m.vt=='q'),lvl=big?2:(m.vt||m.check||/great|tricky|mistake/.test(rate))?1:0;m.rate=rate;m.best=n.best;
  if(big)T+=.5;if(n.t!=null)T=n.t;if(spec.T)T=spec.T[i];const caps=n.cap||[auto(m)],hold=big?Math.max(1.75,caps.length*.8+.5):/great|tricky|mistake|miss|inaccuracy/.test(rate)?Math.max(1.5,caps.length*.8+.3):lvl?1:n.cap?1.25:.75;m[0]=spec.T?T:Q(T);m.D=0;m.lvl=lvl;m.flash=!!(m.vt&&(big||major));m.D=big?.6:.32;m.hold=hold;
  const a=on(m.from),v=m.vs?on(m.vs):null;if(v)v.dead=m[0];a.path.push([m[0],m.to,m.D]);if(m.promo)a.pr=[m[0],m.promo];if(m.rook)on(m.rook[0]).path.push([m[0]+.12,m.rook[1],m.D]);m[1]=m.from;m[2]=m.to;m.p=a;m.v=v;M.push(m);
  HIT.push([m[0],m.mate?1.3:lvl==2?(m.vt?1.1:.7):lvl?.5:.22,m.to,lvl]);if(lvl==2||major||rate=='mistake')CR.push([m[0],crackSet(i*7+3,m.mate?m.K:m.to,m.mate?13:9),m.mate?6:2.2]);
  if(!spec.T)caps.forEach((c,k)=>CAP.push([m[0]-(big?.35:.12)+k*(hold/caps.length),c]));const cl=n.call||(m.mate?['MOVE '+Math.ceil((i+1)/2),'CHECKMATE']:null);if(cl)CALL.push([m[0]+.05,spec.T?Math.min(m[0]+2.4,m.mate?spec.stop:(spec.T[i+1]??spec.stop)-(m.lvl==2?.05:.05)):m[0]+hold-.05,...cl]);
  if(m.mate&&spec.T){MATE={t:m[0],k:m.K,esc:m.esc,lose:!!spec.lose,m}}else if(m.mate){MATE={t:m[0],k:m.K,esc:m.esc,lose:!!spec.lose,m};END=Math.ceil(m[0]+hold+1.5);CALL[CALL.length-1][1]=END}T=m[0]+hold});
 if(spec.T){// speech sets the clock: moves land on their words
  M.forEach((m,i)=>{const nx=M[i+1]?M[i+1][0]:spec.stop;m.hold=m.mate?spec.stop-m[0]:Math.max(.3,Math.min(nx-m[0]-(M[i+1]&&M[i+1].lvl==2?.25:.05),2.6))});CAP.length=0;for(const c of spec.caps)CAP.push(c);END=spec.stop}
 if(!END)END=Math.ceil(T+1.5);CAP.push([spec.T?END-.5:MATE?MATE.t+M[M.length-1].hold:END,null]);const M0=(M[0]||[1e6])[0];if(!spec.seg)CALL.unshift([.15,spec.segs?3.6:M0-.3,spec.kicker,spec.title]);
 const[hx,hy]=sq(spec.hero);K.push([0,3,7*SG,15,.6,.14],[1.3,hx*.6,hy+2.2*SG,8.4,-.15,.3],[M0-.45,hx*.5,hy+2.6*SG,9,.14,.4]);
 M.forEach((m,i)=>{const[x,y]=sq(m.mate?m.K:m.to),w=Math.sin(i*.55)*.3;if(m.lvl==2){const s=(i%4<2?1:-1),L=K[K.length-1];if(m[0]-.9>L[0]+.1)K.push([m[0]-.9,x*.45,y*.5+.8*SG,9.4,s*.24,.4]);K.push([m[0]-.3,x*.7,y*.75+.4*SG,8,s*.3,.46],[m[0]+.1,x*.88,y*.9,6.2,s*.36,.56],[m[0]+.75,x*.7,y*.75+.4*SG,8,s*.22,.42],[m[0]+m.hold-.1,x*.5,y*.55+.6*SG,8.8,s*.05,.42])}
  else K.push([m[0],x*(m.lvl?.5:.28),y*(m.lvl?.45:.22)+.5*SG,m.lvl?9:10.6,w,m.lvl?.48:.52])});if(MATE)K.push([MATE.t+1.6,sq(MATE.k)[0]*.4,2*SG,10.2,-.12,.34],[END,sq(MATE.k)[0]*.3,1.6*SG,11.4,-.3,.36]);else K.push([END,0,1*SG,11.4,.3,.42]);
 return{END,rates:M.filter(m=>m.rate).map(m=>[m[0],m.rate]),moves:M.length,hits:HIT.map((h,i)=>[h[0],h[1],h[3],M[i].v?1:0])}}
function auto(m){if(m.castle)return m.castle=='q'?'CASTLES LONG':'CASTLES SHORT';return NM[m.t]+(m.vt?' TAKES ':' ')+m.to.toUpperCase()+(m.mate?' MATE':'')}
// ---- sprites
const SP={};
function sprites(){const G={k:'\u265A',q:'\u265B',r:'\u265C',b:'\u265D',n:'\u265E',p:'\u265F'};
 for(const c of 'wb')for(const t in G){const s=document.createElement('canvas');s.width=s.height=700;const x=s.getContext('2d');x.font='560px Pc';x.lineJoin='round';
  const m=x.measureText(G[t]),bw=m.actualBoundingBoxRight+m.actualBoundingBoxLeft,bh=m.actualBoundingBoxAscent+m.actualBoundingBoxDescent;
  s.width=bw+60;s.height=bh+60;x.font='560px Pc';x.lineJoin='round';const X=30+m.actualBoundingBoxLeft,Y=30+m.actualBoundingBoxAscent;
  const gr=x.createLinearGradient(0,0,s.width*.5,s.height);
  if(c=='w'){gr.addColorStop(0,'#fff');gr.addColorStop(.6,'#ececec');gr.addColorStop(1,'#a8a8a8')}else{gr.addColorStop(0,'#666');gr.addColorStop(.5,'#3c3c3c');gr.addColorStop(1,'#1c1c1c')}
  x.strokeStyle=c=='w'?'#0a0a0a':'#d8d8d8';x.lineWidth=c=='w'?46:40;x.strokeText(G[t],X,Y);
  if(c=='b'){x.strokeStyle='#0c0c0c';x.lineWidth=24;x.strokeText(G[t],X,Y)}
  x.fillStyle=gr;x.fillText(G[t],X,Y);
  const gl0=document.createElement('canvas');gl0.width=s.width;gl0.height=s.height;const gx=gl0.getContext('2d');gx.font='560px Pc';gx.fillText(G[t],X,Y);relief(s,gl0,c=='w');
  const d=document.createElement('canvas');d.width=s.width;d.height=s.height;const y=d.getContext('2d');y.drawImage(s,0,0);y.globalCompositeOperation='source-in';y.fillStyle=c=='w'?'#5a5a5a':'#777';y.fillRect(0,0,d.width,d.height);
  const l=document.createElement('canvas');l.width=s.width;l.height=s.height;const z=l.getContext('2d');z.drawImage(s,0,0);z.globalCompositeOperation='source-in';z.fillStyle='#fff';z.fillRect(0,0,l.width,l.height);
  const O=document.createElement('canvas'),pd=30;O.width=s.width+2*pd;O.height=s.height+2*pd;const w=O.getContext('2d');for(let i=0;i<24;i++){const A=i/24*6.2832;w.drawImage(s,pd+Math.cos(A)*15,pd+Math.sin(A)*15)}w.globalCompositeOperation='source-in';w.fillStyle='#2ce4de';w.fillRect(0,0,O.width,O.height);s.o=O;s.pd=pd;
  SP[c+t]={s,d,l}}}
// ---- camera: t, tx, ty, dist, yaw, pitch
// the whole view sits a little further back, dead center: the board ends above the apps' caption and the eye has less ground to cover (owner 2026-12-28)
const SAFE={k:1.11};
let C;function cam(t){let i=0;while(i<K.length-2&&t>=K[i+1][0])i++;const a=K[i],b=K[i+1],k=ease((t-a[0])/(b[0]-a[0]));const v=a.map((x,j)=>mix(x,b[j],k));
 let[,tx,ty,d,yaw,p]=v,sh=0;d*=1+(SAFE.k-1)*clamp((d-12)/5,0,1);yaw+=Math.sin(t*.55)*.008;p+=Math.sin(t*.41)*.004;if(SG<0)yaw+=Math.PI;for(const[h,s]of HIT)if(t>=h&&t<h+.5&&!M.some(m=>m[0]==h&&quiet(m)))sh+=.4*s*Math.exp(-(t-h)*9);if(window.SHK&&CS)sh+=.22*SHK();if(SPEC?.duo&&window.finAt&&SPEC.result!='draw'){const d=t-finAt();if(d>=0&&d<.8)sh+=.75*Math.exp(-d*5.5)}
 const o=[tx+d*Math.sin(yaw)*Math.cos(p),ty-d*Math.cos(yaw)*Math.cos(p),d*Math.sin(p)];
 const f=[tx-o[0],ty-o[1],.35-o[2]],n=Math.hypot(...f);f.forEach((_,j)=>f[j]/=n);const rn=Math.hypot(f[1],f[0]),r=[f[1]/rn,-f[0]/rn,0],u=[r[1]*f[2],-r[0]*f[2],r[0]*f[1]-r[1]*f[0]];
 C={o,f,r,u,tx,ty,sx:Math.sin(t*91)*sh*26,sy:Math.cos(t*77)*sh*26}}
let BACK=null,CY=.49,TEXT=t=>text(t);const FL=1500,cs=(x,y,z)=>{const q=[x-C.o[0],y-C.o[1],z-C.o[2]],D=v=>q[0]*v[0]+q[1]*v[1]+q[2]*v[2];return[D(C.r),D(C.u),D(C.f)]};
const pj=c=>[W/2+C.sx+c[0]/c[2]*FL,H*CY+C.sy-c[1]/c[2]*FL,c[2]];
const pr=(x,y,z=0)=>{const c=cs(x,y,z);return c[2]<.25?null:pj(c)};
function poly(pts){let c=pts.map(p=>cs(p[0],p[1],p[2]||0)),o=[];for(let i=0;i<c.length;i++){const a=c[i],b=c[(i+1)%c.length];if(a[2]>.25)o.push(a);if((a[2]>.25)!=(b[2]>.25)){const k=(.25-a[2])/(b[2]-a[2]);o.push(a.map((v,j)=>mix(v,b[j],k)))}}
 if(o.length<3)return false;g.beginPath();o.forEach((q,i)=>{const s=pj(q);i?g.lineTo(s[0],s[1]):g.moveTo(s[0],s[1])});g.closePath();return true}
const quad=(x,y,h=.5,z=0)=>poly([[x-h,y-h,z],[x+h,y-h,z],[x+h,y+h,z],[x-h,y+h,z]]);
// ---- cracks
function crackSet(seed,s,n){const r=rng(seed),[cx,cy]=sq(s),L=[];const grow=(x,y,a,len,d)=>{const p=[[x,y]];for(let i=0;i<len;i++){a+=(r()-.5)*1.1;x+=Math.cos(a)*.22;y+=Math.sin(a)*.22;p.push([x,y]);if(d<2&&r()<.28)grow(x,y,a+(r()<.5?-.9:.9),len*.5|0,d+1)}L.push({p,d})};
 for(let i=0;i<n;i++)grow(cx,cy,i/n*6.28+r()*.4,8+r()*7|0,0);return L}
function shards(sp,seed){const r=rng(seed),w=sp.width,h=sp.height,nx=5,ny=7,pt=[];for(let j=0;j<=ny;j++)for(let i=0;i<=nx;i++)pt.push([(i+(i%nx?(r()-.5)*.7:0))*w/nx,(j+(j%ny?(r()-.5)*.7:0))*h/ny]);const o=[];
 for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const a=pt[j*(nx+1)+i],b=pt[j*(nx+1)+i+1],c=pt[(j+1)*(nx+1)+i],d=pt[(j+1)*(nx+1)+i+1];for(const T of[[a,b,c],[b,d,c]]){const m=[(T[0][0]+T[1][0]+T[2][0])/3,(T[0][1]+T[1][1]+T[2][1])/3];o.push({T,m,vx:(m[0]/w-.5)*2.4+(r()-.5)*1.2,vy:-(1-m[1]/h)*1.7-r()*1.1,w:(r()-.5)*14})}}return o}
let SH={};
function sprite(img,x,y,z,h,o={}){const b=pr(x,y,z);if(!b)return;const s=FL/b[2],ph=h*s*.92,pw=Math.min(ph*img.width/img.height,s*WMAX);g.save();g.globalAlpha=o.a??1;if(o.glow){g.shadowColor='#fff';g.shadowBlur=o.glow}g.translate(b[0],b[1]+ph*(GS?.30:CS&&CS.type=='scene'?.22:.06));if(o.rot)g.rotate(o.rot);if(o.sq)g.scale(1+o.sq*.5,1-o.sq);if(o.ring)bx_('piece',-pw/2,-ph,pw,ph);if(o.ring&&img.o&&(o.a??1)>.93){const k=ph/img.height*img.pd,b0=g.shadowBlur,c0=g.shadowColor;g.shadowColor='#22bcb8';g.shadowBlur=16;g.drawImage(img.o,-pw/2-k,-ph-k,pw+2*k,ph+2*k);g.shadowBlur=b0;g.shadowColor=c0}g.drawImage(img,-pw/2+(o.dx||0)*s,-ph,pw,ph);g.restore()}
var posOf=function(p,t){let i=p.path.length-1;while(i>0&&t<p.path[i][0]-p.path[i][2])i--;const[T,s,D]=p.path[i];if(!i)return[...sq(s),0,0];const k=ease((t-T+D)/D),a=sq(p.path[i-1][1]),b=sq(s),lift=(p.t=='n'?1.5:.35)*(D>.4?1.25:1);return[mix(a[0],b[0],k),mix(a[1],b[1],k),Math.sin(k*Math.PI)*lift,k<1?1:0,t-T]};
const ptype=(p,t)=>p.pr&&t>=p.pr[0]?p.pr[1]:p.t;
// pieces standing in front of a key moment go see-through
function occ(p,q,c,t){const m=M.find(m=>m.lvl==2&&t>m[0]-.4&&t<(m.mate?m[0]+1.9:m[0]+m.hold));if(!m)return 1;const s=m.mate?m.K:m.to;if(m.p===p||m.v===p||(last(p)==s&&t>=m[0])||q[3])return 1;const[x,y]=sq(s),e=cs(x,y,0);if(c[2]>e[2]-.35)return 1;const a=pj(c),h=FL/c[2]*HGT[p.t],w=h*.42,b=pj(e),eh=FL/e[2]*1.1;if(Math.abs(a[0]-b[0])>w+eh*.3||a[1]-h>b[1]-eh*.1||a[1]<b[1]-eh)return 1;return mix(1,.28,ease((t-m[0]+.4)/.3)*ease(((m.mate?m[0]+1.9:m[0]+m.hold)-t)/.25))}
const DUST=(()=>{const r=rng(7);return[...Array(90)].map(()=>[r()*14-7,r()*14-7,r()*5,r()*.5+.15,r()*6])})();
// ---- text
function fit(s,w,max,wt=900){let z=max;do{g.font=`${wt} ${z}px Disp`;z-=2}while(g.measureText(s).width>w&&z>20)}
function text(t){
 for(const[a,b,sm,big]of CALL)if(t>=a&&t<b){const k=out((t-a)/.22),q=clamp((b-t)/.15);g.save();g.globalAlpha=Math.min(k,q);g.textAlign='center';g.translate(W/2,SPEC.duo&&window.finAt?mix(470,1680,ease((t-finAt()+.55)/.3)):470);g.scale(mix(1.35,1,k),mix(1.35,1,k));
  const gd=MATE&&!MATE.lose&&t>=MATE.t&&b>MATE.t+.1||SPEC.duo&&SPEC.fall!=null&&SPEC.result!='draw'&&t>SPEC.fall+.5&&b>SPEC.fall?'#ffff00':'#fff';g.font='800 34px Disp';const w=g.measureText(sm).width+56;g.fillStyle=gd;g.beginPath();g.roundRect(-w/2,-128,w,60,14);g.fill();g.fillStyle='#000';g.fillText(sm,0,-86);
  fit(big,900,118);g.lineJoin='round';g.strokeStyle='#000000d0';g.lineWidth=26;g.strokeText(big,0,52);g.shadowColor=gd;g.shadowBlur=22;g.fillStyle=gd;g.fillText(big,0,52);g.shadowBlur=0;g.lineWidth=0;g.restore()}
 for(let i=0;i<CAP.length-1;i++){const a=CAP[i][0],e=CAP[i+1][0];if(t<a||t>=e||!CAP[i][1])continue;const ws=CAP[i][1].split(' '),per=Math.min(.22,(e-a)*.7/ws.length),cur=CAP[i][2]?CAP[i][2].filter(x=>t>=x).length-1:Math.min(ws.length-1,(t-a)/per|0),k=out((t-a)/.1);
  g.save();g.textAlign='left';fit(CAP[i][1],820,84);const tot=g.measureText(CAP[i][1]).width,sp=g.measureText(' ').width;g.translate(W/2-40,1500);g.scale(mix(.86,1,k),mix(.86,1,k));let x=-tot/2;
  ws.forEach((w,j)=>{g.globalAlpha=j<=cur?1:.55;g.lineJoin='round';g.strokeStyle='#000';g.lineWidth=16;g.strokeText(w,x,0);g.fillStyle='#fff';g.shadowColor='#fff';g.shadowBlur=j==cur?26:0;g.fillText(w,x,0);g.shadowBlur=0;x+=g.measureText(w).width+sp});g.restore()}
 if(M[0]&&!SPEC.segs&&t>(M[0]||[1e6])[0]-.2){const k=out((t-(M[0]||[1e6])[0]+.2)/.3),n=M.filter(m=>m[0]<=t).length,mv=Math.max(1,Math.ceil(n/2));g.save();g.globalAlpha=k;g.translate(70,250);g.font='800 32px Disp';const L=SPEC.hud,R='MOVE '+(mv+(SPEC.from||0)),lw=g.measureText(L).width,rw=g.measureText(R).width;g.fillStyle='#000c';g.strokeStyle='#fff';g.lineWidth=3;g.beginPath();g.roundRect(0,0,lw+rw+92,66,16);g.fill();g.stroke();g.fillStyle='#fff';g.fillText(L,24,45);g.beginPath();g.roundRect(lw+44,9,rw+38,48,10);g.fill();g.fillStyle='#000';g.fillText(R,lw+63,45);g.restore()}
}
// ---- frame
function draw(t){cam(t);g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.clearRect(0,0,W,H);if(CS&&isClose()){closeup(0);return}if(panel(t,0))return;boardFx(t);props(t,'under');
 for(const[T,L,D]of CR){const a=t-T;if(a<0||a>D)continue;const k=out(a/.45),fade=clamp((D-a)/.6);for(const pass of[0,1])for(const c of L){const n=Math.max(2,c.p.length*k|0);g.beginPath();let on=0;for(let i=0;i<n;i++){const s=pr(...c.p[i],.01);if(!s){on=0;continue}on?g.lineTo(s[0],s[1]):g.moveTo(s[0],s[1]);on=1}
   g.globalAlpha=fade*(pass?1:.35);g.strokeStyle=pass?'#000':'#fff';g.lineWidth=(pass?7:20)/(1+c.d*.7);g.lineJoin='round';g.stroke();if(pass){g.strokeStyle='#fff';g.lineWidth=2.2/(1+c.d*.5);g.stroke()}}g.globalAlpha=1}
 // rings
 for(const[T,,s,lv]of HIT){const a=t-T;if(a<0||a>.7)continue;{const m=M.find(m=>m[0]==T);if(m&&(quiet(m)||tone(m)))continue}const[x,y]=sq(s),big=lv==2;g.beginPath();for(let i=0;i<=48;i++){const q=pr(x+Math.cos(i/48*6.283)*(.4+out(a/.7)*(big?2.6:.9)),y+Math.sin(i/48*6.283)*(.4+out(a/.7)*(big?2.6:.9)),.02);if(q)i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1])}g.strokeStyle='#fff';g.globalAlpha=1-a/.7;g.lineWidth=big?14:7;g.stroke();g.globalAlpha=1}

 under(t);rateFx(t,'under');
 // pieces
 const D=[];for(const p of P){if(t>=p.dead)continue;const q=posOf(p,t),c=cs(q[0],q[1],0);if(c[2]>.7)D.push([c[2],p,q])}D.sort((a,b)=>b[0]-a[0]);
 for(const[,p,q]of D){const s=pr(q[0],q[1],0);if(!s||q[2]>4)continue;const r=FL/s[2]*.36/(1+q[2]*.4);g.save();g.globalAlpha=.55/(1+q[2]);g.fillStyle='#000';g.beginPath();g.ellipse(s[0]+r*.18,s[1]+r*.05,r,r*.42,0,0,7);g.fill();g.restore()}
 for(const[z,p,q]of D){if(q[2]>.7||q[1]*SG<-3.2||MATE&&MATE.lose&&last(p)==MATE.k&&t>MATE.t+GAG)continue;const pt=ptype(p,t),im=SP[p.c+pt].s,b=pr(q[0],q[1],0);if(!b)continue;const S1=FL/b[2],ph=HGT[pt]*S1*.62,pw=Math.min(HGT[pt]*S1*.92*im.width/im.height,S1*WMAX);g.save();g.translate(b[0],b[1]+S1*.05);g.scale(1,-1);g.globalAlpha=(p.c=='w'?.17:.26)*occ(p,q,cs(q[0],q[1],0),t);g.drawImage(im,-pw/2,-ph,pw,ph);g.restore()}
 for(const[z,p,q]of D){const pt=ptype(p,t),S=SP[p.c+pt],h=HGT[pt],oa=occ(p,q,cs(q[0],q[1],0),t);
  if(q[3])for(let i=7;i>0;i--){const b=posOf(p,t-i*.03);if(b[3])sprite(S.l,b[0],b[1],b[2],h,{a:.3*(1-i/8)})}
  const kg=MATE&&MATE.lose&&last(p)==MATE.k?kingGag(t):null,kd=MATE&&!MATE.lose&&t>MATE.t&&last(p)==MATE.k,sq1=q[4]>=0&&q[4]<.25&&p.path.length>1&&!q[3]?Math.sin(q[4]/.25*Math.PI)*.13:0,hero=(t<(M[0]||[1e6])[0]-.3&&p===HERO),o={sq:sq1,rot:kg?kg.rot:kd?Math.sin(t*40)*.03*Math.exp(-(t-MATE.t)*1.2):0,a:(z<1.6?clamp((z-.7)/.9):1)*oa};
  if(kg&&kg.gone)continue;if(oa>.95)for(let i=4;i>0;i--)sprite(S.d,q[0],q[1],q[2],h*(kg?kg.s:1),{...o,dx:.014*i});
  sprite(S.s,q[0],q[1],q[2],h*(kg?kg.s:1),{...o,ring:1,glow:hero||kd||(q[3]&&p.path.some(e=>e[2]>.4&&Math.abs(e[0]-t)<.6))?46:0})}
 // shatter
 for(const m of M)if(m.v&&t>=m[0]&&t<m[0]+1.7){const p=m.v,a=t-m[0],img=SP[p.c+p.t].s,key=m[0],L=SH[key]??=shards(img,key*100|0),[x,y]=sq(m.vs),b=pr(x,y,0);if(!b)continue;const sc=FL/b[2],ph=HGT[p.t]*sc*.92,z=ph/img.height;
  for(const s of L){g.save();g.globalAlpha=clamp((1.7-a)/.6);const pw=img.width*z;g.translate(b[0]-pw/2+s.m[0]*z+s.vx*a*sc*1.1,b[1]-ph+s.m[1]*z+(s.vy*a*1.5+2.5*a*a)*sc);g.rotate(s.w*a);g.scale(z,z);g.beginPath();s.T.forEach((v,i)=>i?g.lineTo(v[0]-s.m[0],v[1]-s.m[1]):g.moveTo(v[0]-s.m[0],v[1]-s.m[1]));g.closePath();g.save();g.clip();g.drawImage(img,-s.m[0],-s.m[1]);g.restore();g.strokeStyle='#ffffffb0';g.lineWidth=2.5;g.stroke();g.restore()}}
 g.globalAlpha=1;props(t,'mid');trail(t);speed(t);blast(t);if(gold1(t)){front(t,0);upx(t,0)}rateFx(t,'over');badgeR(t);props(t,'top')}
window.ready=(async()=>{await Promise.all([document.fonts.load('900 40px Disp'),document.fonts.load('800 40px Disp'),document.fonts.load('40px Pc','\u265A')]);sprites();await loadArt();return true})();
window.shot=t=>{draw(t);return cv.toDataURL('image/jpeg',.93).split(',')[1]};
// ---- red capture mask: white = use the red gradient there
const TX=document.createElement('canvas');TX.width=W;TX.height=H;
function mask(t){cam(t);g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.fillStyle='#000';g.fillRect(0,0,W,H);
 const m=M.find(m=>m.v&&t>=m[0]-.28&&t<m[0]+2&&!M.some(n=>n.v&&n[0]>m[0]&&t>=n[0]-.28));if(!m)return;const T=m[0],a=t-T,v=m.v,[x,y]=sq(m.vs),b=pr(x,y,0);
 const own=tone(m);if(a>=0&&!own){const fade=clamp((1.7-a)/1.3);
  g.save();if(quad(0,0,4.25)&&b){g.clip();const R=FL/b[2]*2.7*(.45+.55*out(a/.3));g.translate(b[0],b[1]);g.scale(1,.62);const q=g.createRadialGradient(0,0,0,0,0,R);q.addColorStop(0,`rgba(255,255,255,${.95*fade})`);q.addColorStop(.5,`rgba(255,255,255,${.6*fade})`);q.addColorStop(1,'#fff0');g.fillStyle=q;g.fillRect(-R,-R,2*R,2*R)}g.restore();
  g.globalAlpha=fade;if(quad(x,y,.503)){g.fillStyle='#fff';g.fill()}
  g.strokeStyle='#fff';g.lineJoin='round';for(const c of CR.find(c=>c[0]==T)?.[1]||[]){const n=Math.max(2,c.p.length*out(a/.45)|0);g.beginPath();let on=0;for(let i=0;i<n;i++){const s=pr(...c.p[i],.01);if(!s){on=0;continue}on?g.lineTo(s[0],s[1]):g.moveTo(s[0],s[1]);on=1}g.lineWidth=24/(1+c.d*.7);g.stroke()}
  if(a<.7){const R=.4+out(a/.7)*(m.lvl==2?2.6:.9);g.globalAlpha=1;g.lineWidth=20;g.beginPath();for(let i=0;i<=48;i++){const q=pr(x+Math.cos(i/48*6.283)*R,y+Math.sin(i/48*6.283)*R,.02);if(q)i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1])}g.stroke()}g.globalAlpha=1}
 const D=[];for(const p of P){if(t>=p.dead)continue;const q=posOf(p,t),c=cs(q[0],q[1],0);if(c[2]>.7)D.push([c[2],p,q])}D.sort((a,b)=>b[0]-a[0]);
 for(const[z,p,q]of D){const pt=ptype(p,t),S=SP[p.c+pt],h=HGT[pt],oa=occ(p,q,cs(q[0],q[1],0),t),o={sq:q[4]>=0&&q[4]<.25&&p.path.length>1&&!q[3]?Math.sin(q[4]/.25*Math.PI)*.13:0,a:(z<1.6?clamp((z-.7)/.9):1)*oa};
  const k=S.k??=(()=>{const c=document.createElement('canvas');c.width=S.s.width;c.height=S.s.height;const y=c.getContext('2d');y.drawImage(S.s,0,0);y.globalCompositeOperation='source-in';y.fillRect(0,0,c.width,c.height);return c})();
  for(let i=4;i>=0;i--)sprite(k,q[0],q[1],q[2],h,{...o,dx:.014*i});
  if(p===v)for(let i=4;i>=0;i--)sprite(S.l,q[0],q[1],q[2],h,{...o,dx:.014*i,a:ease((a+.28)/.2)})}
 if(a>=0&&a<1.7&&b){const img=SP[v.c+v.t].s,L=SH[T]??=shards(img,T*100|0),sc=FL/b[2],ph=HGT[v.t]*sc*.92,z=ph/img.height,pw=img.width*z;g.fillStyle=g.strokeStyle='#fff';
  for(const s of L){g.save();g.translate(b[0]-pw/2+s.m[0]*z+s.vx*a*sc*1.1,b[1]-ph+s.m[1]*z+(s.vy*a*1.5+2.5*a*a)*sc);g.rotate(s.w*a);g.scale(z,z);g.beginPath();s.T.forEach((q,i)=>i?g.lineTo(q[0]-s.m[0],q[1]-s.m[1]):g.moveTo(q[0]-s.m[0],q[1]-s.m[1]));g.closePath();g.lineWidth=7;g.fill();g.stroke();g.restore()}}
 if(m.flash&&!own&&a>=0&&a<.38){g.fillStyle=`rgba(255,255,255,${.95*(1-a/.38)})`;g.fillRect(0,0,W,H)}
}
function textLayer(t){const x=TX.getContext('2d');x.globalCompositeOperation='source-over';x.clearRect(0,0,W,H);const s=g0;s.setTransform(1,0,0,1,0,0);
 const keep=swap(x);TEXT(t);swap(keep);x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.globalCompositeOperation='source-in';x.fillStyle='#000';x.fillRect(0,0,W,H);return TX}
const g0=g;function swap(n){const o=g;g=n;return o}
window.mshot=t=>{mask(t);return cv.toDataURL('image/jpeg',.93).split(',')[1]};

window.setup=s=>build(s);

const IM={};async function loadArt(){for(const k in window.ART||{}){const i=new Image();i.src=ART[k];await i.decode();const c=document.createElement('canvas');c.width=i.width;c.height=i.height;const x=c.getContext('2d');x.drawImage(i,0,0);IM[k]=c;if(/pawn/.test(k)){const w=document.createElement('canvas');w.width=i.width;w.height=i.height;const y=w.getContext('2d');y.drawImage(i,0,0);y.globalCompositeOperation='source-in';y.fillStyle='#fff';y.fillRect(0,0,w.width,w.height);IM[k+'_w']=w}}}
