"""intro.py [test]: the 2.5 second logo openings, one of its own per channel -> clip/z_logo_<id>_NNN.webp (jpeg inside) and done/logo_<id>.mp4"""
import sys,os,base64,subprocess,json,numpy as np,soundfile as sf
from playwright.sync_api import sync_playwright
K=['vazhi'] if 'v' in sys.argv else ['fintech','gtc','wallet','vazhi','nattu','kalam'];test='test' in sys.argv
src=open('mix3.py').read();src=src[:src.index("fx=np.zeros(n+R*6)")];a=sys.argv;sys.argv=['','gt1'];E={};exec(src,E);sys.argv=a;S=E['S'];R=48000
FX=dict(fintech=[('rise',.05,.7),('coins',.15,.8),('swish',.5,.8),('chime',1.18,1)],gtc=[('swish',0,.7),('tick',.25,.6),('tick',.4,.6),('pop',.55,1),('whoosh',.8,.7),('ding',1.5,1)],wallet=[('count',0,.7),('whoosh',.45,.7),('stamp',.82,1),('ding',1.45,.9)],vazhi=[('fire',.3,.35),('wind',0,.35),('bell',.75,1.1)],nattu=[('tickroll',.05,.35),('whoosh',.4,.8),('stamp',1.1,1.2),('ding',1.3,.8)],kalam=[('drone',0,1.4),('laser',.15,.35),('boom',.55,.9)])
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport=dict(width=640,height=360));g.on('pageerror',lambda e:print('E',e));g.goto('http://localhost:8765/intro.html')
    for k in K:
        fr=[8,18,30,74] if test else range(75)
        for f in fr:open(f'st3/lt_{k}_{f}.jpg' if test else f'clip/z_logo_{k}_{f:03d}.webp','wb').write(base64.b64decode(g.evaluate('a=>go(...a)',[k,f]).split(',')[1]))
        if test:continue
        x=np.zeros(int(2.5*R)+R*5)
        for n,t,v in FX[k]:y=S[n]();j=int(t*R);x[j:j+len(y)]+=y[:len(x)-j]*v
        x=x[:int(2.5*R)];x[-int(.35*R):]*=np.linspace(1,0,int(.35*R));x*=.6/max(abs(x));sf.write(f'logo/{k}.wav',x,R)
        subprocess.run(f'ffmpeg -v error -y -framerate 30 -f image2 -c:v mjpeg -i clip/z_logo_{k}_%03d.webp -i logo/{k}.wav -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -shortest done/logo_{k}.mp4',shell=True,check=True);print(k)
    b.close()
