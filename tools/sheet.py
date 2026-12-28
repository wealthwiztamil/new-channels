import sys,os,io;sys.path.insert(0,'/home/claude/v3');os.chdir('/home/claude/v3')
from playwright.sync_api import sync_playwright
import b2
from PIL import Image,ImageDraw
k=sys.argv[1]
with sync_playwright() as p:
    d=b2.spec(k);b,g=b2.page(p,k,d);I=list(d['T'])
    for s in range(0,len(I),63):
        L=I[s:s+63];W=Image.new('RGB',(7*262,9*150))
        for j,i in enumerate(L):
            im=Image.open(io.BytesIO(b2.shot(g,d['T'][i]+d['len'][i]*.95))).convert('RGB').resize((260,146));ImageDraw.Draw(im).text((3,132),i,fill='red');W.paste(im,((j%7)*262,(j//7)*150))
        W.save(f'/tmp/{k}_{s//63}.jpg',quality=80)
    b.close()
