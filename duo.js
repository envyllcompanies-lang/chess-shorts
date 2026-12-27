// The two players as giants behind the board, and cuts to the commentator's own camera. SPEC.duo=[ours,theirs], SPEC.face=[[a,b],..], SPEC.fall=second the loser breaks apart
const DU={};let FACES=[],RW=null;
PR.duo=prog(VS+`uniform vec4 uB,uD;uniform vec2 uE;out vec2 v;out float vz;void main(){vec2 c=vec2(gl_VertexID&1,gl_VertexID>>1);vec3 r=normalize(vec3(uR.xy,0.));vec2 k=vec2((c.x-.5)*uD.x+uE.x*c.y*uD.y,c.y*uD.y-uD.y*.12);float cs=cos(uE.y),sn=sin(uE.y);k=vec2(k.x*cs+k.y*sn,k.y*cs-k.x*sn+uD.y*.12);vec3 p=uB.xyz+r*k.x+vec3(0.,0.,k.y);v=vec2(c.x,1.-c.y);vz=p.z;gl_Position=proj(p);}`,FS+`in vec2 v;in float vz;uniform sampler2D uS;uniform float uPow,uDim,uDis,uSide,uPh,uHit,uGh,uGd,uSv;
void main(){float up=1.-v.y;vec2 q=v;float out_=abs(v.x-.5)*2.;q.y+=sin(uT*1.5+uPh)*.007*up+sin(uT*2.1+uPh)*.012*out_*out_*up;q.x+=sin(uT*1.1+uPh+v.y*3.)*.006*up;
 if(q.x<0.||q.x>1.||q.y<0.||q.y>1.)discard;vec4 s=texture(uS,q);float a=s.a,l=s.r/max(a,.01);
 float n=fbm(v*vec2(.7,.9)+.1),cut=smoothstep(uDis-.02,uDis+.02,n+.02-(1.-uDis)*.0),ed=smoothstep(.07,.0,abs(n-uDis))*step(.001,uDis)*a;a*=uDis>.001?cut:1.;
 a*=smoothstep(0.,.10,uSide>0.?q.x:1.-q.x)*smoothstep(-.7,2.2,vz);
 float r1=1.-texture(uS,q+vec2(-uSide*.012,-.010)).a,r2=1.-texture(uS,q+vec2(uSide*.014,-.004)).a,hot=smoothstep(.80,.98,l);
 float L=pow(l,1.25)*(.80-.42*uDim)+(r1*.55+r2*.18)*(1.-.5*uDim)+hot*(.25+uPow*.9)*(.85+.15*sin(uT*23.+uPh))+uFlash*.35*(.3+l);
 L*=.93+.12*fbm(v+uT*.01);L=mix(.13,L,smoothstep(-.5,2.6,vz)*.6+.4);float ac=clamp(r1*1.1+hot*(.5+uPow*.5)+smoothstep(.5,.75,l)*.35,0.,.95)*(1.-uDim*.7);
 L+=ed*1.6;ac=max(ac,ed);L=mix(L,1.5,uHit*(.28+.55*r1));
 float sh=smoothstep(.10,.0,abs(fract(v.x*.55+v.y*.35-uT*.28)-.5)-.02);// a shine that sweeps over the metal
 L=mix(L,pow(l,.8)*.92+r1*.45+hot*.5+sh*.22,max(uGd,uSv*.95));ac*=1.-max(uGd,uSv);a=clamp(a+ed,0.,1.)*uGh;o=vec4(L*a,max(max(uRage*.7,uHit*.75)*(1.-uGd),uGd)*a,ac*a,a);}`);
// one piece of a giant that has been blown apart. uC: which part of the picture, uM: where that piece is now (x, z, turn, how bright)
PR.shd=prog(VS+`uniform vec4 uB,uD,uC,uM;out vec2 v;out vec2 w;void main(){vec2 c=vec2(gl_VertexID&1,gl_VertexID>>1)-.5;vec3 r=normalize(vec3(uR.xy,0.));w=c*2.;v=uC.xy+c*2.*uC.zw;vec2 k=c*2.*uC.zw*uD.xy;k.y=-k.y;float s=sin(uM.z),e=cos(uM.z);k=vec2(k.x*e-k.y*s,k.x*s+k.y*e);k+=vec2((uC.x-.5)*uD.x+uM.x,(1.-uC.y)*uD.y+uM.y);gl_Position=proj(uB.xyz+r*k.x+vec3(0.,0.,k.y));}`,FS+`in vec2 v,w;uniform sampler2D uS;uniform vec2 uGr,uId;uniform float uFa,uHo;
vec2 jit(vec2 c){return c+.5+.42*vec2(sin(c.x*12.99+c.y*78.2),sin(c.x*39.3+c.y*11.1));}
void main(){if(v.x<0.||v.x>1.||v.y<0.||v.y>1.)discard;vec2 g=v*uGr,b=floor(g);float d1=9.,d2=9.;vec2 id=vec2(-9.);for(int j=-1;j<2;j++)for(int i=-1;i<2;i++){vec2 c=b+vec2(i,j);float d=distance(g,jit(c));if(d<d1){d2=d1;d1=d;id=c;}else if(d<d2)d2=d;}
 if(abs(id.x-uId.x)+abs(id.y-uId.y)>.5)discard;vec4 s=texture(uS,v);float l=s.r/max(s.a,.01),ed=smoothstep(.16,.0,d2-d1);if(s.a<.04)discard;float L=pow(l,1.1)*.9+ed*(.5+uHo*1.1)+uHo*.45,a=s.a*uFa;o=vec4(L*a,(.35*ed+uHo*.8)*a,ed*(1.-uHo)*.8*a,a);}`);
