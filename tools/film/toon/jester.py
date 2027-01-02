# jester.py <dur.json> <out.json.gz> [env.json {"0":[...],"13":[...]}]: movements of the jester for the first and the last line
import sys,json,gzip,math
from playwright.sync_api import sync_playwright
D=json.load(open(sys.argv[1]));E=json.load(open(sys.argv[3])) if len(sys.argv)>3 else {}
syl=lambda d:[0 if i/24>d-.4 else max(0,math.sin(3.1416*((i/24*5.6)%1)))**.8*(.3+.6*abs(math.sin(int(i/24*5.6)*7.7))) for i in range(int(d*24)+2)]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/toon/jester.html');g.wait_for_function('window.ok',timeout=60000)
    o=dict(shapes=g.evaluate('shapes()'));n=len(D)-1
    for k,w in((0,'open'),(n,'end')):o[w]=g.evaluate('([w,d,e])=>run(w,d,e)',[w,D[k],E.get(str(k)) or syl(D[k])])
    b.close()
json.dump(o,gzip.open(sys.argv[2],'wt'));print(len(o['shapes']),len(o['open']),len(o['end']))
