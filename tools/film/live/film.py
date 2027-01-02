import sys,os;sys.path.insert(0,'/home/claude/demo');os.chdir('/home/claude/demo')
import rec,subprocess,time,re
from playwright.sync_api import sync_playwright
s=subprocess.Popen([sys.executable,'live/server.py']);time.sleep(1.5);r=rec.Rec('live',None)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport=dict(width=1120,height=630),device_scale_factor=2);g.on('pageerror',lambda e:print('ERR',e));g.goto('http://127.0.0.1:8775/live.html');E=g.evaluate;g.wait_for_timeout(500)
    def sh(n,snd=None):r.add(g.screenshot(type='jpeg',quality=92),n,snd)
    E('get()');E('sheet(0)');E('akka(0)');W,L,M,R=(.5,.5,1.),(.14,.6,1.7),(.5,.55,1.35),(.87,.55,1.6)
    r.cap='அக்கா வெளிய, *கடை கணக்கு phone-ல*';sh(75)
    def bill(item,q,first):
        old=E('D.total');r.foc=L;r.cap='கடைல *bill போடுறாங்க*'if first else'இன்னொரு *bill*'
        g.evaluate("document.getElementById('it').textContent='';document.getElementById('qt').textContent='';document.getElementById('ok').style.opacity=0");sh(22)
        cl=re.findall(r'[\u0b95-\u0bb9\u0b85-\u0b94][\u0bbe-\u0bcd]*',item);assert ''.join(cl)==item
        for i in range(len(cl)):g.evaluate('v=>set("it",v,1)',''.join(cl[:i+1]));sh(5,'key')
        g.evaluate('v=>set("it",v)',item)
        for i in range(len(str(q))):g.evaluate('v=>set("qt",v,1)',str(q)[:i+1]);sh(8,'key')
        g.evaluate('v=>set("qt",v)',str(q));E('set()');sh(8)
        if first:r.press('Save',say='press பண்ணுங்க')
        E("document.getElementById('sv').className='h'");E('save()');sh(6,'run');E("document.getElementById('sv').className='';document.getElementById('ok').style.opacity=1");sh(12)
        r.foc=W;r.cap='Bill *server-க்கு போகுது*';N=32 if first else 20
        for i in range(N+1):E(f'dot(0,{i/N})');sh(1)
        E("document.getElementById('srv').className='on'");E('get()');sh(16,'pop');r.cap='Sheet-உம் phone-உம் *தானா மாறுது*'
        for i in range(N+1):E(f'dot(1,{i/N})');E(f'dot(2,{i/N})');sh(1)
        E("document.getElementById('srv').className=''");new=E('D.total');E('sheet(1)')
        for i in range(1,16):E(f'akka(1,Math.round({old+(new-old)*i/15}))');sh(1,'done' if i==1 else None)
        if first:r.foc=M;sh(50);r.foc=R;r.cap='அக்கா phone-ல *உடனே தெரியுது*';sh(70)
        else:sh(45)
        print(old,new)
    bill('பருப்பு',2,1);bill('சோப்பு',10,0)
    r.foc=W;r.cap='Website இல்ல, *Sheet + Server மட்டும்*';E('sheet(0)');E('akka(0)');sh(70)
    r.card('Google Sheets: <b>தானா மாறும்</b><br>Excel: Data → <kbd>Refresh All</kbd> press பண்ணுங்க',120);b.close()
s.kill();rec.film(r,'out/excel-live.mp4','Excel Live','#ffb74d',((70,48,26),(22,14,8)))