// a white flag on a pole, waving
PR.flg=prog(VS+`uniform vec4 uB;uniform vec3 uFl;out vec2 v;void main(){vec2 c=vec2(gl_VertexID&1,gl_VertexID>>1);vec3 r=normalize(vec3(uR.xy,0.));v=c;vec2 k=vec2((c.x*1.25-.12)*3.5*uFl.x,c.y*8.);float s=sin(uFl.y),e=cos(uFl.y);k=vec2(k.x*e-k.y*s,k.x*s+k.y*e);gl_Position=proj(uB.xyz+r*k.x+vec3(0.,0.,k.y));}`,FS+`in vec2 v;uniform float uFa,uPh2;void main(){vec2 p=vec2(v.x*1.25-.12,v.y);float L=0.,a=0.;float x=clamp(p.x,0.,1.),wy=.035*sin(x*7.-uT*6.5+uPh2)*x+.012*sin(x*13.-uT*9.)*x,y=p.y-wy;
 if(p.x>0.&&p.x<.98+.015*sin(p.y*30.+uT*7.)&&y>.60&&y<.965){float sl=cos(x*7.-uT*6.5+uPh2)*x;a=1.;L=.80+.26*sl-.10*smoothstep(.06,.0,min(y-.60,.965-y));L-=.08*step(.93,fract(y*22.))*0.;}
 float pole=smoothstep(.016,.010,abs(p.x+.006));if(pole>a){a=pole;L=.42+.3*smoothstep(.012,.0,abs(p.x+.009));}if(length(vec2((p.x+.006)*4.4,(p.y-.985)*8.))<.13){a=1.;L=1.1;}
 if(a<.02)discard;o=vec4(L*a,0.,0.,a)*uFa;}`);
