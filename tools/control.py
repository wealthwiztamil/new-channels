"""control.py: what the owner has decided from Telegram, in state/control.json. Every automatic job must ask here first:
paused(ch) · times(ch) -> (long, [shorts]) · skipped(ch, n) · verdict(ch, n) -> 'ok', 'redo' or ''."""
import datetime,json,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));F=R+'/state/control.json';CH=json.load(open(R+'/plan/channels.json'));BY={c['id']:c for c in CH}
def load():
    d=json.load(open(F)) if os.path.exists(F) else {}
    for k in('paused','times','skip','verdict','topics','order','at'):d.setdefault(k,{})
    return d
def save(d):json.dump(d,open(F,'w'),ensure_ascii=False,indent=1)
def paused(c):
    """True while stopped; a date means: goes on again that day"""
    v=load()['paused'].get(c)
    return v>(datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5,minutes=30)))).date().isoformat() if isinstance(v,str) else bool(v)
def times(c):
    t=load()['times'].get(c,{});return t.get('long') or BY[c]['long'][0],t.get('short') or [x for x in BY[c]['short'][0].split(', ') if x]
def order(c,L):
    """the owner's own order first (set in the app), then by number"""
    o=load()['order'].get(c,[]);return sorted(L,key=lambda n:(o.index(int(n)) if int(n) in o else 999,int(n)))
def auto():
    """True while videos go out without the owner's OK (his word of 28 Dec 00:25, until the day in 'auto')"""
    v=load().get('auto','');return bool(v) and datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5,minutes=30))).date().isoformat()<=v
def private(c):
    """True for a channel whose full videos are only laid down as Private; he looks and publishes (owner, 28 Dec 20:53). Its Shorts and Reels go out by themselves"""
    return c in load().get('private',[])
def at(c,n):return load()['at'].get(c,{}).get(str(n),'')   # 'now', a time, or '' = the next free place
def skipped(c,n):return int(n) in load()['skip'].get(c,[])
def verdict(c,n):return load()['verdict'].get(c,{}).get(str(n),{}).get('say','')
