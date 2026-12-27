"""python3 kit.py -> out/kit/profile.png (1024, safe inside the round crop) and out/kit/banner.png (2560x1440, everything inside YouTube's phone safe area)"""
import re,cover
from playwright.sync_api import sync_playwright
A=lambda c,m,k:cover.art(c,m,k)
css="*{margin:0;box-sizing:border-box}body{overflow:hidden;background:#000;position:relative}img{position:absolute}.r{position:absolute;inset:-900px;background:repeating-conic-gradient(from 4deg at 50% YY,#0b5a63 0 7deg,#02181c 7deg 15deg)}"
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport=dict(width=1024,height=1024))
    g.set_content(f"<style>{css.replace('YY','48%')}.v{{position:absolute;inset:0;background:radial-gradient(circle at 50% 46%,#6ff0e688 0,#6ff0e622 40%,#0000 62%),radial-gradient(circle,#0000 58%,#000c 74%)}}</style><div class=r></div><div class=v></div><img src='{A('pawn','rage','MINT')}' style='height:1360px;left:50%;top:95px;transform:translateX(-50%);filter:drop-shadow(0 0 7px #fff) drop-shadow(0 0 46px #6ff0e6)'>")
    g.wait_for_timeout(300);g.screenshot(path='out/kit/profile.png')
    g=b.new_page(viewport=dict(width=2560,height=1440));H=dict(rook=330,knight=360,king=420,pawn=300,queen=405,bishop=385);X=dict(rook=630,knight=860,king=1080,pawn=1290,queen=1500,bishop=1700);M=dict(rook='rage',knight='calm',king='calm',pawn='rage',queen='calm',bishop='calm')
    im=''.join(f"<img src='{A(c,M[c],'MINT')}' style='height:{H[c]}px;left:{X[c]+110}px;bottom:{1440-932}px;transform:translateX(-50%);filter:drop-shadow(0 0 3px #fff) drop-shadow(0 0 24px #6ff0e6)'>" for c in H)
    sq=''.join(f"<div style='position:absolute;left:{i*160}px;top:932px;width:160px;height:34px;background:{'#b9bec4' if i%2 else '#14171b'}'></div>" for i in range(16))
    g.set_content(f"<style>{css.replace('YY','50%')}.v{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 50%,#6ff0e655 0,#6ff0e611 40%,#0000 60%),linear-gradient(#000d 0,#0000 40%,#0000 62%,#000d)}}</style><div class=r></div><div class=v></div>{im}{sq}<div style='position:absolute;left:0;top:926px;width:2560px;height:8px;background:#35d6d6;box-shadow:0 0 40px #35d6d6'></div><div style='position:absolute;left:0;top:966px;width:2560px;height:500px;background:#040809'></div>")
    g.wait_for_timeout(300);g.screenshot(path='out/kit/banner.png');b.close()