PR.atk=prog(VS+`uniform vec4 uB;uniform float uS;out vec2 v;void main(){vec2 c=vec2(gl_VertexID&1,gl_VertexID>>1);vec3 r=normalize(vec3(uR.xy,0.));v=vec2((c.x*2.-1.)*uS,c.y);gl_Position=proj(uB.xyz+r*(c.x*2.-1.)*7.2+vec3(0.,0.,c.y*11.));}`,FS+`in vec2 v;uniform float uA,uPw,uKd,uSd;
float seg(vec2 p,vec2 a,vec2 b){vec2 q=p-a,d=b-a;return length(q-d*clamp(dot(q,d)/dot(d,d),0.,1.));}
void main(){vec2 p=vec2(v.x*7.2,v.y*11.);if(uKd>3.5){vec2 q=(p-vec2(0.,5.6))*vec2(1.,1.05);float d=length(q),an=atan(q.y,q.x),R_=pow(.5+.5*sin(an*9.+uT*.35),4.)*.7+pow(.5+.5*sin(an*15.-uT*.22),6.)*.6,L_=(R_*exp(-d*.17)*.75+exp(-d*d*.045)*.55+exp(-abs(d-uA*13.)*1.5)*max(0.,1.-uA)*.9)*uPw*smoothstep(7.2,5.2,abs(p.x))*smoothstep(11.,8.5,p.y)*smoothstep(0.,1.6,p.y);if(L_<.004)discard;o=vec4(L_,uSd>.5?0.:L_,0.,L_*.5);return;}
 float L=0.,red=0.,P=uPw,a=uA;vec2 tg=vec2(3.6,7.2);
 if(uKd<.5||uKd>2.5){float fin=step(2.5,uKd);vec2 c=vec2(-2.2+fin*1.3,5.4);float R=3.9+.95*P;vec2 q=p-c;float r=length(q),th=atan(q.y,q.x),h=mix(2.1,-.75,clamp((a+.09)/.17,0.,1.)),bk=th-h;float w=(.34+1.25*P)*sin(clamp(bk/2.3,0.,1.)*3.1416*.86+.42)*step(0.,bk);float n=fbm(vec2(th*.55,r*.16)+uSd);
  float cr=smoothstep(w,w*.35,R-r)*step(r,R)*step(0.,bk);float f=1.-smoothstep(.10,.38+.2*P,a);cr*=f*exp(-bk*.95)*smoothstep(.18,.5,n+f*.42);L+=cr*1.7;float ln=exp(-abs(r-R)*9.)*step(0.,bk)*exp(-bk*1.1)*f;L+=ln*1.3;
  float r2=R-.9-.6*P;L+=exp(-abs(r-r2)*7.)*step(0.,bk)*exp(-bk*1.5)*f*.6*step(.6,P);}
 else if(uKd<1.5){vec2 s=vec2(-2.9,6.9);float hd=mix(s.x,8.,clamp((a+.10)/.14,0.,1.)),on=step(p.x,hd)*step(s.x-.3,p.x),f=(1.-smoothstep(.16+.2*P,.4+.35*P,a)),y=abs(p.y-6.95-.25*sin(p.x*1.7+uT*30.)*.4),w=(.10+.34*P)*f*(.8+.2*sin(uT*60.));float n=fbm(vec2(p.x*.10-uT*2.4,p.y*.2)+uSd);
  L+=on*(smoothstep(w,w*.3,y)*1.5+exp(-y/(w+.02)*.9)*.75*(.5+n))*f;float ch=smoothstep(-.42,-.1,a)*(1.-smoothstep(.1,.5,a)),d=length(p-s);L+=ch*(exp(-d*d*2.2/(.3+P))*1.5+exp(-abs(d-1.6*smoothstep(0.,-.42,a)*(1.+P))*9.)*.8);}
 else{float hd=clamp((a+.02)/.3,0.,1.),x=mix(-3.2,4.6,hd),f=1.-smoothstep(.2,.62+.2*P,a);float cell=floor(p.x*1.5),rn=h1(vec2(cell,uSd*9.)),hh=(1.+2.*rn)*(1.6+2.6*P)*smoothstep(x+.2,x-.7,p.x)*step(-3.5,p.x)*exp(-max(x-p.x-2.5,0.)*.35)*(1.-.75*smoothstep(.15,.75,a));float fx=abs(fract(p.x*1.5)-.5)*2.,sp=smoothstep(.0,.25,hh*(1.-fx)-(p.y-1.));L+=sp*(.55+.7*exp(-(p.y-1.)*.5))*f+exp(-abs(p.y-1.1)*2.4)*step(p.x,x)*step(-4.,p.x)*f*.9;}
 // the hit on the other giant: burst, ring, flying chips
 float b=a-.03;if(b>0.){vec2 q=p-tg;float d=length(q),an=atan(q.y,q.x),f=exp(-b*(6.5-2.2*P));float ry=pow(abs(sin(an*4.+uSd*7.)*sin(an*7.-uSd*3.)),6.);float R=(1.+2.6*P)*(1.-exp(-b*11.));float bu=exp(-d*d/(.3+.9*P))*1.5+ry*exp(-d/(.6+1.7*P))*1.5;float rg=exp(-abs(d-R*1.25)*(6.-2.*P))*.9;L+=(bu+rg)*f;red+=(bu*.8+rg)*f;
  for(int i=0;i<22;i++){float k=float(i);if(k>5.+17.*P)break;float r1=h1(vec2(k,uSd)),r2=h1(vec2(k+9.,uSd+2.)),A=mix(-1.1,2.2,r1),V=(3.+7.*r2)*(.55+.6*P);vec2 o1=tg+vec2(cos(A),sin(A))*V*b-vec2(0.,6.5*b*b),o0=tg+vec2(cos(A),sin(A))*V*max(b-.05,0.)-vec2(0.,6.5*max(b-.05,0.)*max(b-.05,0.));float g=smoothstep(.07+.05*r2,.0,seg(p,o0,o1))*(1.-smoothstep(.35,.75+.25*P,b));L+=g*1.5;red+=g*.8;}}
 float m=smoothstep(7.2,6.2,abs(p.x))*smoothstep(11.,10.2,p.y)*smoothstep(.55,1.1,p.y);L*=m;red*=m;float al=clamp(L,0.,1.);if(al<.004)discard;o=vec4(L,min(red,L)*.85,clamp(L-red,0.,1.)*.75,al*.82);}`);
async function loadExtra(x){for(const k in x.duo||{}){const i=new Image();i.src=x.duo[k];await i.decode();const c=document.createElement('canvas');c.width=i.width;c.height=i.height;c.getContext('2d').drawImage(i,0,0);const t=tex({mip:1});upC(t,c,false,1);DU[k]={t,r:i.width/i.height}}
 FACES=[];for(const f of x.face||[]){const im=[];for(const d of f.im){const i=new Image();i.src=d;await i.decode();im.push(i)}FACES.push({a:f.a,b:f.b,im})}return 1}
