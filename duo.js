// The two players as giants behind the board, and cuts to the commentator's own camera. SPEC.duo=[ours,theirs], SPEC.face=[[a,b],..], SPEC.fall=second the loser breaks apart
const DU={};let FACES=[],RW=null;
PR.duo=prog(VS+`uniform vec4 uB,uD;uniform vec2 uE;out vec2 v;out float vz;void main(){vec2 c=vec2(gl_VertexID&1,gl_VertexID>>1);vec3 r=normalize(vec3(uR.xy,0.));vec3 p=uB.xyz+r*((c.x-.5)*uD.x+uE.x*c.y*uD.y)+vec3(0.,0.,c.y*uD.y);v=vec2(c.x,1.-c.y);vz=p.z;gl_Position=proj(p);}`,FS+`in vec2 v;in float vz;uniform sampler2D uS;uniform float uPow,uDim,uDis,uSide,uPh;
void main(){float up=1.-v.y;vec2 q=v;float out_=abs(v.x-.5)*2.;q.y+=sin(uT*1.5+uPh)*.007*up+sin(uT*2.1+uPh)*.012*out_*out_*up;q.x+=sin(uT*1.1+uPh+v.y*3.)*.006*up;
 if(q.x<0.||q.x>1.||q.y<0.||q.y>1.)discard;vec4 s=texture(uS,q);float a=s.a,l=s.r/max(a,.01);
 float n=fbm(v*vec2(.7,.9)+.1),cut=smoothstep(uDis-.02,uDis+.02,n+.02-(1.-uDis)*.0),ed=smoothstep(.07,.0,abs(n-uDis))*step(.001,uDis)*a;a*=uDis>.001?cut:1.;
 a*=smoothstep(0.,.10,uSide>0.?q.x:1.-q.x)*smoothstep(-.7,2.2,vz);
 float r1=1.-texture(uS,q+vec2(-uSide*.012,-.010)).a,r2=1.-texture(uS,q+vec2(uSide*.014,-.004)).a,hot=smoothstep(.80,.98,l);
 float L=pow(l,1.25)*(.80-.42*uDim)+(r1*.55+r2*.18)*(1.-.5*uDim)+hot*(.25+uPow*.9)*(.85+.15*sin(uT*23.+uPh))+uFlash*.35*(.3+l);
 L*=.93+.12*fbm(v+uT*.01);L=mix(.13,L,smoothstep(-.5,2.6,vz)*.6+.4);float ac=clamp(r1*1.1+hot*(.5+uPow*.5)+smoothstep(.5,.75,l)*.35,0.,.95)*(1.-uDim*.7);
 L+=ed*1.6;ac=max(ac,ed);a=clamp(a+ed,0.,1.);o=vec4(L*a,uRage*.7*a,ac*a,a);}`);
async function loadExtra(x){for(const k in x.duo||{}){const i=new Image();i.src=x.duo[k];await i.decode();const c=document.createElement('canvas');c.width=i.width;c.height=i.height;c.getContext('2d').drawImage(i,0,0);const t=tex({mip:1});upC(t,c,false,1);DU[k]={t,r:i.width/i.height}}
 FACES=[];for(const f of x.face||[]){const im=[];for(const d of f.im){const i=new Image();i.src=d;await i.decode();im.push(i)}FACES.push({a:f.a,b:f.b,im})}return 1}
