// Talking mouths. Nine shapes from the standard animation chart: X rest, A mbp, B teeth, C eh, D ah, E oh, F oo, G fv, H l/th
// each = [half width, opening, roundness, top teeth, tongue]
const VIS={X:[1,0,0,0,0],A:[.86,-.04,0,0,0],B:[1.02,.22,0,.9,0],C:[1,.52,.1,.5,.4],D:[1.02,1,.15,.42,.6],E:[.74,.66,.55,.2,.4],F:[.42,.42,1,0,0],G:[.84,.16,0,1.3,0],H:[.92,.58,.1,.4,1]};
function visemes(w){w=w.toLowerCase().replace(/[^a-z0-9]/g,'').replace(/^e8$/,'eeayt');const o=[];for(let i=0;i<w.length;i++){const d=w.slice(i,i+2),c=w[i];let v=null;if(/^(oo|ou|ow|ew|qu)$/.test(d)){v='F';i++}else if(/^(th|ll)$/.test(d)){v='H';i++}else if(/^(ee|ea|ie)$/.test(d)){v='B';i++}else if(/^(ai|ay|au|aw)$/.test(d)){v='D';i++}else if(/^(ch|sh|ck)$/.test(d)){v='B';i++}else if(c=='e'&&i==w.length-1&&o.length)continue;else v=/[mbp]/.test(c)?'A':/[fv]/.test(c)?'G':/[w]/.test(c)?'F':c=='l'?'H':/[a]/.test(c)?'D':/[i]/.test(c)?'D':/[e]/.test(c)?'C':/[o]/.test(c)?'E':/[u]/.test(c)?'E':/[h]/.test(c)?null:'B';if(v&&o[o.length-1]!=v)o.push(v)}
 // too many shapes looks choppy: drop plain consonants from the middle first
 for(let i=1;o.length>4&&i<o.length-1;)if(o[i]=='B')o.splice(i,1);else i++;return o.length?o:['C']}