const faceAt=T=>FACES.find(f=>T>=f.a&&T<f.b),faceV=T=>{const f=faceAt(T);return[Math.max(0,1-(T-f.a)/.16)*260-Math.max(0,1-(f.b-T)/.12)*220,0]};
function duoAt(t,T){if(!SPEC?.duo)return null;const ours=SPEC.side=='b'?'b':'w',fall=finAt(),lv=loud(T)||0;let L=0,R=0;for(const m of big()){const d=t-m[0],k=ease((d+.55)/.4)*(1-ease((d-1.2)/1.1));if(m.c==ours)L=Math.max(L,k);else R=Math.max(R,k)}
 const ev=atkAt(t),A={w:{w:0,s:0,h:0,o:0,m:0},b:{w:0,s:0,h:0,o:0,m:0}};
 for(const e of ev){const a=e.a,P=e.P,me=A[e.c],it=A[e.c=='w'?'b':'w'];me.w=Math.max(me.w,ease((a+.42)/.26)*(1-ease((a+.12)/.10))*(.35+.75*P));const k=ease((a+.12)/.11)*(1-ease((a-.12-.12*P)/(.35+.3*P)));me.s=Math.max(me.s,k*(.3+.8*P));me.o=Math.max(me.o,k);me.m=Math.max(me.m,k*(e.k==1?-.12:e.k==2?.35:.62)*Math.min(1,.45+.6*P));me.m=e.k==1?-.2*k*P:me.m;if(!e.mate){const h=a<.02?0:Math.exp(-(a-.02)*(5.2-1.6*P))*(.3+.8*P);it.h=Math.max(it.h,h)}else it.h=Math.max(it.h,a<.02?0:(1-ease((a-.5)/.5))*1.15)}
 const win=ease((t-fall)/.8),dr=SPEC.result=='draw',cw=dr?0:ease((t-fall-.55)/.8),gd=dr?0:ease((t-fall-.62)/.6),sv=dr?ease((t-fall)/.9):0,lose=dr?0:ease((t-fall)/(MATE?1.25:1.9)),fc=0,mk=(k,me,p,q,ax)=>{const s=me==(ours=='w')?-1:1,D=DU[k],h=12*(1+.13*p-.05*q+(me&&!dr?.05*win+.13*cw:0)+.07*ax.s-.02*ax.h),sh=ax.h>.03?Math.sin(t*78)*.2*ax.h:0,x0_=s*((me?4.2:4.55)-1.0*p+.45*q+.8*ax.w-2.7*ax.m+1.5*ax.h)+sh,x=dr?mix(x0_,s*3.15,sv)+.05*Math.sin(t*2+s):me?mix(x0_,0,cw):x0_;return{me,gd:me?gd:0,sv,D,x,h,w:h*D.r,s:-s,y:9.4-1.4*Math.max(p,ax.s)-.35*(ax.s>.1),z:-1.1+(me?.35*cw:0)+.35*ax.s,lean:-s*.05*p*(1-cw)+s*.05*q,rot:s*(.20*ax.w-.5*ax.m*(1-cw)+.26*ax.h)-s*.09*sv*(.75+.25*Math.sin(t*2.2)),pow:Math.min(1,p+(me?win:0)+lv*.22+ax.s*.8+ax.w*.5),dim:Math.min(1,(q*.6+(me?0:lose*.5))*(1-ax.h)),dis:0,gone:!me&&!dr&&t>fall+.02,ph:me?0:2.1,hit:Math.min(1,ax.h*.8*(.55+.45*Math.sin(t*50))),go:ax.s,ax}};
 const o=ours,O=o=='w'?'b':'w',r=[mk(SPEC.duo[1],false,R,L,A[O]),mk(SPEC.duo[0],true,L,R,A[o])];if(r[0].go>r[1].go)r.reverse();r.ev=ev.map(e=>({...e,d:e.c=='w'?1:-1}));r.t=t;r.F=fall;r.dr=dr;r.gd=gd;r.sv=sv;return r}
