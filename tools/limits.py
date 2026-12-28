"""limits.py: how much of every free service is used, what is left and when it starts anew. For the app's page "Limits" and the alerts (health.py).
Kaggle and Cloudflare tell nobody their count from outside: those two are our own estimate, and say so. GitHub is counted from the runs themselves."""
import calendar,datetime as D,json,math,os,urllib.request
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));U=D.timezone.utc;IST=D.timezone(D.timedelta(hours=5,minutes=30))
def api(p):
    return json.load(urllib.request.urlopen(urllib.request.Request('https://api.github.com/repos/wealthwiztamil/tamil-shorts/'+p,headers={'Authorization':'Bearer '+os.environ['OLD_REPO_READ_TOKEN'],'Accept':'application/vnd.github+json','User-Agent':'limits'}),timeout=60))
J=lambda f,d:json.load(open(R+f)) if os.path.exists(R+f) else d
T=lambda s:D.datetime.fromisoformat(s.replace('Z','+00:00'))
def github(now):
    a=now.replace(day=1,hour=0,minute=0,second=0,microsecond=0);n=0
    for p in range(1,11):
        L=api(f'actions/runs?created=%3E={a:%Y-%m-%d}&per_page=100&page={p}')['workflow_runs']
        for r in L:
            if r['status']=='completed' and r['conclusion']!='skipped':n+=max(1,min(360,math.ceil((T(r['updated_at'])-T(r['run_started_at'])).total_seconds()/60)))
        if len(L)<100:break
    return n
def gpu(now):
    s=now.replace(hour=0,minute=0,second=0,microsecond=0)-D.timedelta(days=(now.weekday()-5)%7)   # Saturday 00:00 UTC
    old=sum('voice (run' in c['commit']['message'] for c in api(f'commits?sha=main&since={s:%Y-%m-%dT%H:%M:%SZ}&per_page=100'))*2
    our=sum(x['h'] for x in J('/state/auto.json',{}).get('gpulog',[]) if T(x['at'])>=s)
    return old+our,s+D.timedelta(days=7)
def build():
    now=D.datetime.now(U);o=[]
    def add(id,name,used,all_,unit,reset,what,full,do,link,est=False):o.append(dict(id=id,name=name,used=used if used is None else round(used,1),all=all_,unit=unit,reset=reset and reset.astimezone(IST).isoformat(timespec='minutes'),what=what,full=full,do=do,link=link,est=est))
    try:h,r=gpu(now)
    except Exception as e:print('kaggle estimate:',type(e).__name__);h,r=None,None
    add('kaggle','Kaggle graphics (GPU)',h,30,'hours a week',r,'Records the voices quickly','Voices wait until the reset. The slower processor jobs go on, they do not use these hours.','Nothing to do. For the exact figure open Kaggle, Settings, Quotas.','https://www.kaggle.com/settings',True)
    add('kagglecpu','Kaggle processor jobs',sum((now-T(j['at'])).total_seconds()<12*3600 and not j.get('gpu') for j in J('/state/auto.json',{}).get('jobs',[])),5,'jobs at the same time',None,'Records the voices slowly, no weekly limit, 12 hours a job','The next voice waits for a free place.','Nothing to do. It starts by itself.','https://www.kaggle.com/work')
    try:m=github(now)
    except Exception as e:print('github count:',type(e).__name__);m=None
    d=D.datetime(now.year+(now.month==12),now.month%12+1,1,tzinfo=U)
    add('github','GitHub minutes, private store',m,2000,'minutes a month',d,'Makes and posts Marketing Tips Tamil, starts every voice','Marketing Tips stops posting until the 1st.','At 1,800 tell Claude: "GitHub minutes save pannu". The exact figure is under Billing, Usage.','https://github.com/settings/billing/usage')
    add('github2','GitHub minutes, public store',None,None,'no limit',None,'Makes and uploads the videos of the six new channels','','','https://github.com/wealthwiztamil/new-channels/actions')
    mid=(now+D.timedelta(days=1)).replace(hour=0,minute=0,second=0,microsecond=0)
    add('cloudflare','Cloudflare pictures',None,130,'pictures a day',mid,'Draws the pictures','No new pictures until the reset; footage is used.','Nothing to do. It tries again by itself.','https://dash.cloudflare.com',True)
    W=J('/state/work.json',{});pt=now.astimezone(D.timezone(D.timedelta(hours=-8)));day=now.astimezone(IST).date().isoformat();P=[p for w in W.values() for p in w.get('posted',{}).values() if isinstance(p,dict)];td=sum(x.get('at','')[:10]==day for p in P for x in [p]+p.get('shorts',[]))
    add('youtube','YouTube uploads',td,100,'uploads a day in one Google project',(pt+D.timedelta(days=1)).replace(hour=0,minute=0,second=0,microsecond=0),'Uploads the full videos and Shorts','The upload is tried again the next day.','Nothing to do.','https://console.cloud.google.com/apis/api/youtube.googleapis.com/quotas',True)
    add('buffer','Buffer (Instagram)',3,3,'channels in one free account',None,'Posts the Reels','No fourth Instagram account fits into the new Buffer. The older Buffer holds Marketing Tips and Money Mastery, so one place is left there.','Connect Zero Light in the older Buffer. Wallet needs one more place.','https://publish.buffer.com')
    E={k:v for k,v in J('/state/expiry.json',{}).items() if k!='_'};K_=[]
    for k,v in E.items():
        n=(D.date.fromisoformat(v)-now.astimezone(IST).date()).days if v else None;K_.append(dict(k=k,till=v,left=n))
    return dict(at=now.astimezone(IST).isoformat(timespec='minutes'),items=o,keys=K_)
if __name__=='__main__':print(json.dumps(build(),ensure_ascii=False,indent=1))
