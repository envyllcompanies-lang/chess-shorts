// tiny chess rules: SAN -> moves, legality, check, mate
const F='abcdefgh';
function newBoard(){const b={};[...F].forEach((f,i)=>{const t='rnbqkbnr'[i];b[f+1]='w'+t;b[f+2]='wp';b[f+7]='bp';b[f+8]='b'+t});return b}
const at=(s,dx,dy)=>{const f=s.charCodeAt(0)-97+dx,r=+s[1]+dy;return f<0||f>7||r<1||r>8?null:F[f]+r};
const DG=[[1,1],[1,-1],[-1,1],[-1,-1]],OR=[[1,0],[-1,0],[0,1],[0,-1]],KN=[[1,2],[2,1],[-1,2],[-2,1],[1,-2],[2,-1],[-1,-2],[-2,-1]];
function reach(b,s,ep,att){const[c,t]=b[s],o=[],push=q=>{if(q&&(!b[q]||b[q][0]!=c||att))o.push(q)};
 if(t=='p'){const d=c=='w'?1:-1;if(!att){const a=at(s,0,d);if(a&&!b[a]){o.push(a);const z=at(s,0,2*d);if(+s[1]==(c=='w'?2:7)&&!b[z])o.push(z)}}for(const x of[-1,1]){const q=at(s,x,d);if(q&&(att||(b[q]&&b[q][0]!=c)||q==ep))o.push(q)}return o}
 if(t=='n'||t=='k'){for(const[x,y]of t=='n'?KN:[...DG,...OR])push(at(s,x,y));return o}
 for(const[x,y]of t=='b'?DG:t=='r'?OR:[...DG,...OR])for(let q=at(s,x,y);q;q=at(q,x,y)){push(q);if(b[q])break}return o}
const attacked=(b,s,by)=>Object.keys(b).some(q=>b[q][0]==by&&reach(b,q,null,true).includes(s));
const king=(b,c)=>Object.keys(b).find(s=>b[s]==c+'k'),opp=c=>c=='w'?'b':'w';
function apply(b,m){const n={...b};if(m.vs)delete n[m.vs];delete n[m.from];n[m.to]=m.promo?m.c+m.promo:b[m.from];if(m.rook){n[m.rook[1]]=n[m.rook[0]];delete n[m.rook[0]]}return n}
function mk(b,s,q,ep){const c=b[s][0],t=b[s][1];return{c,t,from:s,to:q,vs:b[q]?q:(t=='p'&&q==ep?q[0]+s[1]:null)}}
const legal=(b,m)=>{const n=apply(b,m);return!attacked(n,king(n,m.c),opp(m.c))};
function anyLegal(b,c,ep){return Object.keys(b).some(s=>b[s][0]==c&&reach(b,s,ep).some(q=>legal(b,mk(b,s,q,ep))))}
function fenBoard(f){const b={};f.split(' ')[0].split('/').forEach((row,i)=>{let x=0;for(const ch of row)if(+ch)x+=+ch;else b[F[x++]+(8-i)]=(ch==ch.toUpperCase()?'w':'b')+ch.toLowerCase()});return b}
function parseGame(txt,b0,c0){let b={...(b0||newBoard())},ep=null,c=c0||'w';const out=[];for(let san of txt.replace(/\d+\.+/g,' ').trim().split(/\s+/).filter(Boolean)){const z=san.replace(/[+#!?]/g,'');let m;
  if(/^O-O$/.test(z)&&c0&&b['h'+(c=='w'?1:8)]!=c+'r'&&b['f'+(c=='w'?1:8)]==c+'r'){const r=c=='w'?1:8;m={c,t:'k',from:'e'+r,to:'g'+r,castle:'k'}}else if(/^O-O/.test(z)){const r=c=='w'?1:8,l=z=='O-O-O';m={c,t:'k',from:'e'+r,to:(l?'c':'g')+r,rook:l?['a'+r,'d'+r]:['h'+r,'f'+r],castle:l?'q':'k'};if(b[m.from]!=c+'k'||b[m.rook[0]]!=c+'r')throw Error('bad castle '+san)}
  else{const k=z.match(/^([KQRBN])?([a-h])?([1-8])?x?([a-h][1-8])(?:=([QRBN]))?$/);if(!k)throw Error('cannot read '+san);const t=(k[1]||'P').toLowerCase();
   const L=Object.keys(b).filter(s=>b[s]==c+t&&(!k[2]||s[0]==k[2])&&(!k[3]||s[1]==k[3])&&reach(b,s,ep).includes(k[4])&&legal(b,mk(b,s,k[4],ep)));if(L.length!=1)throw Error(`${san}: ${L.length} matching pieces`);m=mk(b,L[0],k[4],ep);if(k[5])m.promo=k[5].toLowerCase()}
  m.san=san;ep=m.t=='p'&&Math.abs(m.to[1]-m.from[1])==2?m.from[0]+(+m.from[1]+ +m.to[1])/2:null;m.vt=m.vs?b[m.vs][1]:null;b=apply(b,m);c=opp(c);m.check=attacked(b,king(b,c),opp(c));m.over=!anyLegal(b,c,ep);m.mate=m.check&&m.over;if(/#/.test(san)!=m.mate)throw Error(san+' mate mark does not match the board');
  if(m.mate){const K=king(b,c);m.K=K;m.esc=[...DG,...OR].map(d=>at(K,...d)).filter(s=>s&&!b[s])}out.push(m)}return out}
if(typeof module!='undefined')module.exports={parseGame,fenBoard};
