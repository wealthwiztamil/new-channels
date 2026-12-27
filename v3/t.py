from playwright.sync_api import sync_playwright
import time
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=1920,height=1080));g.on('console',lambda m:print(m.text[:400]));g.goto('http://localhost:8765/t.html');g.evaluate('ready.then(()=>1)')
    for i,a in enumerate(["9,3","32,5,1.3,-.1,0","9,8,2.4"]):
        g.evaluate(f'BH.draw({a})');t=time.time();g.evaluate(f'BH.draw({a})');g.screenshot(path=f't{i}.jpg',type='jpeg',quality=88);print(time.time()-t)
