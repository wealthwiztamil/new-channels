"""complete.py <index.json>: which numbers have every sentence recorded and are not made yet -> lines "channel number". Used by chain.yml."""
import json,re,sys,os
import control as K,lint,meta,speak
I=json.load(open(sys.argv[1]));W=json.load(open(K.R+'/state/work.json'));norm=lambda t:re.sub(r'\W','',t)
def left(f,c):
    n=0
    for b in lint.parse(f)[1]:
        for x in b['lines']:
            if not x or x['vis']=='logo':continue
            t=x['say'].replace("Bankrate's 2026","Bankrate's twenty twenty six").replace('...',',') if c=='wallet' else speak.split(speak.speak(x['say']))
            n+=norm(t) not in I
    return n
for c in K.CH:
    c=c['id'];w=W[c]
    for n in sorted(set(w.get('voice_running',[]))|set(w.get('voice_done',[]))):
        if n in w.get('ready',[]) or n in w.get('rendering',[]) or str(n) in w['posted']:continue
        m={os.path.basename(f):left(f,c) for f in [f'{K.R}/scripts/{c}/{n:03d}.txt']+meta.cuts(c,n)};print(c,n,m,file=sys.stderr)
        if not any(m.values()):print(c,n)
