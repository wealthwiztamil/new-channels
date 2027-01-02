import rec,http.server,threading,sys
from playwright.sync_api import sync_playwright
class Hd(http.server.SimpleHTTPRequestHandler):
    def translate_path(s,p):p=p.split('?')[0];return '/home/claude'+p if p.startswith('/v3/') else '/home/claude/demo/web'+p
    def log_message(s,*a):pass
threading.Thread(target=http.server.ThreadingHTTPServer(('127.0.0.1',8771),Hd).serve_forever,daemon=True).start()
def page(p,u):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport=dict(width=1120,height=630),device_scale_factor=2);g.on('pageerror',lambda e:print('ERR',e));g.goto('http://127.0.0.1:8771/'+u);g.wait_for_timeout(600);return b,g
def go(r,g,n,s=None,real=40):
    """n film frames: the page itself is paused between pictures through its animations' clocks"""
    for i in range(n):
        g.clock.run_for(33);g.evaluate('document.getAnimations().forEach(a=>{a.pause();a.currentTime=(a.currentTime||0)+33;const e=a.effect.getComputedTiming().endTime;if(a.currentTime>=e)a.finish()})');r.add(g.screenshot(type='jpeg',quality=92,animations='allow'),1,s if i==0 else None)
def bi():
    r=rec.Rec('bi',None)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport=dict(width=1120,height=630),device_scale_factor=2);g.on('pageerror',lambda e:print('ERR',e));g.clock.install();g.goto('http://127.0.0.1:8771/bi.html');g.clock.run_for(300);E=g.evaluate;E('init()');g.clock.run_for(200);E('cur(900,560)')
        r.cap='Power BI report *எப்படி இருக்கும்?*';go(r,g,24)
        for k in('sl','k1','k2','k3','k4'):E(f'show("{k}")');go(r,g,7,'pop')
        r.cap='ஒரு வருஷ விற்பனை, *ஒரே பக்கம்*'
        for k in('c1','c2','c3','c4'):E(f'show("{k}")');go(r,g,16,'pop')
        go(r,g,40)
        def mv(x0,y0,x,y,n=20):
            for i in range(1,n+1):f=i/n;f=f*f*(3-2*f);E(f'cur({x0+(x-x0)*f},{y0+(y-y0)*f})');go(r,g,1)
        def mid(s):bb=g.locator(s).bounding_box();return bb['x']+bb['width']/2,bb['y']+bb['height']/2
        x,y=mid('#s_RS');r.cap='Branch-ஐ *அழுத்துங்க*';mv(900,560,x,y);E(f'tap({x},{y})');E('setb("RS Puram")');r.foc=(.36,.34,1.4);r.cap='எல்லாம் *உடனே மாறும்!*';go(r,g,90,'run');r.foc=(.5,.5,1.)
        r.cap='அரிசி மட்டும் *பாக்கணுமா?*';x2,y2=760,263;mv(x,y,x2,y2,34);E(f'tap({x2},{y2})');E('seti("Rice")');go(r,g,90,'run');r.foc=(.5,.5,1.)
        x3,y3=mid('#s_All');mv(x2,y2,x3,y3);E(f'tap({x3},{y3})');E('seti(null)');E('setb("All")');r.cap='Owner *5 நொடியில* புரிஞ்சுக்கலாம்';go(r,g,70,'done');b.close()
    rec.film(r,'out/powerbi.mp4','Power BI மாதிரி','#f2c811',((60,40,30),(20,14,10)))
def app():
    r=rec.Rec('app',None)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport=dict(width=1120,height=630),device_scale_factor=2);g.on('pageerror',lambda e:print('ERR',e));g.clock.install();g.goto('http://127.0.0.1:8771/app.html');g.clock.run_for(300);E=g.evaluate
        r.cap='கடை billing app: *வேலை செய்யுது பாருங்க*';go(r,g,40);r.foc=(.3,.5,1.06);r.cap='பொருளை *தட்டினா போதும்*'
        def t(s,js):bb=g.locator(s).bounding_box();x,y=bb['x']+bb['width']/2,bb['y']+bb['height']/2;E(f'tap({x},{y})');E(js);go(r,g,5,'pop');E('un()');go(r,g,15)
        go(r,g,16)
        for k in('Rice','Rice','Oil','Dal','Coffee'):t('#p_'+k,f'add("{k}")')
        go(r,g,12);r.cap='Bill *ரெடி!*';t('#bt','pay()');go(r,g,80,'run')
        r.foc=(.5,.5,1.);r.cap='அதே நொடியில *stock குறையுது*';go(r,g,16);E('sync()');go(r,g,80,'run')
        r.foc=(.7,.6,1.25);r.cap='எண்ணெய் தீரப்போகுது, *முன்னாடியே சொல்லுது*';E('alert2()');go(r,g,85,'done');b.close()
    rec.film(r,'out/app.mp4','App','#ff80ab',((60,24,70),(24,8,26)))
for k in sys.argv[1:]:globals()[k]()