const faceAt=T=>FACES.find(f=>T>=f.a&&T<f.b),faceV=T=>{const f=faceAt(T);return[Math.max(0,1-(T-f.a)/.16)*260-Math.max(0,1-(f.b-T)/.12)*220,0]};
function duoAt(t,T){if(!SPEC?.duo)return null;const ours=SPEC.side=='b'?'b':'w',fall=SPEC.fall??(MATE?MATE.t+.25:1e9),lv=loud(T)||0;let L=0,R=0;for(const m of big()){const d=t-m[0],k=ease((d+.55)/.4)*(1-ease((d-1.2)/1.1));if(m.c==ours)L=Math.max(L,k);else R=Math.max(R,k)}
 const win=ease((t-fall)/.8),lose=ease((t-fall)/1.9),mk=(k,s,p,q)=>{const D=DU[k],me=s<0,h=12*(1+.13*p-.05*q+(me?.10*win:0)),x=s*((me?4.2:4.55)-1.0*p+.45*q-(me?1.1*win:-.5*lose));return{D,x,h,w:h*D.r,s:-s,y:9.4-1.4*p,z:-1.1-(me?0:1.2*lose),lean:-s*.05*p+s*.05*q,pow:Math.min(1,p+(me?win:0)+lv*.22),dim:Math.min(1,q*.6+(me?0:lose*.5)),dis:me?0:lose*.95,ph:me?0:2.1}};
 return[mk(SPEC.duo[1],1,R,L),mk(SPEC.duo[0],-1,L,R)]}
function drawDuo(A,use){const f=C.r,n=Math.hypot(f[0],f[1])||1,rx=f[0]/n,ry=f[1]/n;for(const d of A){if(d.dis>.93)continue;const p=use('duo');bindT(p,'uS',1,d.D.t);const bx=rx*d.x,by=SG*d.y+ry*d.x;gl.uniform4f(p.u('uB'),bx,by,d.z,0);gl.uniform4f(p.u('uD'),d.w,d.h,0,0);gl.uniform2f(p.u('uE'),d.lean,0);gl.uniform1f(p.u('uPow'),d.pow);gl.uniform1f(p.u('uDim'),d.dim);gl.uniform1f(p.u('uDis'),d.dis);gl.uniform1f(p.u('uSide'),d.s);gl.uniform1f(p.u('uPh'),d.ph);gl.bindVertexArray(G.vao);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)}}
// his camera: full screen, slow push in, whips in and out
function drawFace(T,mk){const f=faceAt(T);g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.fillStyle='#000';g.fillRect(0,0,W,H);if(mk)return;if(!f.im.length)return;const i=f.im[Math.min(f.im.length-1,Math.max(0,Math.round((T-f.a)*30)))],k=(T-f.a)/(f.b-f.a),z=1.03+.12*k+.05*(loud(T)||0),h=1560*z,w=h*i.width/i.height,sl=W*1.1*Math.pow(1-clamp((T-f.a)/.16,0,1),2)-W*.5*Math.pow(1-clamp((f.b-T)/.12,0,1),2);
 g.drawImage(i,W/2-w/2+sl,820-h*.5,w,h);let q=g.createRadialGradient(W/2,760,420,W/2,760,900);q.addColorStop(0,'#0000');q.addColorStop(1,'#2a8f93');g.globalCompositeOperation='lighter';g.fillStyle=q;g.globalAlpha=.5;g.fillRect(0,0,W,H);g.globalCompositeOperation='source-over';g.globalAlpha=1;q=g.createLinearGradient(0,0,0,H);q.addColorStop(0,'#000');q.addColorStop(.09,'#0009');q.addColorStop(.22,'#0000');q.addColorStop(.56,'#0000');q.addColorStop(.72,'#000d');q.addColorStop(.84,'#000');g.fillStyle=q;g.fillRect(0,0,W,H);}
{const d0=draw,m0=maskAll,w0=winbar;let TT=0;const r0=renderAt;renderAt=T=>{TT=T;return r0(T)};draw=t=>{if(faceAt(TT)){cam(t);drawFace(TT,0);return}d0(t)};maskAll=t=>{if(faceAt(TT)){drawFace(TT,1);return}m0(t)};winbar=T=>{if(!faceAt(T))w0(T)};const x0=text;text=t=>{if(!faceAt(TT)){x0(t);return}const k=CALL.splice(0),q=M[0],m=q&&q[0];if(q)q[0]=1e9;x0(t);if(q)q[0]=m;CALL.push(...k)}}

