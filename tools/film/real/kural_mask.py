from playwright.sync_api import sync_playwright
import cv2,numpy as np
FF=''.join(f"@font-face{{font-family:M;font-weight:{w};src:url(file:///home/claude/v3/fonts/mukta-{l}-{w}.woff2);{u}}}" for w in(700,800) for l,u in(('tamil','unicode-range:U+0B80-0BFF,U+200C-200D'),('latin','')))
L=[['அகர','முதல','எழுத்தெல்லாம்','ஆதி'],['பகவன்','முதற்றே','உலகு']]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--no-sandbox']);g=b.new_page(viewport=dict(width=1600,height=900));open('/tmp/m.html','w').write('x');g.goto('file:///tmp/m.html')
    def shot(h,n,s=5):
        g.set_content(f"<meta charset=utf-8><style>{FF}body{{margin:0;height:900px;background:#000;color:#fff;white-space:nowrap;font:700 84px M;display:grid;place-content:center;text-align:center;line-height:220px}}i{{font-style:normal;color:#000}}b{{font-weight:700}}</style><div>{h}</div>");g.evaluate('document.fonts.ready');g.wait_for_timeout(200);a=cv2.imdecode(np.frombuffer(g.screenshot(),np.uint8),0);cv2.imwrite(f'tex/{n}.png',cv2.GaussianBlur(a,(0,0),s/2))
    k=0;W=[]
    for i,l in enumerate(L):
        for j,w in enumerate(l):shot('<br>'.join(' '.join(f'<b id=w>{x}</b>' if (a,c)==(i,j) else f'<i>{x}</i>' for c,x in enumerate(r)) for a,r in enumerate(L)),f'k{k}');q=g.evaluate("(()=>{const r=document.getElementById('w').getBoundingClientRect();return[r.left/1600,r.right/1600]})()");W.append([round(q[0]-.006,3),round(q[1]+.006,3)]);k+=1
    shot('<span style="font-size:190px">திருக்குறள்</span><br><span style="font-size:96px">நாள் 1</span>','ktitle');shot('<span style="font-size:640px;line-height:900px">அ</span>','ka',14);b.close();import json;json.dump(W,open('tex/kwords.json','w'));print(W)
