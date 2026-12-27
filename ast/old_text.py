import json
from playwright.sync_api import sync_playwright
import glob
L=[l.strip().strip("‘’") for l in open('/tmp/p192.txt')]
fk=glob.glob('/home/claude/ast/fnt/fontsource-kavivanar*/package/files/kavivanar-tamil-400-normal.woff2')[0];fn=glob.glob('/home/claude/ast/fnt/fontsource-noto-serif-tamil*/package/files/noto-serif-tamil-tamil-700-normal.woff2')[0]
import base64
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
css=f"@font-face{{font-family:K;src:url(data:font/woff2;base64,{b(fk)})}}@font-face{{font-family:N;font-weight:700;src:url(data:font/woff2;base64,{b(fn)})}}body{{margin:0}}"
def shot(pg,html,w,h,o):pg.set_viewport_size(dict(width=w,height=h));pg.set_content(f'<style>{css}</style>{html}');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(400);pg.screenshot(path=o)
with sync_playwright() as p:
    c=p.chromium.launch();g=c.new_page()
    T='/home/claude/ast/tx/'
    ln=''.join(f'<div>{x.rstrip(" .;").strip()}</div>' for x in L)
    shot(g,f'<div style="width:2400px;height:1800px;background:#fff;color:#000;font:700 77px/130px N;box-sizing:border-box;padding:55px 60px;white-space:nowrap;text-align:center">{ln}</div>',2400,1800,T+'stone_txt.png')
    K=['இனிய உளவாக இன்னாத கூறல்','கனியிருப்பக் காய்கவர்ந் தற்று']
    shot(g,f'<div style="width:3000px;height:330px;background:#fff;color:#000;font:400 118px/148px K;box-sizing:border-box;padding:14px 0 14px 585px;white-space:nowrap;letter-spacing:3px">'+''.join(f'<div>{x}</div>' for x in K)+'</div>',3000,330,T+'leaf_txt.png')
    shot(g,f'<div style="width:3000px;height:330px;background:#fff"></div>',3000,330,T+'leaf_no.png');shot(g,'<div style="width:2400px;height:1800px;background:#fff"></div>',2400,1800,T+'stone_no.png')
