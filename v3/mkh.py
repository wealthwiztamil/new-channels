import sys,os,time,base64
from playwright.sync_api import sync_playwright
w=int(sys.argv[1]);import b2,build3
with sync_playwright() as p:
    b,g=build3.page(p,'hole',build3.spec('hole'))
    V={'bhA':(9,1.15,-.2,.02),'bhB':(32,1.05,-.2,.02),'bhC':(9,1.45,0,0)}
    js="""a=>{const[n,k,z,x,y,f]=a;BH.draw(k,f/15,z,x,y,1);const c=document.createElement('canvas');c.width=1920;c.height=1080;c.getContext('2d').drawImage(BH.cv,0,0,1920,1080);return c.toDataURL('image/webp',.88)}"""
    for n,v in V.items():
        t=time.time()
        for f in range(w,300,2):
            o=f'clip/{n}_{f:03d}.webp'
            if os.path.exists(o):continue
            open(o,'wb').write(base64.b64decode(g.evaluate(js,[n,*v,f]).split(',')[1]))
        print(n,round(time.time()-t),flush=True)
    if w==0:
        for nm,k,c in(('earth',0,[1,1,1]),('sun',1,[1,.62,.15]),('red',1,[1,.4,.12]),('blue',1,[.6,.75,1]),('wd',1,[.9,.95,1])):
            for f in range(60):
                o=f'clip/{nm}_{f:03d}.webp'
                if os.path.exists(o):continue
                d=g.evaluate("a=>{const[k,t,c]=a;SP.draw(k,t,c,0);return SP.cv.toDataURL('image/webp',.9)}",[k,f/10,c]);open(o,'wb').write(base64.b64decode(d.split(',')[1]))
        g.evaluate("()=>{}");open('clip/galaxy.webp','wb').write(base64.b64decode(g.evaluate("GX.toDataURL('image/webp',.92)").split(',')[1]))
    print('done');b.close()
