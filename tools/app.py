"""app.py: carries out one order from the owner's app (JSON in CMD). Prints a short answer; the app shows it. Everything is checked: known channel, whole numbers, short texts.
ok, redo, now, at (time), order, idea, pause, resume, comp+ / comp- (competitor), lead (an enquiry came)."""
import datetime as D,json,os,re,sys
import control as K
R=K.R;IST=D.timezone(D.timedelta(hours=5,minutes=30));NOW=D.datetime.now(IST);J=lambda f,d:json.load(open(f)) if os.path.exists(f) else d
def put(f,x):json.dump(x,open(f,'w'),ensure_ascii=False,indent=1)
def main():
    q=json.loads(os.environ['CMD']);a=q.get('a');c=q.get('c','');n=str(q.get('n',''));t=re.sub(r'[\x00-\x1f]+',' ',str(q.get('t','')))[:600].strip();d=K.load();W=json.load(open(R+'/state/work.json'))
    if a in('ok','redo','now','at','order','pause','resume') and c not in K.BY:sys.exit('unknown channel')
    if a in('ok','redo','now','at'):
        if not n.isdigit() or int(n) not in W[c].get('ready',[]):sys.exit('That video is not ready, or it is posted already')
        v='redo' if a=='redo' else 'ok'
        if a=='at':
            x=D.datetime.fromisoformat(t).replace(tzinfo=IST)
            if not NOW<x<NOW+D.timedelta(days=60):sys.exit('That time is over or too far')
            d['at'].setdefault(c,{})[n]=x.isoformat()[:16]
        elif a=='now':d['at'].setdefault(c,{})[n]='now'
        else:d['at'].get(c,{}).pop(n,None)
        d['verdict'].setdefault(c,{})[n]=dict(say=v,at=NOW.isoformat(timespec='minutes'));K.save(d)
        if a=='redo' and t:note('redo',c,t,n)
        return 'post' if v=='ok' else 'saved'
    if a=='order':d['order'][c]=[int(x) for x in q.get('l',[]) if str(x).isdigit()][:400];K.save(d)
    elif a=='pause':d['paused'][c]=True;K.save(d)
    elif a=='resume':d['paused'][c]=False;K.save(d)
    elif a=='idea' and t:note('idea',c if c in K.BY or c=='old' else '',t)
    elif a in('comp+','comp-'):
        i=re.search(r'youtube\.com/channel/(UC[\w-]{22})',t) or re.fullmatch(r'@?(UC[\w-]{22})',t);h=i or re.fullmatch(r'(?:https?://(?:www\.|m\.)?youtube\.com/)?@?([\w.\-]{3,40})(?:[/?].*)?',t)
        if not h:sys.exit('Give the channel like @name or its link')
        f=R+'/state/competitors.json';L=[x for x in J(f,[]) if x['handle'].lower()!='@'+h[1].lower()]
        if a=='comp+':L.append(dict(handle='@'+h[1],**(dict(yt=h[1]) if i else {}),c=c if c in K.BY or c in('old','nanban') else ''))
        put(f,L[-25:])
    elif a=='lead':f=R+'/state/leads.json';put(f,J(f,[])[-2000:]+[dict(at=NOW.isoformat(timespec='minutes'),c=c,v=n[:20],how=t[:30])])
    elif a=='oldnow':   # the older channel's own step "post": its next episode, right now
        import urllib.request
        r=urllib.request.Request('https://api.github.com/repos/wealthwiztamil/tamil-shorts/actions/workflows/daily.yml/dispatches',json.dumps(dict(ref='main',inputs=dict(step='post'))).encode(),{'Authorization':'Bearer '+os.environ.get('OLD_REPO_READ_TOKEN','').strip(),'Accept':'application/vnd.github+json','User-Agent':'app'});urllib.request.urlopen(r,timeout=40).read()
    else:sys.exit('unknown order')
    return 'saved'
def note(kind,c,t,x=''):
    f=R+'/state/notes.json';put(f,J(f,[])+[dict(at=NOW.isoformat(timespec='minutes'),kind=kind,channel=c,video=x,text=t,done=False)])
if __name__=='__main__':
    r=main();print(r)
    if os.environ.get('GITHUB_OUTPUT'):open(os.environ['GITHUB_OUTPUT'],'a').write(f'r={r}\n')
