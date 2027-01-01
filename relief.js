/* The board pieces, carved instead of flat (owner 2027-01-01: every element at the characters' quality).
   Each glyph becomes a height map (distance to its edge), then it is lit: cold key from the upper left, mint rim from the right, a tight highlight,
   and engraving lines in the half shadow, like the character art. Same outlines and sizes as before, so nothing moves on the board. */
function edt(m,w,h){const INF=1e9,f=new Float64Array(w*h);for(let i=0;i<f.length;i++)f[i]=m[i]>.5?INF:0;const n=Math.max(w,h),v=new Int32Array(n),z=new Float64Array(n+1),q=new Float64Array(n),
 run=(o,st,len)=>{for(let i=0;i<len;i++)q[i]=f[o+i*st];let k=0;v[0]=0;z[0]=-INF;z[1]=INF;for(let i=1;i<len;i++){let s;do{const r=v[k];s=(q[i]+i*i-q[r]-r*r)/(2*i-2*r)}while(s<=z[k]&&--k>-1);k++;v[k]=i;z[k]=s;z[k+1]=INF}k=0;for(let i=0;i<len;i++){while(z[k+1]<i)k++;f[o+i*st]=(i-v[k])*(i-v[k])+q[v[k]]}};
 for(let x=0;x<w;x++)run(x,w,h);for(let y=0;y<h;y++)run(y*w,1,w);for(let i=0;i<f.length;i++)f[i]=Math.sqrt(f[i]);return f}
function blur1(a,w,h,r){const t=new Float32Array(a.length),pass=(s,d,o,st,len)=>{let c=0;const g=i=>s[o+Math.max(0,Math.min(len-1,i))*st];for(let i=-r;i<=r;i++)c+=g(i);for(let i=0;i<len;i++){d[o+i*st]=c/(2*r+1);c+=g(i+r+1)-g(i-r)}};for(let k=0;k<2;k++){for(let y=0;y<h;y++)pass(a,t,y*w,1,w);for(let x=0;x<w;x++)pass(t,a,x,w,h)}return a}
/* a soft body inside the outline: a membrane blown up from the edge (Poisson), so there are no ridges */
function inflate(M,w,h){const q=3,W2=Math.ceil(w/q)+2,H2=Math.ceil(h/q)+2,m=new Uint8Array(W2*H2),u=new Float32Array(W2*H2);for(let y=1;y<H2-1;y++)for(let x=1;x<W2-1;x++){const X=Math.min(w-1,(x-1)*q+1),Y=Math.min(h-1,(y-1)*q+1);m[y*W2+x]=M[Y*w+X]>.5?1:0}
 for(let n=0;n<700;n++)for(let c=0;c<2;c++)for(let y=1;y<H2-1;y++)for(let x=1+((y+c)&1);x<W2-1;x+=2){const i=y*W2+x;if(m[i])u[i]+=1.94*(.25*(u[i-1]+u[i+1]+u[i-W2]+u[i+W2]+1)-u[i])}
 const o=new Float32Array(w*h);for(let y=0;y<h;y++)for(let x=0;x<w;x++){const fx=(x-1)/q+1,fy=(y-1)/q+1,a=Math.max(0,Math.floor(fx)),b=Math.max(0,Math.floor(fy)),p=fx-a,r=fy-b,i=b*W2+a;o[y*w+x]=q*Math.sqrt(Math.max(0,(u[i]*(1-p)+u[i+1]*p)*(1-r)+(u[i+W2]*(1-p)+u[i+W2+1]*p)*r))}return o}
function relief(s,glyph,white){const w=s.width,h=s.height,al=c=>{const d=c.getContext('2d').getImageData(0,0,w,h).data,o=new Float32Array(w*h);for(let i=0;i<o.length;i++)o[i]=d[i*4+3]/255;return o},A=al(s),G=al(glyph),
 dG=edt(G,w,h),dA=edt(A,w,h),U=inflate(G,w,h),H0=new Float32Array(w*h),dome=(d,R)=>{const k=Math.min(1,d/R);return Math.sqrt(1-(1-k)*(1-k))};
 for(let i=0;i<H0.length;i++)H0[i]=A[i]<.05?0:10*dome(dA[i],16)+(G[i]>.3?9*dome(dG[i],14)+U[i]*1.15:0);
 blur1(H0,w,h,3);const out=s.getContext('2d'),I=out.getImageData(0,0,w,h),D=I.data,nrm=(a,b,c)=>{const n=Math.hypot(a,b,c);return[a/n,b/n,c/n]},L=nrm(-.55,-.62,.56),R=nrm(.86,-.05,.32),V=nrm(L[0],L[1],L[2]+1),c8=x=>Math.max(0,Math.min(255,x*255));
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){const i=y*w+x;if(A[i]<.004)continue;const xm=x?i-1:i,xp=x<w-1?i+1:i,ym=y?i-w:i,yp=y<h-1?i+w:i,N=nrm((H0[xm]-H0[xp])*.75,(H0[ym]-H0[yp])*.75,1);
  const dif=Math.max(0,N[0]*L[0]+N[1]*L[1]+N[2]*L[2]),rim=Math.pow(Math.max(0,N[0]*R[0]+N[1]*R[1]+N[2]*R[2]),2.2),sp=Math.pow(Math.max(0,N[0]*V[0]+N[1]*V[1]+N[2]*V[2]),38),base=G[i],fall=1-.34*(y/h);
  /* engraving: lines follow the form, and only show where the light turns away */
  const ph=(y+x*.34+H0[i]*.9)/9.5,line=Math.pow(.5+.5*Math.sin(ph*6.2832),1.6),turn=Math.max(0,1-Math.abs(dif-.52)/.34),gr=((Math.sin(x*12.9898+y*78.233)*43758.5453)%1)*.035;
  let r,g,b;if(white){const k=(.50+.66*dif)*(1-.16*(y/h))*(1-.26*line*turn)+gr;r=k*.98+sp*.42+rim*.16;g=k*.99+sp*.42+rim*.30;b=k*.99+sp*.42+rim*.29}
  else{const k=(.035+.30*dif)*fall*(1-.5*line*turn)+gr*.6;r=k*.9+sp*.52+rim*.10;g=k*1.02+sp*.58+rim*.42;b=k*1.06+sp*.58+rim*.40}
  if(base<1){const e=white?(.02+.05*dif):(.10+.62*dif+.2*rim),er=e*.9,eg=e*1.0,eb=e*1.0;r=er+(r-er)*base;g=eg+(g-eg)*base;b=eb+(b-eb)*base}
  D[i*4]=c8(r);D[i*4+1]=c8(g);D[i*4+2]=c8(b)}
 out.putImageData(I,0,0)}
