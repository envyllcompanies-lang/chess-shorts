"""python3 view.py NAME : would a viewer think something is wrong? Looks through the camera ten times a second at games/NAME.json. No render needed, so run it before every render.
It checks what a person sees: is the whole board there, is the start shown whole and labeled, is a piece cut off, is the move on screen, are signs up long enough."""
import json,sys,make,numpy as np
from playwright.sync_api import sync_playwright
JS='''h=>{const R=[],q=(x,y,z=0)=>{const b=pr(x,y,z);return b?[b[0],b[1]-40]:[9999,9999]};for(let t=.1;t<h.stop-.3;t+=.1){if(h.hid.some(f=>t>=f[0]&&t<f[1]))continue;cam(t);const p=[];for(const k of P){if(k.dead&&t>k.dead)continue;const s=posOf(k,t);p.push(q(s[0],s[1],.35))}
 let m=null;for(const k of M)if(t>=k[0]&&t<k[0]+.6)m=k;const z=m?sq(m.to):null;R.push({t,c:[q(-4,-4),q(4,-4),q(4,4),q(-4,4)],p,m:z?q(z[0],z[1],.3):null})}return R}'''
def look(n):
    spec=json.load(open(f'games/{n}.json'));E=spec.get('edit') or {}
    hid=[(f['a'],f['b']) for f in E.get('faces',[])]+[(f['a'],f['b']) for f in E.get('fx',[]) if f['k']=='card']+[tuple(f[:2]) for f in spec.get('face',[])]
    with sync_playwright() as p:b,g,i=make.page(p,dict(spec,_r=(-1,-1)));R=g.evaluate(JS,dict(stop=spec.get('stop') or i['END'],hid=hid));first=g.evaluate('M[0][0]');b.close()
    return spec,E,R,first
if __name__=='__main__':
    spec,E,R,first=look(sys.argv[1]);ins=lambda q,m=8:m<=q[0]<=1080-m
    whole=np.array([all(ins(c,0) for c in r['c']) for r in R]);cut=np.array([sum(not ins(q,28) for q in r['p']) for r in R]);low=np.array([sum(q[1]>1415 for q in r['p']) for r in R]);bad=0
    def say(ok,t,h=''):
        global bad;bad+=not ok;print(('ok  ' if ok else 'FIX ')+t+('' if ok else ' -> '+h))
    st=[w for w,r in zip(whole,R) if first-3<=r['t']<first];say(len(st)>=15 and np.mean(st)>.97,f'starting position shown whole before the first move ({np.mean(st) if st else 0:.0%} of the last 3 s)','all 32 pieces, straight on, at least 1.5 s')
    say(whole.mean()>=.6,f'whole board on screen {whole.mean():.0%} of the board time (at least 60%)','move the camera back')
    say((cut>0).mean()<=.35,f'a piece is cut off {(cut>0).mean():.0%} of the time (35% at most, and only in the big moments)','pull back or aim better')
    run=mx=0
    for c in cut:
        run=run+1 if c else 0;mx=max(mx,run)
    say(mx<=45,f'longest stretch with a piece cut off {mx/10:.1f} s (4.5 at most)','go back to the whole board sooner')
    say((low>0).mean()<=.12,f'a piece is behind the words {(low>0).mean():.0%} of the time (12% at most)','board too low')
    miss=[(round(r['t'],1),round(r['m'][0]),round(r['m'][1])) for r in R if r['m'] and not(ins(r['m'],30) and 230<r['m'][1]<1420)];say(not miss,f'every move lands on screen ({len(miss)} misses {miss[::3][:14]})','aim the camera at the move')
    fen=spec['segs'][0].get('fen') or spec.get('fen') or '';import re;norm='rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR'
    f0=fen.split()[0] if fen else norm;sg=[s for s in E.get('stamps',[]) if s['a']<first and s['b']>=first-.1 and s['b']-s['a']>=2.5];say(f0==norm or bool(sg),'unusual start is labeled until the first move' if f0!=norm else 'normal starting position',"put a sign up")
    sh=[s['t'] for s in E.get('stamps',[]) if s['b']-s['a']<.95];say(not sh,f'every sign is up at least a second {sh}','hold it')
    C=E.get('caps',[]);ov=[c for a,c in zip(C,C[1:]) if a[1]>c[0]+.02 or a[1]-a[0]>2.5];say(not ov,f'captions follow the voice ({len(ov)} stuck)','rebuild them from the same cuts')
    print('LOOKS RIGHT' if not bad else f'{bad} to fix');sys.exit(bad>0)
