"""control.py: what the owner has decided from Telegram, in state/control.json. Every automatic job must ask here first:
paused(ch) · times(ch) -> (long, [shorts]) · skipped(ch, n) · verdict(ch, n) -> 'ok', 'redo' or ''."""
import json,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));F=R+'/state/control.json';CH=json.load(open(R+'/plan/channels.json'));BY={c['id']:c for c in CH}
def load():
    d=json.load(open(F)) if os.path.exists(F) else {}
    for k in('paused','times','skip','verdict','topics'):d.setdefault(k,{})
    return d
def save(d):json.dump(d,open(F,'w'),ensure_ascii=False,indent=1)
def paused(c):return bool(load()['paused'].get(c))
def times(c):
    t=load()['times'].get(c,{});return t.get('long') or BY[c]['long'][0],t.get('short') or [x for x in BY[c]['short'][0].split(', ') if x]
def skipped(c,n):return int(n) in load()['skip'].get(c,[])
def verdict(c,n):return load()['verdict'].get(c,{}).get(str(n),{}).get('say','')
