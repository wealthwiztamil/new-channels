"""again.py: a video that stands in "rendering" although nothing is being drawn had stopped on the way -> lines "channel number" to make it again, twice at most (chain.yml, every hour)."""
import json,subprocess,sys
import control as K
F=K.R+'/state/work.json';W=json.load(open(F))
def busy():
    r=json.loads(subprocess.run(['gh','run','list','--workflow','make.yml','-L','20','--json','status'],capture_output=True,text=True,check=True).stdout);return any(x['status']!='completed' for x in r)
if any(w.get('rendering') for w in W.values()) and not busy():
    for c,w in W.items():
        for n in w.get('rendering',[]):
            if str(n) in w['posted'] or n in w.get('ready',[]):continue
            t=w.setdefault('again',{});t[str(n)]=t.get(str(n),0)+1
            if t[str(n)]<=2:print(c,n)
    json.dump(W,open(F,'w'),ensure_ascii=False,indent=1)
