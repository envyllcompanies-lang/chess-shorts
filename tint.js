// ---- the rating's own color (chess.com's), painted over the finished picture: square, shockwave, sparks, signature effect and badge.
// Captured pieces keep breaking apart in red underneath and in front of it. Moves without a rating get none of this.
{const wrap=f=>(...a)=>{const k=FXO;FXO??='base';try{return f(...a)}finally{FXO=k}};
 under=wrap(under);speed=wrap(speed);trail=wrap(trail);blast=wrap(blast);rateFx=wrap(rateFx)}
const RC=document.createElement('canvas'),RT1=document.createElement('canvas'),RB=document.createElement('canvas');RC.width=RT1.width=W;RC.height=RT1.height=H;RB.width=W/4;RB.height=H/4;
let KEEP=null;const rcx=RC.getContext('2d'),r1x=RT1.getContext('2d'),rbx=RB.getContext('2d');
const POW={book:.55,best:.75,excellent:.8,inaccuracy:.8,mistake:.95,miss:.9,tricky:.9,great:1.1,blunder:1.45,brilliant:1.5};
// pieces (and red splinters) stand in front of what lies on the board
function cutPieces(t,own){g.save();g.globalCompositeOperation='destination-out';const D=[];for(const p of P){if(t>=p.dead)continue;const q=posOf(p,t),c=cs(q[0],q[1],0);if(c[2]>.7)D.push([p,q,c])}
 for(const[p,q,c]of D){const n=ptype(p,t);sprite(SP[p.c+n].s,q[0],q[1],q[2],HGT[n],{a:occ(p,q,c,t)})}
 g.restore();shardCut(t)}
function shardCut(t){for(const m of M)if(m.v&&t>=m[0]&&t<m[0]+1.7){const p=m.v,a=t-m[0],img=SP[p.c+p.t].s,L=SH[m[0]]??=shards(img,m[0]*100|0),[x,y]=sq(m.vs),b=pr(x,y,0);if(!b)continue;const sc=FL/b[2],ph=HGT[p.t]*sc*.92,z=ph/img.height,pw=img.width*z;
  for(const s of L){g.save();g.globalCompositeOperation='destination-out';g.globalAlpha=clamp((1.7-a)/.6);g.translate(b[0]-pw/2+s.m[0]*z+s.vx*a*sc*1.1,b[1]-ph+s.m[1]*z+(s.vy*a*1.5+2.5*a*a)*sc);g.rotate(s.w*a);g.scale(z,z);g.beginPath();s.T.forEach((v,i)=>i?g.lineTo(v[0]-s.m[0],v[1]-s.m[1]):g.moveTo(v[0]-s.m[0],v[1]-s.m[1]));g.closePath();g.fill();g.restore()}}}
function glowOnBoard(t,m,end){const a=t-m[0]-(m.lvl==2?PD:0),[x,y]=sq(m.to),b=pr(x,y,0),pw=POW[m.rate]||.8;if(!b)return;const S=FL/b[2],life=clamp((end-t)/.3);g.save();g.fillStyle=g.strokeStyle='#fff';
 if(a>=0){// his square, and the one he came from, stay lit
  if(quad(x,y,.5,RZ(x,y,t)+.01)){g.globalAlpha=life*(.62+.3*Math.exp(-a*5));g.fill()}const[u,v]=sq(m.from);if(quad(u,v,.5,.01)){g.globalAlpha=life*.26;g.fill()}
  // a pool of light on the board
  const f=clamp((1.15-a)/.9)*Math.min(1,pw);if(f>0&&quad(0,0,4.2)){g.save();g.clip();g.translate(b[0],b[1]);g.scale(1,.6);const R=S*(1.1+1.7*pw)*(.4+.6*out(a/.3)),q=g.createRadialGradient(0,0,0,0,0,R);q.addColorStop(0,`rgba(255,255,255,${.6*f})`);q.addColorStop(.5,`rgba(255,255,255,${.26*f})`);q.addColorStop(1,'#fff0');g.globalAlpha=1;g.fillStyle=q;g.fillRect(-R,-R,2*R,2*R);g.restore()}
  // shockwave rings
  for(const[o,w]of[[0,1],[.13,.55]]){const k=(a-o)/.65;if(k<0||k>1)continue;const R=.42+out(k)*(.7+1.5*pw);g.globalAlpha=1-k;g.lineWidth=(6+12*pw)*w;g.beginPath();for(let i=0;i<=56;i++){const p=pr(x+Math.cos(i/56*6.2832)*R,y+Math.sin(i/56*6.2832)*R,.03);if(p)i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])}g.stroke()}}
 g.restore()}
