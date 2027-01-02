# sheet.py f n: n frames of film f as one picture, to look at
import sys,base64,cv2,numpy as np
from playwright.sync_api import sync_playwright
A=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files'];f=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=A);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto(f'file:///home/claude/toon/run.html?f={f}&w=360');g.wait_for_function('window.ok',timeout=90000);N=g.evaluate('total()');st=g.evaluate('info()');print(N/24)
    if len(sys.argv)>2 and sys.argv[2]!='b':T=[float(x)*24 for x in sys.argv[2:]]
    else:T=[x for s,d in zip(st['start'],st['D']) for x in((s+d*.3)*24,(s+d*.8)*24)]
    I=[]
    for t in T:g.evaluate(f'to({int(t)})');I.append(cv2.imdecode(np.frombuffer(base64.b64decode(g.evaluate('jpg()').split(',')[1]),np.uint8),1))
    b.close()
while len(I)%7:I.append(np.zeros_like(I[0]))
cv2.imwrite('/tmp/s.jpg',np.vstack([np.hstack(I[i:i+7]) for i in range(0,len(I),7)])[::1,::1])
