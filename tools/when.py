"""when.py <channel> <n> <long|short1|short2..> <now|2026-12-28T06:00>: makes an uploaded video public now, or gives it another time (IST). Only what the owner asked for."""
import datetime as D,json,os,sys,urllib.request,urllib.error
import control as K,upload as U,post as P
c,n,k,w=sys.argv[1:5];os.environ['YT_REFRESH']=os.environ['K_'+c];o=P.W[c]['posted'][n];e=o if k=='long' else o['shorts'][int(k[5:])-1];t=U.token()
def api(q,b=None):
    r=urllib.request.Request('https://www.googleapis.com/youtube/v3/videos?part=status'+q,json.dumps(b).encode() if b else None,{'Authorization':'Bearer '+t,'Content-Type':'application/json'},method='PUT' if b else 'GET')
    try:return json.load(urllib.request.urlopen(r,timeout=60))
    except urllib.error.HTTPError as x:print('refused',x.code,P.why(x));sys.exit(1)
at=P.NOW if w=='now' else D.datetime.fromisoformat(w).replace(tzinfo=P.IST)
s=dict(privacyStatus='public' if w=='now' else 'private',selfDeclaredMadeForKids=False,containsSyntheticMedia=True,embeddable=True,license='youtube',publicStatsViewable=True)
if w!='now':
    if at<P.NOW:print('that time is over');sys.exit(1)
    s['publishAt']=at.astimezone(D.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
api('',dict(id=e['yt'],status=s));r=api('&id='+e['yt'])['items'][0]['status'];print(e['yt'],r['privacyStatus'],r.get('publishAt',''),r.get('uploadStatus'))
e['at']=at.isoformat(timespec='minutes');P.save()