function sparksOf(t,m){const a=t-m[0]-(m.lvl==2?PD:0),pw=POW[m.rate]||.8,[x,y]=sq(m.to);if(a<0||a>1.5)return;const r=rng(m[0]*131|0),b=pr(x,y,0);if(!b)return;const S=FL/b[2];g.save();g.fillStyle=g.strokeStyle='#fff';g.lineCap='round';
 if(m.lvl!=2)for(let i=0;i<22*pw+8;i++){const A=r()*6.2832,v=(1+r()*2.1)*pw**.6,h=(1.3+r()*2.6)*pw**.5,L=.45+r()*.6,sz=.02+r()*.03;if(a>L)continue;const P1=q=>pr(x+Math.cos(A)*v*q,y+Math.sin(A)*v*q,Math.max(0,.2+h*q-3.4*q*q)),p=P1(a),o=P1(Math.max(0,a-.045));if(!p||!o)continue;g.globalAlpha=Math.min(1,(1-a/L)*1.7);g.lineWidth=Math.max(2,FL/p[2]*sz);g.beginPath();g.moveTo(o[0],o[1]);g.lineTo(p[0],p[1]+.5);g.stroke()}
 const up=/best|excellent|book/.test(m.rate)?.5:0;if(up&&a<.6){const w=S*(.2+.3*Math.exp(-a*8)),q=g.createLinearGradient(0,b[1]-S*2.6,0,b[1]);q.addColorStop(0,'#fff0');q.addColorStop(1,`rgba(255,255,255,${up*(1-a/.6)})`);g.globalAlpha=1;g.fillStyle=q;g.beginPath();g.moveTo(b[0]-w,b[1]);g.lineTo(b[0]-w*1.5,b[1]-S*2.6);g.lineTo(b[0]+w*1.5,b[1]-S*2.6);g.lineTo(b[0]+w,b[1]);g.fill()}
 if(m.rate=='best'||m.rate=='excellent'){// stars, or plus signs, float up off the piece
  const n=m.rate=='best'?6:7;for(let i=0;i<n;i++){const A=i/n*6.2832+r(),d=.35+r()*.4,L=.8+r()*.5,q=a/L;if(q>1)continue;const p=pr(x+Math.cos(A)*d*(.6+q),y+Math.sin(A)*d*(.6+q),.25+q*(1+r()*.9));if(!p)continue;const z=S*(.07+r()*.05)*(1-q*.5);g.save();g.globalAlpha=Math.min(1,(1-q)*2);g.translate(p[0],p[1]);g.rotate(a*2+i);g.beginPath();if(m.rate=='best')for(let j=0;j<10;j++){const B=j*.6283-1.57,e=j%2?.45:1.1;g.lineTo(Math.cos(B)*z*e,Math.sin(B)*z*e)}else{g.rotate(-a*2-i);g.rect(-z*.28,-z,z*.56,z*2);g.rect(-z,-z*.28,z*2,z*.56)}g.fill();g.restore()}}
 if(m.rate=='blunder'){// red cracks flash through the board
  const C0=(CR.find(c=>c[0]==m[0])||[])[1],k=out(a/.35);if(C0)for(const c of C0){const n=Math.max(2,c.p.length*k|0);g.beginPath();let on=0;for(let i=0;i<n;i++){const s=pr(...c.p[i],.02);if(!s){on=0;continue}on?g.lineTo(s[0],s[1]):g.moveTo(s[0],s[1]);on=1}g.globalAlpha=clamp((1.5-a)/.7);g.lineWidth=11/(1+c.d*.7);g.stroke()}}
 g.restore()}
function tint(t,T,rew,CL){if(rew||CL||RW||faceAt(T)||CS&&(isClose()||CS.type!='scene'))return false;
 const L=[];for(let i=M.length;i--&&L.length<2;){const m=M[i];if(!tone(m)||t<m[0]-(m.lvl==2?.85:.05))continue;const nx=M[i+1],end=Math.min(m[0]+Math.max(m.hold,.5)+.5,nx?Math.max(m[0]+.35,nx[0]-nx.D+.25):1e9);if(t<end)L.push([m,end])}
 if(!L.length)return false;rcx.setTransform(1,0,0,1,0,0);rcx.globalAlpha=1;rcx.globalCompositeOperation='source-over';rcx.clearRect(0,0,W,H);const keep=swap(r1x);
 for(const[m,end]of L.reverse()){g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.clearRect(0,0,W,H);FXO=m;
  if(panelAt(t)===m)panel(t);else{glowOnBoard(t,m,end);under(t);rateFx(t,'under');cutPieces(t);speed(t);trail(t);blast(t);rateFx(t,'over');sparksOf(t,m)}
  FXO=null;g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;
  // white and grey become the rating's color, shading kept; the hottest cores stay bright through the bloom
  const st=TONES[m.rate];if(!KEEP)KEEP=Object.assign(document.createElement('canvas'),{width:W,height:H});const kx=KEEP.getContext('2d');kx.globalCompositeOperation='copy';kx.drawImage(RT1,0,0);
  g.globalCompositeOperation='multiply';g.fillStyle=st;g.fillRect(0,0,W,H);g.globalCompositeOperation='destination-in';g.drawImage(KEEP,0,0);g.globalCompositeOperation='source-over';rcx.drawImage(RT1,0,0);
  rbx.setTransform(1,0,0,1,0,0);rbx.globalCompositeOperation='copy';rbx.filter='blur(7px)';rbx.drawImage(RT1,0,0,W/4,H/4);rbx.filter='none';rcx.save();rcx.globalCompositeOperation='lighter';rcx.globalAlpha=.55;rcx.drawImage(RB,0,0,W,H);rcx.restore()}
 swap(rcx);g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';badgeR(t,0,1);swap(keep);G.ry??=tex();upC(G.ry,RC,true);return true}
