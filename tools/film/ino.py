import random,rec,http.server,threading,functools,sys
from playwright.sync_api import sync_playwright
random.seed(2)
class Hd(http.server.SimpleHTTPRequestHandler):
    def translate_path(s,p):p=p.split('?')[0];return '/home/claude'+p if p.startswith('/v3/') else '/home/claude/demo/ino'+p
    def log_message(s,*a):pass
threading.Thread(target=http.server.ThreadingHTTPServer(('127.0.0.1',8770),Hd).serve_forever,daemon=True).start()
code=open('ino/lamp.ino').read().rstrip();r=rec.Rec('ino',None)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport=dict(width=1120,height=630),device_scale_factor=2);g.on('pageerror',lambda e:print('ERR',e))
    g.goto('http://127.0.0.1:8770/p.html');g.wait_for_timeout(1200);E=g.evaluate;sh=lambda n,s=None:r.add(g.screenshot(type='jpeg',quality=92),n,s)
    E("code('');wires(0);scene(0)");r.cap='இருட்டானா *தானா எரியுற விளக்கு*';sh(45)
    r.cap='முதல்ல *wire இணைக்கலாம்*';r.foc=(.7,.5,1.05)
    for i in range(1,73):E(f'wires({i/12})');sh(1,'wire' if i%12==1 else None)
    sh(16);r.cap='இப்போ *code எழுதலாம்*';r.foc=(.2,.4,1.55)
    for i in range(1,len(code)+1):
        if i<len(code) and code[i-1]==' ' and code[i]==' ':continue
        E('t=>code(t)',code[:i]);sh(1 if random.random()<.55 else 2,'key')
        if code[:i].count(chr(10))==12:r.foc=(.2,.55,1.38)
        if code[:i].endswith('analogRead(sensor);'):r.cap='எவ்வளவு *இருட்டு*-னு படி'
        if code[:i].endswith('if (dark > 600'):r.cap='600-க்கு மேல? *விளக்கு எரியட்டும்*'
    sh(14);r.cap='*Upload* அழுத்துங்க';E("document.getElementById('up').className='bt on';document.getElementById('ot').textContent='Compiling sketch...'");sh(20,'run')
    E("document.getElementById('ot').textContent='Sketch uses 3168 bytes (9%) of program\\nstorage space. Maximum is 32256 bytes.\\nDone uploading.'");E('start()');g.wait_for_timeout(400);sh(34,'done')
    E("document.getElementById('up').className='bt';document.getElementById('oh').textContent='Serial Monitor'")
    r.cap='பகல்: *விளக்கு அணைஞ்சிருக்கு*';r.foc=(.5,.5,1.)
    for i in range(70):E('step(33.3,.05)');sh(1)
    r.cap='இருட்டாகுது...';lit=0
    for i in range(110):
        d=.05+.9*i/109;E(f'step(33.3,{d})')
        if not lit and E('S.d9()'):lit=1;r.cap='*600 தாண்டிடுச்சு, விளக்கு எரிஞ்சுது!*';sh(1,'done');r.foc=(.72,.45,1.2)
        else:sh(1)
    for i in range(80):E('step(33.3,.95)');sh(1)
    print('lit',lit,E('S.out.slice(-30)'));r.foc=(.5,.5,1.);r.cap='Code link *கீழ description-ல*'
    for i in range(60):E('step(33.3,.95)');sh(1)
    b.close()
rec.film(r,'out/arduino.mp4','Arduino Uno','#4dd0e1',((70,62,8),(26,22,4)))
