import os,random,subprocess,time,cv2,numpy as np,uno,sys
os.environ['DISPLAY']=':7';import mss,rec
random.seed(5);m=mss.mss();M=dict(left=0,top=0,width=1920,height=1080)
r=rec.Rec('xl',None);xd=lambda *a:subprocess.run(['xdotool',*a],check=True)
def sh(n,snd=None,w=.07):time.sleep(w);a=np.array(m.grab(M))[:,:,:3];r.add(cv2.imencode('.jpg',a,[1,94])[1].tobytes(),n,snd)
def ty(t):
    for c in t:xd('type','--delay','0',c);sh(random.choice([3,4,5]),'key')
def key(k,n=5,s='key'):xd('key',k);sh(n,s,.15)
ctx=uno.getComponentContext();rs=ctx.ServiceManager.createInstanceWithContext('com.sun.star.bridge.UnoUrlResolver',ctx);c=rs.resolve('uno:socket,host=localhost,port=2002;urp;StarOffice.ComponentContext')
dk=c.ServiceManager.createInstanceWithContext('com.sun.star.frame.Desktop',c);doc=dk.getCurrentComponent();ct=doc.CurrentController;S=doc.Sheets[0]
xd('mousemove','1500','760')
r.cap='ஒரு மாச *கடை விற்பனை*';sh(45)
r.foc=(.26,.3,1.75)
for k in('Down','Right','Right','Right'):key(k,5)
r.cap='';r.card('இந்த formula-ஐ <b>type பண்ணுங்க</b><br>இல்லன்னா link கீழ description-ல<br><kbd>Ctrl</kbd> + <kbd>C</kbd> &nbsp;copy, &nbsp;<kbd>Ctrl</kbd> + <kbd>V</kbd> &nbsp;paste',105)
r.cap='மொத்தம் = *எண்ணிக்கை × விலை*';ty('=B2*C2');sh(10);r.press('Enter');key('Return',34,'run')
r.cap='அதே formula *எல்லா வரிக்கும்*';key('Up',14);r.press('Shift','↓ Down Arrow',say='press பண்ணி <b>select</b> பண்ணுங்க')
for _ in range(5):key('shift+Down',5)
sh(10);r.press('Ctrl','D',say='press பண்ணுங்க, <b>கீழ வரைக்கும் நிரம்பும்</b>');key('ctrl+d',45,'run')
r.cap='எல்லாத்தையும் *கூட்டலாம்*'
for _ in range(6):key('Down',3)
r.foc=(.26,.36,1.75);ty('=SUM(D2:D7)');sh(10);r.press('Enter');key('Return',10,'run');key('Up',50,'done')
tot=S.getCellByPosition(3,7).Value;print('total',tot)
r.cap='இப்போ *chart*';r.foc=(.5,.5,1.)
rg=doc.createInstance('com.sun.star.sheet.SheetCellRanges');rg.addRangeAddresses((S.getCellRangeByName('A1:A7').RangeAddress,S.getCellRangeByName('D1:D7').RangeAddress),False);ct.select(rg);sh(26);r.press('Insert','Chart',say='<b>click</b> பண்ணுங்க')
dp=c.ServiceManager.createInstanceWithContext('com.sun.star.frame.DispatchHelper',c)
import threading
threading.Thread(target=lambda:dp.executeDispatch(ct.Frame,'.uno:InsertObjectChart','',0,()),daemon=True).start();time.sleep(3);sh(30,'run')
r.cap='Column → *Finish*';r.foc=(.5,.5,1.25)
for k in range(13):
    f=k/12;f=f*f*(3-2*f);xd('mousemove',str(int(1500+(1244-1500)*f)),str(int(900+(714-900)*f)));sh(2)
sh(8);r.press('Finish',say='<b>click</b> பண்ணுங்க');xd('click','1');sh(6,'run',1.2);xd('key','Escape');xd('key','Escape')
r.cap='அரிசி தான் *அதிகம்!*';r.foc=(.46,.42,1.14);xd('mousemove','1750','900');sh(100,'done',1.2)
rec.film(r,'out/excel.mp4','Excel Sheet','#7ee08a',((40,70,18),(14,24,8)))
