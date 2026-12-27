// Giant ghost dragon: built every frame along a flight path, drawn with scan-line shading. Roars and glows on big moves, faces the camera on mate.
const DRG=(()=>{const add=(a,b,k=1)=>[a[0]+b[0]*k,a[1]+b[1]*k,a[2]+b[2]*k],sub=(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],X=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],nm=a=>{const l=Math.hypot(...a)||1;return[a[0]/l,a[1]/l,a[2]/l]},mx=(a,b,k)=>a.map((v,i)=>mix(v,b[i],k));
 const fly=a=>[8*Math.sin(a),12.5*SG+4.5*Math.cos(a)*SG,4.4+1.5*Math.sin(2*a+.7)];
 // rearing up behind the board, looking at the viewer. s = distance back from the head
 const face=(s,t)=>{const k=s/3.4;return[Math.sin(k*1.15)*2.6*Math.min(1,s*.5)+Math.sin(t*.9-s*.35)*.35,(6.9+s*.72+Math.max(0,s-3)*.5)*SG,2.75+Math.sin(t*1.3)*.15+1.7*Math.pow(ease((s-1.2)/4.5),1)-Math.max(0,s-6.5)*.7+Math.max(0,s-13)*1.05]};
 let vb,vao,n=0;
 function build(t,roar,fc){const A=[],tri=(a,b,c,na,nb,nc,ua,ub,uc,k)=>{A.push(...a,...na,...ua,k,...b,...nb,...ub,k,...c,...nc,...uc,k)};
  const N=96,Ln=25,ds=Ln/N,a0=t*.5+.6,pt=[];let a=a0,p=fly(a);// walk back along the path by distance
  for(let i=0;i<=N;i++){const f=fc>0?face(i*ds,t):p;pt.push(fc>0?mx(p,f,fc):p);if(i<N){let st=0;while(st<ds){const q=fly(a-.012);st+=Math.hypot(...sub(q,p));p=q;a-=.012}}}
  const w=pt.map((q,i)=>{const s=i*ds,v=Math.sin(s*.9-t*4.2)*.28*Math.min(1,s/4);return add(q,[v*.4,0,v])});
  const rad=s=>{const k=s/Ln;return .78*(k<.05?mix(.62,.72,k/.05):k<.3?mix(.72,1.12,(k-.05)/.25):Math.pow(1-(k-.3)/.7,.8)*1.12+.02)};
  const fr=w.map((q,i)=>{const T=nm(sub(w[Math.max(0,i-1)],w[Math.min(N,i+1)]));let S=nm(X(T,[0,0,1]));const U=X(S,T);return{q,T,S,U,r:rad(i*ds)}});
  const M0=18;for(let i=0;i<N;i++){const f=fr[i],h=fr[i+1];for(let j=0;j<M0;j++){const v=(f,j)=>{const b=j/M0*6.2832,c=Math.cos(b),s=Math.sin(b),n=[0,1,2].map(k=>f.S[k]*c+f.U[k]*s);return[add(f.q,n,f.r*(s<-.3?.9:1)),n]};const[a,na]=v(f,j),[b,nb]=v(f,j+1),[c,nc]=v(h,j+1),[d,nd]=v(h,j);const u=(i,j)=>[i*ds,j/M0];tri(a,b,c,na,nb,nc,u(i,j),u(i,j+1),u(i+1,j+1),0);tri(a,c,d,na,nc,nd,u(i,j),u(i+1,j+1),u(i+1,j),0)}}
  // back fins, side fins and tail
  for(let i=5;i<N-2;i+=2){const f=fr[i],h=fr[Math.min(N,i+3)],H=f.r*(i<14?1.25:1)*(.8+.3*Math.sin(i));const a=add(f.q,f.U,f.r*.85),b=add(h.q,h.U,h.r*.85),c=add(add(h.q,h.U,f.r+H),f.T,-ds*2.2);tri(a,b,c,f.S,f.S,f.S,[0,0],[1,0],[.5,1],1);tri(a,c,b,f.S,f.S,f.S,[0,0],[.5,1],[1,0],1)}
  for(const i of[14,46])for(const sd of[-1,1]){const f=fr[i],fl=Math.sin(t*3.2+i)*.5;for(let k=0;k<6;k++){const r=q=>{const an=-.4+q*.24;return add(add(add(f.q,f.S,sd*(f.r*.8+Math.cos(an)*(2.5-q*.12))),f.T,-Math.sin(an)*2.4),f.U,fl*1.2)},o=add(f.q,f.S,sd*f.r*.7);tri(o,r(k),r(k+.94),f.U,f.U,f.U,[.5,0],[0,1],[1,1],1)}}
  // head: lofted skull and jaw
  const h=fr[0],F=h.T,R=h.S,U=h.U,o=h.q,at=(x,y,z)=>add(add(add(o,F,x),R,y),U,z);
  const loft=(sec,jaw,kd)=>{const K=14,ca=Math.cos(jaw),sa=Math.sin(jaw),P=(c,j)=>{const b=j/K*6.2832,y=Math.cos(b)*c[1],z0=Math.sin(b),z=c[3]+(z0>0?z0*c[2]:z0*c[4]),x=c[0];return at(x*ca-z*sa*0,y,z-x*sa)};for(let i=0;i<sec.length-1;i++)for(let j=0;j<K;j++){const a=P(sec[i],j),b=P(sec[i],j+1),c=P(sec[i+1],j+1),d=P(sec[i+1],j);let nn=nm(X(sub(b,a),sub(d,a)));const mid=mx(a,c,.5),cn=at((sec[i][0]+sec[i+1][0])/2*ca,0,(sec[i][3]+sec[i+1][3])/2-(sec[i][0]+sec[i+1][0])/2*sa);if(dot(nn,sub(mid,cn))<0)nn=nn.map(v=>-v);tri(a,b,c,nn,nn,nn,[i,j/K],[i,j/K],[i+1,j/K],kd);tri(a,c,d,nn,nn,nn,[i,j/K],[i+1,j/K],[i+1,j/K],kd)}};
  loft([[-.5,.5,.5,0,.4],[.1,.8,.62,.05,.3],[.6,.86,.62,.1,.22],[1.05,.7,.5,.08,.16],[1.6,.5,.32,.02,.12],[2.2,.44,.28,.0,.1],[2.7,.36,.27,.0,.1],[2.95,.12,.1,.02,.04]],-.05*roar,2);
  const J=.10+.62*roar;loft([[-.1,.6,.1,-.3,.32],[.5,.66,.06,-.26,.3],[1.2,.46,.05,-.2,.22],[2,.34,.05,-.17,.16],[2.5,.26,.05,-.15,.13],[2.7,.06,.02,-.14,.05]],J,2);
  const cone=(b,tip,r,kd,m=6)=>{const T=nm(sub(tip,b)),S=nm(X(T,[.3,.5,.81])),V=X(S,T);for(let i=0;i<m;i++){const g=q=>{const c=Math.cos(q/m*6.2832),s=Math.sin(q/m*6.2832);return[0,1,2].map(k=>S[k]*c+V[k]*s)},n0=g(i),n1=g(i+1);tri(add(b,n0,r),add(b,n1,r),tip,n0,n1,n0,[0,0],[0,0],[0,1],kd)}};
  for(let i=0;i<7;i++)for(const s of[-1,1]){const x=1.0+i*.27,l=i==5?.5:.24+.1*(i%2),y=s*(.5-i*.02);cone(at(x,y*.86,-.06),at(x+.05,y*.8,-.06-l),.07,3,4);const c=Math.cos(J),q=Math.sin(J),x2=x-.1;cone(at(x2*c,y*.66,-.12-x2*q),at(x2*c+.1,y*.62,-.12-x2*q+l*.85),.06,3,4)}
  for(const s of[-1,1]){let p0=at(.05,s*.5,.45),r=.3;for(let i=0;i<5;i++){const k=(i+1)/5,p1=at(.05-k*2.3,s*(.5+k*.75),.45+Math.sin(k*2.4)*.95);cone(p0,add(p1,sub(p1,p0),.25),r,2,7);p0=p1;r*=.78}for(let i=0;i<4;i++)cone(at(-.15-i*.1,s*.72,.25-i*.3),at(-1.1-i*.05,s*(1.25+.12*Math.sin(t*4+i)),.45-i*.42),.13,1,4);
   cone(at(2.6,s*.3,.05),at(3.1,s*(1.6+.2*Math.sin(t*2)),-.3+.4*Math.sin(t*2.6)),.045,1,4);
   const e=at(.98,s*.63,.34),n=nm(add(add(R.map(v=>v*s),F,.75),U,.35)),a=nm(X(n,U)),b=X(a,n);for(let i=0;i<14;i++){const g=q=>add(add(add(e,n,.09),a,Math.cos(q/14*6.2832)*.27),b,Math.sin(q/14*6.2832)*.17),c=q=>[Math.cos(q/14*6.2832),Math.sin(q/14*6.2832)];tri(add(e,n,.1),g(i),g(i+1),n,n,n,[0,0],c(i),c(i+1),4)}
   const b0=at(.55,s*.75,.62);cone(b0,at(1.5,s*.5,.52),.13,2,5)}
  n=A.length/9;return new Float32Array(A)}
 const P=prog(VS+`in vec3 aP;in vec3 aN;in vec2 aU;in float aS;uniform float uMir;out vec3 vp,vn;out vec2 vu;flat out int k;void main(){vec3 p=aP;if(uMir>0.)p.z=-1.2-p.z;vp=p;vn=aN;vu=aU;k=int(aS+.5);gl_Position=proj(p);}`,FS+`in vec3 vp,vn;in vec2 vu;flat in int k;uniform vec3 uO;uniform float uPow,uDark;
void main(){vec3 N=normalize(vn),V=normalize(uO-vp);float D=length(uO-vp),nv=abs(dot(N,V)),rim=pow(1.-nv,2.2);float moon=max(0.,dot(N,normalize(vec3(.3,.7,.55)))),key=max(0.,dot(N,normalize(vec3(-.5,-.6,.6))));
 float L=.05+.30*key*(k==2?1.35:1.)+.25*moon*rim+rim*(.45+uPow*.35),red=uRage*.8;
 if(k==0){float belly=smoothstep(-.35,-.6,N.z);vec2 q=vec2(vu.x*3.4,vu.y*18.);q.y+=step(1.,mod(q.x,2.))*.5;vec2 f=fract(q)-.5;float sc=length(vec2(f.x-.5,f.y));float ln=smoothstep(.09,.0,abs(sc-.62));L+=ln*(.12+uPow*.3)*(1.-belly);L*=.85+.3*h1(floor(q));float bl=smoothstep(.12,.0,abs(fract(vu.x*2.4)-.5));L+=belly*bl*.12;
  float pulse=exp(-pow(fract(vu.x*.055-uT*.7)-.5,2.)*90.);L+=(pulse*(.25+uPow)+uPow*.12)*(ln+.25);}
 else if(k==1){float ray=smoothstep(.25,.0,abs(fract(vu.x*5.)-.5));L=.10+.16*ray+.4*smoothstep(.75,1.,vu.y)+uPow*.25;}
 else if(k==2){float g=fbm(vp.xz*.35+vp.y*.2);L+=smoothstep(.03,.0,abs(g-.5))*(.12+uPow*.7);}
 else if(k==3)L=.45+.5*vu.y+.2*key;
 else{float r=length(vu);float slit=smoothstep(.20,.12,abs(vu.x)*(1.+abs(vu.y)*2.));L=mix(1.25,.02,slit)*(.85+.4*uPow);L*=smoothstep(1.05,.9,r);}
 L+=uFlash*(rim*.8+moon*.35);if(k!=4){float fog=1.-exp(-max(D-12.,0.)*.022);L=mix(L,.11,fog*.75);float lo=exp(-max(vp.z+.6,0.)*.7);L=mix(L,.12,lo*.6);}
 float dl=clamp(L*1.35+.02,0.,1.);o=vec4(dl,red,clamp(smoothstep(.10,.42,dl)*(1.-smoothstep(.75,.98,dl))*.95,0.,.95)*(1.-clamp(red,0.,1.)),1.);}`);
 return{draw(s,use4,mir){const d=s.dragon;if(!mir||!s._d){s._d=s._d||build(d.t,d.roar,d.face);if(!vb){vao=gl.createVertexArray();gl.bindVertexArray(vao);vb=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,vb);[[3,0],[3,3],[2,6],[1,8]].forEach(([z,o],i)=>{gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,z,gl.FLOAT,false,36,o*4)})}gl.bindBuffer(gl.ARRAY_BUFFER,vb);gl.bufferData(gl.ARRAY_BUFFER,s._d,gl.DYNAMIC_DRAW)}
  const p=use4(P);gl.uniform1f(p.u('uMir'),mir);gl.uniform1f(p.u('uPow'),d.pow);gl.bindVertexArray(vao);gl.drawArrays(gl.TRIANGLES,0,n)}}})();
