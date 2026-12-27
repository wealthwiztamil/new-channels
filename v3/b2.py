"""b2.py stills <key> [id:frac...] | fx <key> ; also used by chunk2.py"""
import sys,os,json,wave,subprocess,time,re,glob,base64
from scripts3 import V,syl
from samples import PAUSE
from playwright.sync_api import sync_playwright
import glob as _g
for _f in _g.glob('au/*.json'):
    _k=os.path.basename(_f)[:-5];_d=json.load(open(_f));V[_k]=[tuple(x) for x in _d['lines']];PAUSE.update({(_k,i):v for i,v in _d['pause'].items()})
GAP=(.13,.42);TAIL=dict(les=3.2,mx2=1.7)
def spec(k):
    L=V[k];T={};ln={};t=.35;p=None
    if os.environ.get('SKIP'):L=[l for l in L if l[0] not in os.environ['SKIP'].split()]
    if os.environ.get('HAVE'):L=[l for l in L if os.path.exists(f'a/{k}_{l[0]}.wav')]
    for i,s,_ in L:
        if p:t+=PAUSE[(k,p0)] if (k,p0) in PAUSE else 1.1 if k=='bhg' else (1.0 if p0=='c0' else .8 if p0 in('c2','d1','e1','f1') else .5) if k=='enr' else (1.0 if (k,p0) in(('vaz','d1'),('una','c1')) else .8 if (k,p0) in(('vaz','d2'),('vaz','d3'),('vaz','d4'),('una','c2'),('una','c3'),('una','c4'),('una','c5')) else (.4,.65)[p!=i[0]]) if k in('vaz','una') else GAP[p!=i[0]]
        p=i[0];p0=i;T[i]=round(t,3);f=f'a/{k}_{i}.wav'
        if os.path.exists(f):w=wave.open(f);d=w.getnframes()/w.getframerate()
        else:d=len(s)/14.5 if k=='usn' or k.startswith('wallet') else syl(s)/6.4
        ln[i]=round(d,3);t+=d
    mk=json.load(open(f'mk_{k}.json')) if os.path.exists(f'mk_{k}.json') else {}
    return dict(mk=mk,T=T,len=ln,ids=[l[0] for l in L],say={i:s for i,s,_ in L},cap={i:c for i,_,c in L},dur=round(t+TAIL.get(k,1.6 if '_' in k else 3),2))
def page(p,k,d):
    import socket
    c=socket.socket()
    if c.connect_ex(('127.0.0.1',8765)):subprocess.Popen([sys.executable,'-m','http.server','8765'],cwd='/home/claude/v3',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,start_new_session=True);time.sleep(2)
    c.close()
    b=p.chromium.launch(args=['--disable-gpu','--allow-file-access-from-files']);g=b.new_page(viewport=dict(width=640,height=360))
    g.on('console',lambda m:print('C',m.text[:300]) if m.type=='error' else 0);g.on('pageerror',lambda e:print('E',str(e)[:600]))
    g.goto('http://localhost:8765/k2.html#'+k);g.evaluate('d=>init(d)',d);return b,g
def shot(g,t):return base64.b64decode(g.evaluate('t=>shot(t)',t).split(',')[1])
if __name__=='__main__':
    m,k=sys.argv[1:3];d=spec(k)
    with sync_playwright() as p:
        b,g=page(p,k,d)
        if m=='fx':d['fx']=g.evaluate('sounds()');json.dump(d,open(f'spec_{k}.json','w'),ensure_ascii=False);print(d['dur'],len(d['fx']))
        else:
            ts=[]
            for x in sys.argv[3:]:
                if ':' in x:i,f=x.split(':');ts.append(d['T'][i]+d['len'][i]*float(f))
                elif x in d['T']:ts.append(d['T'][x]+d['len'][x]*.95)
                elif len(x)==1:ts+=[d['T'][i]+d['len'][i]*.95 for i in d['ids'] if i[0]==x]
                else:ts.append(float(x))
            ts=ts or [d['T'][i]+d['len'][i]*.95 for i in d['ids']]
            for f in glob.glob(f'st3/{k}_*.jpg'):os.remove(f)
            t0=time.time()
            for j,t in enumerate(ts):open(f'st3/{k}_{j:03d}.jpg','wb').write(shot(g,t))
            t1=time.time();[shot(g,60+i/30) for i in range(60)];print(d['dur'],len(ts),'stills; per frame in motion',round((time.time()-t1)/60,3))
            for s in range(0,len(ts),30):subprocess.run(f"ffmpeg -v error -y -framerate 1 -start_number {s} -i st3/{k}_%03d.jpg -frames:v 1 -vf scale=480:-2,tile=5x6 st2_{k}_{s//30}.jpg",shell=True)
        b.close()
