import sys,os,time
from playwright.sync_api import sync_playwright
import base64
CH={'arun':['talk','pointup','think','hold','cheer','wave','walk','idle'],'priya':['talk','think','hold','cheer','idle','walk'],'karthik':['talk','think','hold','cheer','idle','walk','panic'],'meena':['talk','hold','wave','cheer','idle','walk'],'ravi':['think','cheer','idle','panic','wave','walk','talk'],'bull':['cheer','pointup','idle','walk'],'bear':['cheer','pointup','sad','idle','walk']}
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']);g=b.new_page(viewport=dict(width=1920,height=1080))
    g.on('console',lambda m:print('C',m.text[:300]) if m.type=='error' else 0);g.on('pageerror',lambda e:print('E',str(e)[:500]))
    g.goto('http://localhost:8765/w3.html#mk');g.wait_for_function('window.ready');g.evaluate('document.fonts.load("800 40px Anek","அ A")')
    def save(f,q=.92):
        d=g.evaluate('q=>document.querySelector("#c canvas").toDataURL("image/webp",q)',q);open(f,'wb').write(base64.b64decode(d.split(',')[1]))
    if 'bg' in sys.argv:
        for k in g.evaluate('bgs'):g.evaluate('k=>setBg(k)',k);save(f'bgs/{k}.webp',.95);print(k,flush=True)
        g.evaluate('k=>setBg("city",k)',['BROKER','BANK','WALL ST','THE FED','TREASURY','CHIPS']);save('bgs/wall.webp',.95);g.evaluate('k=>setBg("city",k)',['RELIANCE','HDFC BANK','CIPLA','TCS','ETERNAL','TATA MOTORS']);save('bgs/market.webp',.95)
    if 'sp' in sys.argv:
        t=time.time()
        for c,ps in CH.items():
            for q in ps:
                w=q=='walk';n=12 if w else 24
                for f in range(n):
                    o=f'sp/{c}_{q}_{f:02d}.webp'
                    if os.path.exists(o):continue
                    g.evaluate('a=>sprite(...a)',[c,q,f,n,w]);save(o)
            print(c,round(time.time()-t),flush=True)
    b.close()