// White always stands on the left facing right, Black on the right facing left. The art files are saved that way: NAME_white faces right, NAME_black faces left
// every capture is a blow from one giant to the other. The better the capture the bigger the blow, and the piece that takes picks the weapon: pawn, knight, king swing; bishop and queen fire; rook slams the ground
const VAL={p:.12,n:.42,b:.42,r:.7,q:1},KIND={p:0,n:0,k:0,b:1,q:1,r:2};
const later=(m,i)=>{const g=(M[i+1]?M[i+1][0]:END)-m[0];return m.mate?Math.max(.3,Math.min(1.5,g-1.1)):m.lvl==2&&fxo(m)&&g>2?1.5:0};
window.finAt=()=>SPEC.fall??(MATE?MATE.t+later(MATE.m,M.indexOf(MATE.m))+.1:1e9);
function atkAt(t){const o=[];if(RW)return o;M.forEach((m,i)=>{const a=t-m[0]-later(m,i);if(a<-.42||a>(m.mate?2:1.25))return;const g=Math.min(9,(M[i+1]?M[i+1][0]:1e9)-m[0]);let P=m.mate?1.25:m.vt?VAL[m.vt]:m.rate=='brilliant'?.8:0;if(!m.mate&&!m.vt&&m.rate!='brilliant')return;if(m.rate=='brilliant')P=Math.min(1.15,P+.35);else if(m.rate=='great')P+=.12;if(!m.mate&&g<.45)P*=.55+g;o.push({a,P,c:m.c,k:m.mate?3:KIND[m.t]??0,mate:!!m.mate,sd:(i*.37+.13)%1})});if(!MATE&&SPEC.fall!=null&&SPEC.result!='draw'){const a=t-SPEC.fall+.1;if(a>-.42&&a<2)o.push({a,P:1.25,c:SPEC.side=='b'?'b':'w',k:3,mate:true,sd:.31})}return o}
function drawDuo(A,use){const f=C.r,n=Math.hypot(f[0],f[1])||1,rx=f[0]/n,ry=f[1]/n,one=(d,dx,gh)=>{const p=use('duo');bindT(p,'uS',1,d.D.t);const X=d.x+dx;gl.uniform4f(p.u('uB'),rx*X,SG*d.y+ry*X,d.z,0);gl.uniform4f(p.u('uD'),d.w,d.h,0,0);gl.uniform2f(p.u('uE'),d.lean,d.rot*(gh<1?.55:1));for(const[k,v]of[['uPow',d.pow],['uDim',d.dim],['uDis',d.dis],['uSide',d.s],['uPh',d.ph],['uHit',d.hit],['uGh',gh],['uGd',d.gd||0],['uSv',d.sv||0]])gl.uniform1f(p.u(k),v);gl.bindVertexArray(G.vao);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)};
 const quad4=(kd,a,pw,sd)=>{const p=use('atk');gl.uniform4f(p.u('uB'),0,SG*10.6,-.6,0);for(const[k,v]of[['uS',1],['uA',a],['uPw',pw],['uKd',kd],['uSd',sd]])gl.uniform1f(p.u(k),v);gl.bindVertexArray(G.vao);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)};
 if(A.gd>.01)quad4(4,clamp((A.t-A.F-.62)/1.1),A.gd,0);if(A.sv>.01)quad4(4,clamp((A.t-A.F)/1.3),A.sv*.55,1);
 // blown apart: the whole character breaks into pieces that fly away from the blow
 const burst=d=>{const a=A.t-A.F;if(a>1.7)return;const nx=7,ny=11,p=use('shd'),out_=-d.s;bindT(p,'uS',1,d.D.t);const X=d.x;gl.uniform4f(p.u('uB'),rx*X,SG*(d.y-.15)+ry*X,d.z,0);gl.uniform4f(p.u('uD'),d.w,d.h,0,0);gl.uniform2f(p.u('uGr'),nx,ny);gl.uniform1f(p.u('uHo'),Math.exp(-a*3.4));gl.bindVertexArray(G.vao);const r=rng(41);
  for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const r1=r(),r2=r(),r3=r(),u=(i+.5)/nx,v=(j+.5)/ny,cx=(u-.5)*d.w-out_*-.0+out_*-1.1,cz=(1-v)*d.h-6.6,L=Math.hypot(cx,cz)||1,V=(3.2+4.6*r1)*(1.15-Math.min(.6,L/14)),k=(1-Math.exp(-a*2.6))/2.6*1.9,dx=(cx/L*V+out_*(.5+1.8*r3))*k,dz=(cz/L*V+2.6)*k-5.2*a*a,fa=clamp((1.25+r2*.45-a)/.35);if(fa<=0)continue;
   gl.uniform4f(p.u('uC'),u,v,1.05/nx,1.05/ny);gl.uniform2f(p.u('uId'),i,j);gl.uniform4f(p.u('uM'),dx,dz,(r2-.5)*13*k,0);gl.uniform1f(p.u('uFa'),fa);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)}};
 const flags=()=>{if(A.sv<.02)return;for(const d of A){const p=use('flg'),s=d.x<0?-1:1,up=ease((A.t-A.F-.25)/.6);gl.uniform4f(p.u('uB'),rx*(d.x+s*.15),SG*(d.y-1.2)+ry*(d.x+s*.15),-5.2+4.1*up,0);gl.uniform3f(p.u('uFl'),s,s*(-.10+.20*Math.sin(A.t*3.1+(s>0?1.2:0))),0);gl.uniform1f(p.u('uFa'),up);gl.uniform1f(p.u('uPh2'),s>0?2:0);gl.bindVertexArray(G.vao);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)}};
 for(const d of A)if(d.gone)burst(d);
 for(const d of A){if(d.gone)continue;if(d.go>.25){one(d,-d.s*1.5*d.go,.22*d.go);one(d,-d.s*.75*d.go,.34*d.go)}one(d,0,1)}
 for(const e of A.ev||[]){const p=use('atk');gl.uniform4f(p.u('uB'),0,SG*7.4,-.6,0);for(const[k,v]of[['uS',e.d],['uA',e.a],['uPw',Math.min(1.25,e.P)],['uKd',e.k],['uSd',e.sd]])gl.uniform1f(p.u(k),v);gl.bindVertexArray(G.vao);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)}
 flags()}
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
  const PRI={blunder:5,brilliant:6,great:4,mistake:3,inaccuracy:2,tricky:3,best:1,excellent:1},C_=[];
  M.forEach((m,i)=>{const nx=M[i+1]?M[i+1][0]:t1,g=nx-m[0],p=m.mate?9:(PRI[m.rate]||0)+(m.vt&&'qrbn'.includes(m.vt)?1.5:0)+(m.check?1:0);if(p>=1&&(i>5||p>=3))C_.push([p,m,g])});
  C_.sort((a,b)=>b[0]-a[0]||b[2]-a[2]).forEach(([p,m,g])=>{const T=m[0],[x,y]=sq(m.mate?m.K:m.to),[u,w]=sq(m.to),q=(x>0?1:-1)*SG,big=m.lvl==2,h=Math.min(m.mate?Math.max(.45,Math.min(1.05,t1-T-1.5)):big?1.05:p>=3?1.05:.85,t1-T-.1),d=m.mate?8.6:big?9:p>=3?10.4:11.8;
   add(p,T,h,L=>[[Math.max(L+.05,T-.08),mix(u,x,.4)*.92,mix(w,y,.4)*.92,d,q*.09,m.mate?.52:.58],[T+h,x*.8,y*.8,d*(m.mate?1.03:.95),q*(m.mate?.18:.13),m.mate?.46:.55]])});
  // and it leans in on what he is drawing
  const A=(s.props||[]).filter(q=>(q.p=='arrow'||q.p=='spot')&&q.b-q.a>1.1&&q.a>=t0-.2&&q.a<t1);
  A.forEach(q=>{const pts=(q.p=='arrow'?[q.from,q.to]:q.on).map(sq),x=pts.reduce((a,p)=>a+p[0],0)/pts.length,y=pts.reduce((a,p)=>a+p[1],0)/pts.length,far=q.p=='arrow'?Math.hypot(pts[0][0]-pts[1][0],pts[0][1]-pts[1][1]):0,T=q.a+.25,h=Math.min(q.b-T-.05,1.9),d=clamp(10.2+far*.55,10.2,14),z=(x>0?1:-1)*SG;
   add(.5,T,h,L=>[[Math.max(L+.05,T-.02),x*.75,y*.75,d,z*.07,.62],[T+h,x*.78,y*.78,d*.94,z*.11,.60]])});
  Z.sort((a,b)=>a.T-b.T);K.push([k?e.t0-1:0,...WD]);Z.forEach((z,i)=>{const L=()=>K[K.length-1][0];if(z.a>L())K.push([z.a,...WD]);for(const p of z.f(L()))K.push(p);const nx=Z[i+1];if(!nx||nx.a>z.b-.05)K.push([z.b,...WD])});out.zooms=(out.zooms||0)+Z.length;(out.zt=out.zt||[]).push(...Z.map(z=>+z.T.toFixed(2)));
  {const L=K[K.length-1];K.push([Math.max(L[0]+.1,t1+1),...(L[0]>t1-.4?L.slice(1):WD)])}
  out.hits.push(...HIT.map((h,i)=>[h[0],h[1],h[3],M[i]&&M[i].v?1:0]));out.rates.push(...M.filter(m=>m.rate).map(m=>[m[0],m.rate]));if(s.duo)M.forEach((m,i)=>{const d=m.mate||m.lvl==2&&(m.vt||m.rate=='brilliant')?later(m,i):0;if(d>.4)out.hits.push([m[0]+d,.6,2,1])});out.hits.sort((a,b)=>a[0]-b[0]);if(MATE)out.mate.push(MATE.t);moves+=M.length;if(s.duo&&s.fall!=null&&k==s.segs.length-1){out.hits.push([s.fall,.9,2,1]);out.hits.sort((a,b)=>a[0]-b[0])}SPEC.eval=s.eval;CALL.push(...(s.calls||[]).map(c=>c.slice()));L.push([k?e.t0:0,save()])});
 GS={L,stop:s.stop};now=null;setWorld(s.world||'creator');segAt(0);return{END:s.stop,moves,zooms:out.zt,hits:out.hits,rates:out.rates,fx:{mate:out.mate,rewind:s.segs.filter(e=>e.back).map(e=>[e.t0,e.t0+e.back.d])}}}}