// words = [[start, length, text]]; returns the blended shape at time t (mouth leads the sound by 0.04 s)
function shapeAt(words,t){t+=.04;const at=t=>{for(const[s,d,w]of words)if(t>=s&&t<s+d){const v=visemes(w);return VIS[v[Math.min(v.length-1,(t-s)/d*v.length|0)]]}return VIS.X};const a=[0,0,0,0,0];for(const o of[-.03,-.01,.01,.03]){const v=at(t+o);for(let i=0;i<5;i++)a[i]+=v[i]/4}return a}
// when each word is said: longer words take longer, squeezed to fit before the next line. l.w (from a real recording) wins if present
function lineT(l){if(l._t)return l._t;if(l[5])return l._t=l[1].split(' ').map((w,j)=>[...(l[5][j]||l[5][l[5].length-1]),w]);const i=CS.lines.indexOf(l),e=i<CS.lines.length-1?CS.lines[i+1][0]:CS.t.stop,ws=l[1].split(' '),d=ws.map(w=>.1+Math.min(9,w.replace(/\W/g,'').length)*.052*(1-.12*l[2])+(/[.,?!]$/.test(w)?.1:0)),sum=d.reduce((a,b)=>a+b,0),k=Math.min(1,(e-Math.max(0,l[0]))*.88/sum);let t=l[0];return l._t=ws.map((w,j)=>{const r=[t,d[j]*k*.94,w];t+=d[j]*k;return r})}
const lineWords=l=>lineT(l).filter(x=>/\w/.test(x[2]));
const loud=T=>{const e=(CS||SPEC).env;return e?e[Math.min(e.length-1,Math.max(0,T*30|0))]:null};
// pose: centre x,y, size, resting curve (smile +, frown -), squareness
const MP={calm:[320,281,60,30,0],shock:[320,300,38,-4,0],rage:[315,300,66,-15,1],despair:[317,303,58,-17,.6]};
const MC=document.createElement('canvas');MC.width=645;MC.height=790;const mx2=MC.getContext('2d');
function talkingPawn(pose,l,a){const c=mx2,ch=CS.char||'pawn',nm=chn(pose),mm=ch!='pawn'&&MOUTH[nm],sp=l[4]!='you'?shapeAt(lineWords(l),GT):VIS.X;let[w,o,r,tt,tg]=sp;let[X,Y,S,cv0,sq]=mm?[mm[0],mm[1],mm[2],0,a>.6?.5:.1]:MP[pose];const im=IM[mm?(ch=='knight'||o<=.05?nm:nm+'_bare'):'pawn_'+pose+'_bare'];if(MC.width!=im.width||MC.height!=im.height){MC.width=im.width;MC.height=im.height}const L=loud(GT);if(L!=null)o=o>0?o*(.35+1.0*L):o;
 if(L!=null&&a>.7&&l[4]!='you'&&lineWords(l).some(x=>GT>=x[0]-.03&&GT<x[0]+x[1])&&o>.05)o=Math.max(o,.3+.75*L);const big=1+.45*a,W1=S*w*(1+.12*a),op=Math.max(0,o)*S*.86*big+(a>.7&&o>.05?S*.1:0),cu=cv0*(1-Math.min(1,Math.max(0,o))*.55)*(1-r*.8);
 c.clearRect(0,0,MC.width,MC.height);c.drawImage(im,0,0);if(mm&&o<=.05)return MC;
 // blink
 const bk=(GT%3.1)<.11&&a<.6;
 c.save();c.translate(X,Y);if(mm)c.rotate(mm[3]*Math.PI/180);c.lineCap=c.lineJoin='round';const up=-op*(.34+.1*sq),dn=op*(.72-.06*sq),k=.30+.32*sq+.25*r;
 const path=()=>{c.beginPath();c.moveTo(-W1,-cu*.5);c.bezierCurveTo(-W1*(1-.1*sq),up-cu*.1+cu*.5*(op<6)-op*.12*sq,-W1*k,up+cu*.5,0,up+cu*.5);c.bezierCurveTo(W1*k,up+cu*.5,W1*(1-.1*sq),up-cu*.1+cu*.5*(op<6)-op*.12*sq,W1,-cu*.5);c.bezierCurveTo(W1*(1+.04*sq),dn*(.5+.4*sq)+cu*.4,W1*k*1.25,dn+cu*.55,0,dn+cu*.55);c.bezierCurveTo(-W1*k*1.25,dn+cu*.55,-W1*(1+.04*sq),dn*(.5+.4*sq)+cu*.4,-W1,-cu*.5);c.closePath()};
 if(op>3){c.save();c.shadowColor='rgba(0,0,0,.45)';c.shadowBlur=16;c.shadowOffsetY=3;path();c.fillStyle='#0b0b0b';c.fill();c.restore();c.save();path();c.clip();
  if(tg>.05){const q=c.createRadialGradient(0,dn+cu*.5,2,0,dn+cu*.5,W1*.72);q.addColorStop(0,'#8c8c8c');q.addColorStop(1,'#4a4a4a');c.fillStyle=q;c.beginPath();c.ellipse(0,dn+cu*.55+op*.1-op*.16*tg,W1*.6,op*.34*tg+4,0,0,7);c.fill()}
  if(tt>.05){const h=Math.min(op*.42,5+S*.2*tt);const q=c.createLinearGradient(0,up-2,0,up+h+4);q.addColorStop(0,'#c4c4c4');q.addColorStop(1,'#f2f2f2');c.fillStyle=q;c.beginPath();c.roundRect(-W1*.78,up-14+Math.min(0,cu*.2),W1*1.56,h+14+cu*.35,9);c.fill()}
  if(a>.5&&op>S*.5){c.fillStyle='#cfcfcf';c.beginPath();c.roundRect(-W1*.62,dn+cu*.5-S*.13,W1*1.24,S*.3,8);c.fill()}
  c.restore();path();c.lineWidth=5;c.strokeStyle='rgba(120,120,120,.75)';c.stroke();c.lineWidth=5;c.filter='blur(3px)';c.strokeStyle='rgba(255,255,255,.4)';c.beginPath();c.moveTo(-W1*.6,dn+cu*.5+8);c.quadraticCurveTo(0,dn+cu*.6+13,W1*.6,dn+cu*.5+8);c.stroke()}
 else{c.lineWidth=6;c.strokeStyle='#2e2e2e';c.beginPath();c.moveTo(-W1*.9,-cu*.5);c.quadraticCurveTo(0,cu*1.25,W1*.9,-cu*.5);c.stroke();c.lineWidth=4;c.filter='blur(3px)';c.strokeStyle='rgba(255,255,255,.35)';c.beginPath();c.moveTo(-W1*.6,cu*.2+8);c.quadraticCurveTo(0,cu*1.1+9,W1*.6,cu*.2+8);c.stroke()}
 c.restore();return MC}
