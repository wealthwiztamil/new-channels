import sys,os,time,base64,json
from playwright.sync_api import sync_playwright
w=int(sys.argv[1]);test='test' in sys.argv
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']);g=b.new_page(viewport=dict(width=1920,height=1080))
    g.on('console',lambda m:print('C',m.text[:300]) if m.type=='error' else 0);g.on('pageerror',lambda e:print('E',str(e)[:500]))
    g.goto('http://localhost:8765/w3.html#mk');g.wait_for_function('window.ready');g.evaluate('document.fonts.load("800 40px Anek","அ A")')
    def save(f,q=.9):
        d=g.evaluate('q=>document.querySelector("#c canvas").toDataURL("image/webp",q)',q);open(f,'wb').write(base64.b64decode(d.split(',')[1]))
    os.makedirs('kal',exist_ok=True)
    if w==0:
        for i,k in enumerate(['-','C','±','%','÷','7','8','9','×','4','5','6','−','1','2','3','+','0','00','.','=']):
            if test and i>1:break
            g.evaluate('k=>calcp(k)',k);save(f'kal/k{i:02d}.webp',.93)
        json.dump(g.evaluate('calcPts()'),open('kal/pts.json','w'))
    for k in g.evaluate('clips'):
        t=time.time()
        for f in ([0,60,119] if test else range(w,120,2)):
            if test and w:break
            o=(f'st/{k}_{f:03d}.webp' if test else f'clip/d_{k}_{f:03d}.webp')
            if os.path.exists(o) and not test:continue
            g.evaluate('a=>dolly(...a)',[k,f]);save(o)
        print(k,round(time.time()-t,1),flush=True)
    b.close()