// a whole game the way he shows it: many short stretches of board (he flicks, tests a line, jumps back), each with its own moves. SPEC.segs=[{t0,fen,moves,T,notes}]
let GS=null;{const q0=window.setup;window.setup=s=>{GS=null;if(!s.segs||s.type)return q0(s);CY=.50;const out={hits:[],rates:[],mate:[]},L=[];let moves=0;
 s.segs.forEach((e,k)=>{clearAll();const t1=s.segs[k+1]?s.segs[k+1].t0:s.stop,q=Object.assign({},s,{seg:k,fen:e.fen,moves:e.moves,T:e.T,notes:e.notes||{},hero:e.hero,from:0,stop:t1,bar:null});build(q);
  M.forEach((m,i)=>{const nx=M[i+1]?M[i+1][0]:t1,g=Math.max(.06,nx-m[0]);m.D=Math.min(m.D,Math.max(.1,g*.8));const p=m.p.path.find(x=>x[0]==m[0]&&x[1]==m[2]);if(p)p[2]=m.D;if(m.lvl!=2)m.hold=Math.min(m.hold,g)});for(const h of HIT)if(h[3]!=2)h[1]*=.35;
  // the Pawn video's push in: in fast (0.4 s), hold on the move, straight back out. Every move that matters gets one, never two on top of each other
  K.length=0;const WD=[0,.1*SG,17.2,0,.8],t0=k?e.t0:0,Z=[],free=(a,b)=>!Z.some(z=>a<z.b&&b>z.a),FC=(s.face||[]);
  const add=(pr_,T,h,f,hard)=>{const a=T-.45,b=T+h+.4;if(h<.45||T<t0+.05||!free(a,b)||FC.some(q=>T>q[0]-.1&&T<q[1]))return;Z.push({a,b,T,h,f})};
  const PRI={blunder:5,brilliant:6,great:4,mistake:3,inaccuracy:2,tricky:3,best:1},C_=[];
  M.forEach((m,i)=>{const nx=M[i+1]?M[i+1][0]:t1,g=nx-m[0],p=m.mate?9:(PRI[m.rate]||0)+(m.vt&&'qrbn'.includes(m.vt)?1.5:0)+(m.check?1:0);if(p>=1&&(i>5||p>=3))C_.push([p,m,g])});
  C_.sort((a,b)=>b[0]-a[0]||b[2]-a[2]).forEach(([p,m,g])=>{const T=m[0],[x,y]=sq(m.mate?m.K:m.to),[u,w]=sq(m.to),q=(x>0?1:-1)*SG,big=m.lvl==2,h=Math.min(m.mate?1.75:big?1.25:p>=3?1.05:.85,t1-T-.1),d=m.mate?8.6:big?9:p>=3?10.4:11.8;
   add(p,T,h,L=>[[Math.max(L+.05,T-.08),mix(u,x,.4)*.92,mix(w,y,.4)*.92,d,q*.09,m.mate?.52:.58],[T+h,x*.8,y*.8,d*(m.mate?1.03:.95),q*(m.mate?.18:.13),m.mate?.46:.55]])});
  // and it leans in on what he is drawing
  const A=(s.props||[]).filter(q=>(q.p=='arrow'||q.p=='spot')&&q.b-q.a>1.1&&q.a>=t0-.2&&q.a<t1);
  A.forEach(q=>{const pts=(q.p=='arrow'?[q.from,q.to]:q.on).map(sq),x=pts.reduce((a,p)=>a+p[0],0)/pts.length,y=pts.reduce((a,p)=>a+p[1],0)/pts.length,far=q.p=='arrow'?Math.hypot(pts[0][0]-pts[1][0],pts[0][1]-pts[1][1]):0,T=q.a+.25,h=Math.min(q.b-T-.05,1.9),d=clamp(10.2+far*.55,10.2,14),z=(x>0?1:-1)*SG;
   add(.5,T,h,L=>[[Math.max(L+.05,T-.02),x*.75,y*.75,d,z*.07,.62],[T+h,x*.78,y*.78,d*.94,z*.11,.60]])});
  Z.sort((a,b)=>a.T-b.T);K.push([k?e.t0-1:0,...WD]);Z.forEach((z,i)=>{const L=()=>K[K.length-1][0];if(z.a>L())K.push([z.a,...WD]);for(const p of z.f(L()))K.push(p);const nx=Z[i+1];if(!nx||nx.a>z.b-.05)K.push([z.b,...WD])});out.zooms=(out.zooms||0)+Z.length;(out.zt=out.zt||[]).push(...Z.map(z=>+z.T.toFixed(2)));
  {const L=K[K.length-1];K.push([Math.max(L[0]+.1,t1+1),...(L[0]>t1-.4?L.slice(1):WD)])}
  out.hits.push(...HIT.map((h,i)=>[h[0],h[1],h[3],M[i]&&M[i].v?1:0]));out.rates.push(...M.filter(m=>m.rate).map(m=>[m[0],m.rate]));if(MATE)out.mate.push(MATE.t);moves+=M.length;SPEC.eval=s.eval;CALL.push(...(s.calls||[]).map(c=>c.slice()));L.push([k?e.t0:0,save()])});
 GS={L,stop:s.stop};now=null;setWorld(s.world||'creator');segAt(0);return{END:s.stop,moves,zooms:out.zt,hits:out.hits,rates:out.rates,fx:{mate:out.mate,rewind:s.segs.filter(e=>e.back).map(e=>[e.t0,e.t0+e.back.d])}}}}
