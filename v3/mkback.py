import sys,os,base64
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']);g=b.new_page(viewport=dict(width=1920,height=1080))
    g.on('pageerror',lambda e:print('E',str(e)[:400]));g.goto('http://localhost:8765/w3.html#mkb');g.wait_for_function('window.ready')
    for c in('arun','priya','karthik','meena','ravi'):
        for f in range(24):
            g.evaluate('a=>back(...a)',[c,f,24]);d=g.evaluate('document.querySelector("#c canvas").toDataURL("image/webp",.92)');open(f'sp/{c}_back_{f:02d}.webp','wb').write(base64.b64decode(d.split(',')[1]))
            if 'one' in sys.argv:break
    b.close()