function segAt(T){let i=GS.L.length-1;while(i&&T<GS.L[i][0]-1e-6)i--;load(GS.L[i][1]);END=GS.stop}
// he jumps back to an earlier position: the moves run backwards on the board, with the tape rewind look. seg.back={seg,a,b,d}: undo moves a..b+1 of that stretch in d seconds
let RT_=null;const rtime=t=>RT_==null?t:RT_;
{const r0=renderAt,c0=cam,d0=draw,m0=maskAll,o0=text,WD=()=>[0,.1*SG,17.2,0,.8];
 cam=t=>{if(!RW)return c0(t);const k=K.splice(0);K.push([-1,...WD()],[1e9,...WD()]);c0(RW.T);K.length=0;K.push(...k)};
 draw=t=>d0(RW?RW.t:t);maskAll=t=>m0(RW?RW.t:t);
 renderAt=T=>{RW=null;if(GS){segAt(T);const e=SPEC.segs.find(e=>e.back&&T>=e.t0&&T<e.t0+e.back.d);if(e){const b=e.back,n=b.a-b.b,p=(T-e.t0)/b.d*n,i=Math.min(n-1,p|0);load(GS.L[b.seg][1]);END=GS.stop;const m=M[b.a-1-i];RW={T,t:mix(m[0]-.001,m[0]-m.D,ease(p-i))}}}const r=r0(T);RW=null;return r};
 // who is playing, with ratings: up whenever the board is
 const PW=492,PH=76,PC=document.createElement('canvas');PC.width=PW+20;PC.height=PH+20;
 const plate=(x,Y,nm,elo,c,i,hue)=>{const w=PW,h=PH,ac=hue||(i?'#c4cdd0':AC);g.shadowBlur=0;g.beginPath();g.roundRect(x,Y,w,h,16);g.fillStyle='#070b0dea';g.fill();g.lineWidth=4;g.strokeStyle=ac;g.stroke();
  g.beginPath();g.arc(x+36,Y+h/2,14,0,7);g.fillStyle=c=='w'?'#fff':'#0a0c0e';g.fill();g.lineWidth=4;g.strokeStyle=hue||'#fff';g.stroke();g.textBaseline='middle';g.textAlign='right';g.font='900 38px Disp';g.fillStyle=ac;g.fillText(elo,x+w-20,Y+h/2+2);let z=38;do g.font=`900 ${z--}px Disp`;while(g.measureText(nm).width>w-180);g.textAlign='left';g.fillStyle=hue||'#fff';g.fillText(nm,x+64,Y+h/2+2)};
 text=t=>{o0(t);const P2=SPEC&&SPEC.plates;if(!P2||window.NOPLATE||faceAt(t))return;const Y=212,F=SPEC.duo?finAt():1e9,a=t-F,dr=SPEC.result=='draw',me=SPEC.side=='b'?'b':'w';g.save();g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;
  const Q=[...P2].sort((a,b)=>(a[2]=='b')-(b[2]=='b')).map((q,i)=>[...q,i]).sort((x,y)=>(x[2]==me)-(y[2]==me));
  for(const[nm,elo,c,i]of Q){const x=40+i*(PW+16);if(a<.02){plate(x,Y,nm,elo,c,i);continue}
   if(dr){plate(x,Y,nm,elo,c,i,a>.35?'#eef3f5':0);if(i==Q[1][3]&&a>.45){const k=ease((a-.45)/.55),z=a-1.05,sh=z>0?Math.sin(z*13)*17*Math.exp(-Math.max(0,z-1.1)*2.2):0;shakeHands(g,W/2,640+sh,1.3,Math.min(1,(a-.45)/.2),k)}continue}
   if(c==me){const k=ease((a-.5)/.7),z=1+.42*k+.10*Math.exp(-Math.max(0,a-1.15)*7)*(a>1.15?1:0),X=mix(x+PW/2,W/2,k),on=a>.72;g.save();g.translate(X,mix(Y+PH/2,668,k)-Math.sin(k*Math.PI)*60);g.scale(z,z);if(on){g.shadowColor='#ffff00';g.shadowBlur=30;g.fillStyle='#ffff00';g.globalAlpha=.55;g.beginPath();g.roundRect(-PW/2,-PH/2,PW,PH,16);g.fill();g.globalAlpha=1;g.shadowBlur=0}plate(-PW/2,-PH/2,nm,elo,c,i,on?'#ffff00':0);
     if(on){const q=((a-.72)/1.0);if(q<1){g.save();g.beginPath();g.roundRect(-PW/2,-PH/2,PW,PH,16);g.clip();g.globalAlpha=.75*(1-q);g.fillStyle='#ffff00';g.transform(1,0,-.5,1,0,0);g.fillRect(-PW/2-60+q*(PW+160),-PH/2,64,PH);g.restore()}}g.restore();continue}
   // the loser's name breaks with him
   if(a>1.35)continue;{const k0=swap(PC.getContext('2d'));g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,PC.width,PC.height);g.globalAlpha=1;plate(10,10,nm,elo,c,i);swap(k0)}
   const nx=11,ny=3,r=rng(77),J=[...Array((nx+1)*(ny+1))].map((_,q)=>{const u=q%(nx+1),v=q/(nx+1)|0;return[(u+(u%nx?(r()-.5)*.75:0))*PC.width/nx,(v+(v%ny?(r()-.5)*.7:0))*PC.height/ny]});
   for(let v=0;v<ny;v++)for(let u=0;u<nx;u++)for(const T of[[0,1,2],[1,3,2]]){const id=[v*(nx+1)+u,v*(nx+1)+u+1,(v+1)*(nx+1)+u,(v+1)*(nx+1)+u+1],q=T.map(e=>J[id[e]]),mx=(q[0][0]+q[1][0]+q[2][0])/3,my=(q[0][1]+q[1][1]+q[2][1])/3,r1=r(),r2=r(),r3=r(),k=(1-Math.exp(-a*3))/3*2.2,dx=((mx/PC.width-.5)*620+(i?1:-1)*(120+260*r1)+(r2-.5)*200)*k,dy=((my/PC.height-.5)*340-190*r3-60)*k+900*a*a;
     g.save();g.globalAlpha=clamp((1.0+r3*.35-a)/.35);g.translate(x-10+mx+dx,Y-10+my+dy);g.rotate((r1-.5)*16*k);g.beginPath();q.forEach((e,j)=>j?g.lineTo(e[0]-mx,e[1]-my):g.moveTo(e[0]-mx,e[1]-my));g.closePath();g.save();g.clip();g.drawImage(PC,-mx,-my);g.restore();g.lineWidth=2.5;g.strokeStyle='#fff';g.stroke();g.restore()}}
  g.restore()}}
