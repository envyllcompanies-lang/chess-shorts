const gold1=t=>MATE&&!MATE.lose&&t>MATE.t;
// ---- blundering into mate: quiet, a fuse on your king, then he leaves the board
const GAG=1.4,FLY=.95;
function kingGag(t){const a=t-MATE.t,b=a-GAG;if(a<.1)return{s:1,rot:0};if(b<0){const k=a/GAG;return{s:1+.07*k+.16*Math.pow(k,6)+.03*Math.sin(a*30)*k,rot:Math.sin(a*(26+30*k))*.05*k}}return{s:1,rot:b*15,gone:b>FLY}}
{const p1=posOf;posOf=(p,t)=>{const q=p1(p,t);if(MATE&&MATE.lose&&last(p)==MATE.k&&t>MATE.t+GAG+PD*.5){const b=clamp((t-MATE.t-GAG)/FLY),k=out(b),E=flyTo();q[0]=mix(q[0],E[0],k);q[1]=mix(q[1],E[1],k);q[2]=mix(0,E[2],k)+Math.sin(b*Math.PI)*3;q[3]=0}return q}}
function flyTo(){const D=34,x=(872-W/2)/FL,y=(H*CY-590)/FL;return[0,1,2].map(i=>C.o[i]+(C.f[i]+C.r[i]*x+C.u[i]*y)*D)}
const puff=(p,R,v,al)=>{const q=g.createRadialGradient(p[0],p[1],0,p[0],p[1],R);q.addColorStop(0,`rgba(${v},${v},${v},${al})`);q.addColorStop(1,`rgba(${v},${v},${v},0)`);g.fillStyle=q;g.fillRect(p[0]-R,p[1]-R,2*R,2*R)};
function gag(t){const a=t-MATE.t,b=a-GAG,[x,y]=sq(MATE.k);if(a<0)return;g.save();g.strokeStyle=g.fillStyle='#fff';g.lineCap='round';
 if(b<0){const p=pr(x,y,HGT.k*kingGag(t).s*.93);if(p){const S=FL/p[2],k=clamp(a/GAG),at=u=>[p[0]+Math.sin(u*2.6)*S*.26*u,p[1]-u*S*.75];g.lineWidth=S*.05;g.strokeStyle='#ddd';g.beginPath();g.moveTo(p[0],p[1]);for(let u=0;u<=1-k;u+=.05)g.lineTo(...at(u));g.stroke();const e=at(1-k),r=rng(t*30|0);g.globalCompositeOperation='lighter';puff(e,S*.34*(.8+.4*r()),255,1);g.strokeStyle='#fff';for(let i=0;i<11;i++){const A=r()*6.283,l=S*(.12+r()*.36);g.lineWidth=3+r()*3;g.beginPath();g.moveTo(e[0]+Math.cos(A)*l*.4,e[1]+Math.sin(A)*l*.4);g.lineTo(e[0]+Math.cos(A)*l,e[1]+Math.sin(A)*l);g.stroke()}
   if(Math.sin(38*Math.pow(k,2.6))>.35)puff([p[0],p[1]+S*.6],S*.95,255,.5)}}
 else{const E=flyTo(),P=u=>{const k=out(u);return pr(mix(x,E[0],k),mix(y,E[1],k),mix(0,E[2],k)+Math.sin(u*Math.PI)*3+.6)},r=rng(9);
  if(b>PD)for(let i=0;i<26;i++){const u=i/26,age=b-u*FLY,rr=r();if(age<0||age>1.5)continue;const p=P(u);if(p)puff(p,Math.max(5,FL/p[2]*(.28+rr*.2)*(1+age*1.6)),190,.5*(1-age/1.5))}
  if(b>.3)for(let i=0;i<7;i++){const k=(b*.7+i/7)%1,p=pr(x+Math.sin(i*2.1+b)*.16,y,k*1.9);if(p)puff(p,FL/p[2]*(.13+k*.32),150,.42*(1-k))}
  const d=b-FLY;if(d>0&&d<.6){const p=pr(...E);if(p){const k=Math.sin(d/.6*Math.PI),R=150*k;g.globalCompositeOperation='lighter';g.fillStyle='#fff';g.translate(p[0],p[1]);g.rotate(d*1.4);for(const[L,w]of[[R,9],[R*.55,7]]){for(let i=0;i<4;i++){g.rotate(Math.PI/2);g.beginPath();g.moveTo(0,-w*k);g.lineTo(L,0);g.lineTo(0,w*k);g.fill()}g.rotate(Math.PI/4)}}}}
 g.restore()}
function goldRain(t){const a=t-MATE.t-PD,r=rng(77),fc=CS&&giant();g.save();g.fillStyle='#fff';for(let i=0;i<(t-MATE.t<2.2?120:40);i++){const x=r()*15-7.5,y=r()*13-6,v=1+r()*1.5,s=r()*9,w=r(),z=8.5-((a*v+s)%9),q=pr(x+Math.sin(t*1.5+i)*.35,y,z);if(!q||q[2]<2||fc&&Math.hypot(q[0]-fc.x,(q[1]-fc.y+fc.h*.74)*.9)<fc.h*.3)continue;const S=FL/q[2]*(.05+w*.06),f=Math.cos(t*(3+w*5)+i);g.globalAlpha=(.45+.55*Math.abs(f))*Math.min(1,a*1.5);g.save();g.translate(q[0],q[1]);g.rotate(i+t*(w-.5)*3);g.scale(1,.25+.75*Math.abs(f));g.fillRect(-S,-S*.7,2*S,1.4*S);g.restore()}g.restore()}
