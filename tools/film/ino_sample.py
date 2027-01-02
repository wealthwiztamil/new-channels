import json,random
exec(open('ino.py').read().split("code=open")[0]);from lines import lines
L,D=lines('arduino1');code=open('ino/lamp.ino').read().rstrip();r=rec.Rec('ino1',None);ST=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport=dict(width=1120,height=630),device_scale_factor=2);g.goto('http://127.0.0.1:8770/p.html');g.wait_for_timeout(1200);E=g.evaluate
    sh=lambda n=1,s=None:r.add(g.screenshot(type='jpeg',quality=92),n,s)
    def say(i,cap,foc=None,gap=.15):
        ST.append(round(r.t/30,3));r.cap=cap
        if foc:r.foc=foc
        return r.t+int((D[i]+gap)*30)
    def till(t,f=None):
        while r.t<t:
            if f:f();sh(1)
            else:sh(max(1,t-r.t))
    E("code(%s)"%json.dumps(code));E("wires(6)");E("start()");g.wait_for_timeout(300);d=[.2]
    def dusk():d[0]=min(.95,d[0]+.011);E(f'step(33.3,{d[0]})')
    till(say(0,'இருட்டானா *தானா எரியும்*',(.74,.42,1.25)),dusk);till(say(1,'எப்படினு *பாக்கலாம்*'),dusk)
    g.reload();g.wait_for_timeout(1200);E("code('');wires(0);scene(0)")
    t=say(2,'',(.5,.5,1.));sh(1);r.card('Nattu Boltu<br><b>Arduino Lesson 1</b>',max(40,t-r.t));till(say(3,'*Arduino board*',(.79,.78,1.75)))
    def wire(a,z,n=26):
        for k in range(1,n+1):E(f'wires({a+(z-a)*k/n})');sh(1,'wire' if k==1 else None)
        sh(9)
    till(say(4,'*Red wire* → 5V',(.66,.66,1.25)));wire(0,1)
    till(say(5,'*Black* → GND,  *Green* → A0'));wire(1,2);wire(2,3)
    till(say(6,'Pin 9 → *Resistor* → *LED* → GND',(.8,.52,1.45)));wire(3,4);wire(4,5);wire(5,6)
    t=say(7,'Code: *type பண்ணுங்க*, இல்லன்னா *copy, paste*',(.2,.4,1.5));n=len(code);half=r.t+int((t-r.t)*.45);i=0;cut=code.index('void loop')
    while r.t<half and i<cut:
        i=min(cut,i+2);E('t=>code(t)',code[:i]);sh(1,'key' if i%4==0 else None)
    till(half);r.cap='Link *கீழ description-ல*';r.press('Ctrl','C',say='<b>copy</b> பண்ணுங்க',n=48);r.press('Ctrl','V',say='<b>paste</b> பண்ணுங்க',n=48);E('t=>code(t)',code);sh(6,'done');till(t)
    t=say(8,'Sensor number-ஐ *படிக்கும்*',(.2,.5,1.7));till(r.t+int((t-r.t)*.36));r.cap='*600-க்கு மேல? LED on!*';r.foc=(.2,.66,1.85);till(t)
    till(say(9,'*Upload* button',(.1,.12,1.7)));r.press('→  Upload',say='press பண்ணுங்க',n=54)
    E("document.getElementById('up').className='bt on';document.getElementById('ot').textContent='Compiling sketch...'");r.foc=(.25,.7,1.25);sh(24,'run');E("document.getElementById('ot').textContent='Sketch uses 3168 bytes (9%) of program\\nstorage space. Maximum is 32256 bytes.\\nDone uploading.'");sh(30,'done')
    E('start()');g.wait_for_timeout(400);E("document.getElementById('up').className='bt';document.getElementById('oh').textContent='Serial Monitor'")
    t=say(10,'பகல்ல *light off*',(.5,.5,1.));t0=r.t+(t-r.t)*.3;t1=t-22;on=[0]
    def day():
        k=min(1,max(0,(r.t-t0)/(t1-t0)));E(f'step(33.3,{.05+.9*k})')
        if k>.05 and not on[0]:r.cap='இருட்டாகுது...'
        if not on[0] and E('S.d9()'):on[0]=1;r.cap='*Light on!*';r.foc=(.74,.45,1.3);r.ev.append((r.t/30,'done'))
    till(t+24,day);print('lit',on)
    till(say(11,'வரலன்னா *wire check* பண்ணுங்க',(.68,.62,1.2)),lambda:E('step(33.3,.95)'));t=say(12,'அடுத்து *Lesson 2*',(.5,.5,1.));till(t+20,lambda:E('step(33.3,.95)'));b.close()
rec.film(r,'out/arduino1.mp4','Arduino Uno','#4dd0e1',((70,62,8),(26,22,4)));json.dump(dict(start=ST,ev=r.ev,total=r.t/30),open('out/arduino1.json','w'));print(r.t/30,ST)