function shakeHands(c,x,y,s,a,k){ // two gauntlets meeting: k 0..1 how far they have closed
 c.save();c.translate(x,y);c.scale(s,s);c.globalAlpha=a;c.lineJoin=c.lineCap='round';
 const o=(1-k)*150,L='#ffffff',D='#7f8b97',N='#0c1218';
 const P=(p,f,w=7)=>{const q=new Path2D(p);c.lineWidth=w;c.strokeStyle=N;c.stroke(q);c.fillStyle=f;c.fill(q)};
 const G=(a,b)=>{const g=c.createLinearGradient(0,-60,0,70);g.addColorStop(0,a);g.addColorStop(1,b);return g};
 const l=G('#ffffff','#b9c6d2'),d=G('#9aa7b4','#4b5763');
 // far hand (right): palm and forearm
 c.save();c.translate(o,0);
 P('M250 -34 L118 -30 L118 46 L250 58 Z',d);P('M128 -44 L150 -46 L154 60 L130 58 Z',G('#c9d4de','#6d7a87'));
 P('M124 -30 C92 -44 52 -46 22 -34 L-26 -14 C-40 -8 -34 12 -18 12 C0 12 16 2 28 0 L64 30 C84 46 104 44 122 42 Z',d);c.restore();
 // near hand (left): forearm, palm, fingers over the back of the other
 c.save();c.translate(-o,0);
 P('M-250 -44 L-118 -36 L-118 44 L-250 46 Z',l);P('M-130 -52 L-152 -54 L-154 54 L-130 52 Z',G('#ffffff','#9fb0bf'));
 P('M-124 -34 C-96 -46 -60 -44 -38 -36 L-14 -26 C-34 -14 -42 4 -28 14 C-14 22 4 12 22 4 L70 40 C80 50 68 64 56 56 L50 52 C56 66 40 76 28 66 L22 62 C24 76 6 82 -4 72 L-10 66 C-14 78 -30 76 -38 68 L-78 38 C-94 40 -110 40 -124 38 Z',l);
 c.lineWidth=5;c.strokeStyle=N;c.stroke(new Path2D('M50 52 L26 32 M22 62 L2 42 M-10 66 L-24 52'));c.restore();
 if(k>.98){c.strokeStyle=L;c.lineWidth=8;for(const r of[-2.2,-1.57,-.94]){c.beginPath();c.moveTo(Math.cos(r)*72,Math.sin(r)*62-6);c.lineTo(Math.cos(r)*104,Math.sin(r)*92-6);c.stroke()}}
 c.restore()}
