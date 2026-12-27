import sys,os,time,base64,json
from playwright.sync_api import sync_playwright
w=int(sys.argv[1]);only=sys.argv[2:]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']);g=b.new_page(viewport=dict(width=1920,height=1080))
    g.on('pageerror',lambda e:print('E',str(e)[:400]));g.goto('http://localhost:8765/w3.html#engc');g.wait_for_function('window.ready')
    n=g.evaluate('VWn')
    if w==0:json.dump({k:g.evaluate('k=>pts(k)',k) for k in('full','fullc','top','crank')},open('clip/pts.json','w'))
    for k,N in n.items():
        if only and k not in only:continue
        for f in range(w,N,2):
            o=f'clip/{k}_{f:03d}.webp'
            if os.path.exists(o):continue
            g.evaluate('a=>clip(...a)',[k,f]);d=g.evaluate('document.querySelector("#c canvas").toDataURL("image/webp",.9)');open(o,'wb').write(base64.b64decode(d.split(',')[1]))
        print(k,time.strftime('%H:%M:%S'),flush=True)
    b.close()