function segAt(T){let i=GS.L.length-1;while(i&&T<GS.L[i][0]-1e-6)i--;load(GS.L[i][1]);END=GS.stop}
// he jumps back to an earlier position: the moves run backwards on the board, with the tape rewind look. seg.back={seg,a,b,d}: undo moves a..b+1 of that stretch in d seconds
let RT_=null;const rtime=t=>RT_==null?t:RT_;
{const r0=renderAt,c0=cam,d0=draw,m0=maskAll,o0=text,WD=()=>[0,.1*SG,17.2,0,.8];
 cam=t=>{if(!RW)return c0(t);const k=K.splice(0);K.push([-1,...WD()],[1e9,...WD()]);c0(RW.T);K.length=0;K.push(...k)};
 draw=t=>d0(RW?RW.t:t);maskAll=t=>m0(RW?RW.t:t);
 renderAt=T=>{RW=null;if(GS){segAt(T);const e=SPEC.segs.find(e=>e.back&&T>=e.t0&&T<e.t0+e.back.d);if(e){const b=e.back,n=b.a-b.b,p=(T-e.t0)/b.d*n,i=Math.min(n-1,p|0);load(GS.L[b.seg][1]);END=GS.stop;const m=M[b.a-1-i];RW={T,t:mix(m[0]-.001,m[0]-m.D,ease(p-i))}}}const r=r0(T);RW=null;return r};
 // who is playing, with ratings: up whenever the board is
 text=t=>{o0(t);const P2=SPEC&&SPEC.plates;if(!P2||window.NOPLATE||faceAt(t))return;g.save();g.setTransform(1,0,0,1,0,0);const Y=212,h=76,w=492;P2.forEach(([nm,elo,c],i)=>{const x=40+i*(w+16),ac=i?'#c4cdd0':AC;g.globalAlpha=1;g.shadowBlur=0;g.beginPath();g.roundRect(x,Y,w,h,16);g.fillStyle='#070b0dea';g.fill();g.lineWidth=4;g.strokeStyle=ac;g.stroke();
  g.beginPath();g.arc(x+36,Y+h/2,14,0,7);g.fillStyle=c=='w'?'#fff':'#0a0c0e';g.fill();g.lineWidth=4;g.strokeStyle='#fff';g.stroke();g.textBaseline='middle';g.textAlign='right';g.font='900 38px Disp';g.fillStyle=ac;g.fillText(elo,x+w-20,Y+h/2+2);let z=38;do g.font=`900 ${z--}px Disp`;while(g.measureText(nm).width>w-180);g.textAlign='left';g.fillStyle='#fff';g.fillText(nm,x+64,Y+h/2+2)});g.restore()}}

{const q0=window.setup;window.setup=s=>{if(s.segs&&s.duo){for(const k of['inaccuracy','mistake','miss'])RT[k].pal=1;delete RT.tricky.pal;delete RT.book.pal}return q0(s)}}
