"""dash.py <out folder>: data for the owner's own app. Everything is encrypted with DASH_PASSWORD (PBKDF2-SHA256, AES-256-GCM); without it only noise can be read.
Optional: YT_API_KEY (public numbers of every channel), OLD_REPO_READ_TOKEN (stages of the older channel)."""
import base64,datetime as D,glob,json,os,re,shutil,sys,urllib.parse,urllib.request
import limits
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,R+'/tools');import lint
IST=D.timezone(D.timedelta(hours=5,minutes=30));NOW=D.datetime.now(IST);g=lambda k:os.environ.get(k,'').strip();O=sys.argv[1];ST=['voice_running','voice_done','rendering','ready']
import pub,reels,english as EN,control as K
numbers=pub.numbers
def old():
    global OLDP,OLDR
    t=g('OLD_REPO_READ_TOKEN')
    if not t:return None
    try:
        def get(p):return json.load(urllib.request.urlopen(urllib.request.Request('https://api.github.com/repos/wealthwiztamil/tamil-shorts/'+p,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.github+json','User-Agent':'dash'}),timeout=60))
        T=get('git/trees/main?recursive=1')['tree'];n=sum(x['path'].startswith('data/year/scripts/') and x['path'].endswith('.json') for x in T);s=json.loads(base64.b64decode(get('git/blobs/'+next(x['sha'] for x in T if x['path']=='data/year/state.json'))['content']));P=s.get('posted',{}).values();v=(s.get('voice') or {}).get('episodes',[]);rd=s.get('ready',[]);td=sum(str(p.get('slot','')).startswith(NOW.date().isoformat()) for p in P)
        OLDP=[dict(at=str(p.get('slot',''))[:16],yt=p.get('youtube') or '',ig=p.get('instagram_link') or ('x' if p.get('buffer_post') else ''),t=EN.name('old',p.get('episode',0),p.get('title',''))) for p in list(P)];OLDR=rd;return dict(priv=0,posted=len(P),ready=len(rd),rendering=0,voice_done=0,voice_running=len(v),script=n-len(P)-len(rd)-len(v),today=td)
    except Exception as e:print('older channel not read:',type(e).__name__);return None
OLDP=[];OLDR=[];J=lambda f,d:json.load(open(R+f)) if os.path.exists(R+f) else d
def comments(c):
    """the newest 20 comments of a channel; a question is marked"""
    i=c.get('yt') or (c.get('num') or {}).get('id')
    if not i or not g('YT_API_KEY'):return []
    try:
        o=[]
        for x in pub.yt('commentThreads',part='snippet',allThreadsRelatedToChannelId=i,order='time',maxResults=20,textFormat='plainText')['items']:
            s=x['snippet'];t=s['topLevelComment']['snippet'];w=t['textDisplay'][:300];o.append(dict(id=x['id'],v=s.get('videoId',''),t=w,by=t.get('authorDisplayName',''),at=t['publishedAt'][:10],r=s.get('totalReplyCount',0),q=bool(re.search(r'\?|எப்படி|என்ன|எங்க|எவ்வளவு|ஏன்|யார்|epdi|eppadi|enna|evlo|yen\b|how|what|which|why|price|cost',w,re.I))))
        return o
    except Exception as e:print(c['name'],'comments not read:',type(e).__name__,getattr(e,'code',''));return []
def rivals():
    """other channels the owner watches: views a day of their newest videos; hot = twice their own usual"""
    o=[]
    for x in J('/state/competitors.json',[]):
        n=pub.numbers(dict(name=x['handle'],handle=x['handle'],yt=x.get('yt','')))
        if not n:o.append(dict(x,bad=1));continue
        V=[]
        for v in sorted(n['videos'],key=lambda v:v['time'],reverse=True)[:20]:
            d=max(1,(NOW-D.datetime.fromisoformat(v['time'].replace('Z','+00:00'))).total_seconds()/86400);V.append(dict(id=v['id'],t=v['t'],v=v['v'],at=v['at'],d=round(v['v']/d)))
        m=sorted(v['d'] for v in V)[len(V)//2] if V else 0
        for v in V:v['hot']=v['d']>=2*max(m,1)
        o.append(dict(x,name=n.get('title') or x['handle'],subs=n['subs'],views=n['views'],videos=sorted(V,key=lambda v:-v['d'])[:8]))
    return o
def plan(c,w,T):
    """what is due from yesterday to in 7 days: [day, time, kind, number, title, youtube id, reel, why nothing]. The app itself compares it with the clock."""
    import control as K
    o=[];d0=NOW.date()-D.timedelta(days=1)
    if c['id']=='old':
        by={p['at']:p for p in OLDP[-40:]}
        for i in range(37):
            d=(d0+D.timedelta(days=i)).isoformat()
            for t in(('07:11','15:11','23:11') if d<'2027-01-12' else ('11:11','23:11')):
                p=by.get(f'{d}T{t}',{});o+=[[d,t,'Short','',p.get('t',''),p.get('yt',''),'',''],[d,t,'Reel','',p.get('t',''),'',p.get('ig',''),'']]
        return o
    l,sh=K.times(c['id']);P={}
    for n,p in w.get('posted',{}).items():
        if not isinstance(p,dict):continue
        P[p.get('at','')[:16],'Full video']=(n,p.get('yt',''),'')
        for x in p.get('shorts',[]):P[x['at'][:16],'Short']=(n,x.get('yt',''),x.get('reel') or '')
    why='Waiting for your OK' if [n for n in w.get('ready',[]) if K.verdict(c['id'],n)!='ok'] else 'Editing' if w.get('rendering') else 'Voice recording' if w.get('voice_running') else 'No video made yet'
    if K.paused(c['id']):why='Paused by you'
    known=set()
    for i in range(37):
        d=(d0+D.timedelta(days=i)).isoformat()
        for t,k in [(l,'Full video')]+[(x,'Short') for x in sh]:
            n,yt,r=P.get((f'{d}T{t}',k),('','',''));known.add((f'{d}T{t}',k));o.append([d,t,k,n,T.get(int(n),'') if n else '',yt,'','' if n else why])
            if k=='Short' and c.get('ig','').startswith('@'):o.append([d,t,'Reel',n,T.get(int(n),'') if n else '','',str(r) if r else '','' if r else why if not n else 'Reel not sent'])
    off={(at[:10],k) for at,k in P if (at,k) not in known}   # that day's one came at another time: no empty place beside it
    o=[x for x in o if x[3] or (x[0],x[2]) not in off or x[2]=='Short' and len(sh)>1]
    for (at,k),(n,yt,r) in P.items():   # posted at a time that has been changed since
        if (at,k) not in known and at[:10]>=d0.isoformat():o.append([at[:10],at[11:16],k,n,T.get(int(n),''),yt,'',''])
    return o
def build():
    IG=reels.everything();W=json.load(open(R+'/state/work.json'));C=json.load(open(R+'/plan/channels.json'));out=[];det={}
    for c in C:
        k=c['id'];w=W.get(k,{});P={int(a):(b if isinstance(b,dict) else dict(at=str(b))) for a,b in w.get('posted',{}).items()};F={int(os.path.basename(f)[:3]):f for f in glob.glob(f'{R}/scripts/{k}/[0-9]*.txt')};tp=f'{R}/plan/titles-{k}.txt';T=dict(enumerate(open(tp).read().strip().split('\n'),1)) if os.path.exists(tp) else {}
        L=[]
        for n in sorted(set(F)|set(T)):
            h,B=lint.parse(F[n]) if n in F else ({},[]);s='posted' if n in P else next((x for x in reversed(ST) if n in w.get(x,[])),'script' if n in F else 'idea')
            L.append(dict(n=n,t=EN.name(k,n,h.get('title') or T.get(n,'')),s=s,at=P.get(n,{}).get('at','')[:16],yt=P.get(n,{}).get('yt',''),log=w.get('log',{}).get(str(n),[]),x=[[b['name'],[q['say'] for q in b['lines'] if q]] for b in B]))
        cnt={x:sum(v['s']==x for v in L) for x in('posted','ready','rendering','voice_done','voice_running','script','idea')};cnt['today']=sum(p['at'].startswith(NOW.date().isoformat()) for p in P.values())
        SEEN={q['id'] for q in (numbers(c) or {}).get('videos',[])};cnt['priv']=sum(p.get('yt') not in SEEN and (bool(p.get('private')) or p['at'][:16]>NOW.strftime('%Y-%m-%dT%H:%M')) for p in P.values())   # on YouTube as Private: the owner calls this Ready
        cnt['failed']=len(w.get('failed',[]));sp=f'{R}/plan/shorts-{k}.txt';S2=open(sp).read().strip().split('\n') if os.path.exists(sp) else []
        for v in L:v['sh']=[x for x in S2[v['n']-1:v['n']] if not EN.ta(x)]
        out.append(dict(plan=plan(c,w,{v['n']:v['t'] for v in L}),logo=os.path.exists(f'{R}/dash/logos/{k}.jpg'),reels=IG.get(c['ig'].lstrip('@').lower()) if c['ig'].startswith('@') else None,id=k,name=c.get('en') or c['name'],color=c['color'],yt=c['yt'],ig=c['ig'] if c['ig'].startswith('@') else '',per=c['per_day'],times=[c['long'][0],c['short'][0]],stage=cnt,num=numbers(c)));det[k]=L
    o=dict(logo=True,id='old',name='Marketing Tips Tamil',handle='@marketingtipstamil',color='#444f5a',yt='',ig='@marketingtipstamil',per=3,times=['',''],stage=old(),reels=IG.get('marketingtipstamil'));o['plan']=plan(o,{},{});o['num']=numbers(o);out.append(o)
    for w in json.load(open(R+'/plan/watch.json')):out.append(dict(w,logo=os.path.exists(f"{R}/dash/logos/{w['id']}.jpg"),ig='',per=1,times=['',''],stage=None,watch=1,num=numbers(w)))
    Y={}   # YouTube id or Reel link -> the English name
    for k,L in det.items():
        for n,p in W.get(k,{}).get('posted',{}).items():
            q=next((v['t'] for v in L if v['n']==int(n)),'')
            if isinstance(p,dict):Y[p.get('yt')]=q;Y.update({x.get('yt'):q+' (Short)' for x in p.get('shorts',[])})
    for p in OLDP:Y[p['yt']]=p['t'];Y[p['ig']]=p['t']
    for c in out:
        for v in (c['num'] or {}).get('videos',[]):v['t']=Y.get(v['id']) or EN.auto(v['t'])
        for v in c['reels'] or [] if 'reels' in c else []:v['t']=Y.get(v.get('url')) or EN.auto(v.get('t') or 'Reel')
    EN.save()
    hp=R+'/state/history.json';H=json.load(open(hp)) if os.path.exists(hp) else {}
    now={c['id']:[c['num']['subs'],c['num']['views'],sum(v['l'] for v in c['num']['videos']),sum(v['c'] or 0 for v in c['num']['videos'])] for c in out if c['num']}
    if now:H[NOW.date().isoformat()]=now;H=dict(sorted(H.items())[-400:]);json.dump(H,open(hp,'w'),separators=(',',':'))
    pp=R+'/dash/problems.json';return dict(at=NOW.isoformat(timespec='minutes'),ch=out,hist=H,problems=json.load(open(pp)) if os.path.exists(pp) else [],door=J('/state/worker.json',{}).get('url',''),order=K.load()['order'],paused={c['id']:K.paused(c['id']) for c in C},said={k:{n:x.get('say') for n,x in v.items()} for k,v in K.load()['verdict'].items()},ats=K.load()['at'],oldready=[dict(n=int(n),t=EN.N.get(('old',int(n)),f'Episode {n}')) for n in OLDR if str(n).isdigit()],comments=[dict(x,c=c['id']) for c in out for x in comments(c)],rivals=rivals(),cal=J('/plan/calendar.json',[]),leads=J('/state/leads.json',[])[-1000:],ideas=[x for x in J('/state/notes.json',[]) if x.get('kind') in('idea','topic')][-60:]),det
if __name__=='__main__':
    pw=g('DASH_PASSWORD')
    if len(pw)<8:sys.exit('DASH_PASSWORD is missing or shorter than 8 letters')
    m,det=build();m['limits']=limits.build();json.dump(m['limits'],open('/tmp/limits.json','w'));shutil.rmtree(O,ignore_errors=True);shutil.copytree(R+'/dash',O,ignore=shutil.ignore_patterns('problems.json'));salt=base64.b64decode(open(R+'/state/salt').read());N=600000;key=PBKDF2HMAC(hashes.SHA256(),32,salt,N).derive(pw.encode())
    def enc(name,x):iv=os.urandom(12);open(f'{O}/{name}.enc','wb').write(iv+AESGCM(key).encrypt(iv,json.dumps(x,ensure_ascii=False).encode(),name.encode()))
    V=os.environ.get('INTROS','/tmp/intros');m['intros']=[]
    for c in m['ch']:
        v=f"{V}/{c['id']}.mp4"
        if os.path.exists(v):n='intro_'+c['id'];iv=os.urandom(12);open(f'{O}/{n}.enc','wb').write(iv+AESGCM(key).encrypt(iv,open(v,'rb').read(),n.encode()));m['intros'].append(c['id'])
    if os.path.isdir(R+'/docs/files'):shutil.copytree(R+'/docs/files',O+'/docs')
    import notespage;notespage.build(O)
    m['watch']=[]
    for f in glob.glob(os.environ.get('VIEW','/tmp/view')+'/*.enc'):   # encrypted already, with the same key
        n=os.path.basename(f)[:-4]
        if re.fullmatch(r'[a-z]+_\d+\w*',n):shutil.copy(f,f'{O}/w_{n}.enc');m['watch'].append(n)
    json.dump(dict(subs=[[c['id'],c['name'],c['num']['subs']] for c in m['ch'] if c.get('num')],hot=[[x['handle'],v['id'],v['t'],v['d']] for x in m['rivals'] for v in x.get('videos',[]) if v['hot'] and v['d']>=100 and v['at']>=(NOW-D.timedelta(days=5)).date().isoformat()]),open('/tmp/facts.json','w'))
    enc('main',m)
    for k,L in det.items():enc(k,L)
    json.dump(dict(salt=base64.b64encode(salt).decode(),n=N),open(O+'/lock.json','w'));print('built',len(m['ch']),'channels,',sum(len(x) for x in det.values()),'videos')
