"""dash.py <out folder>: data for the owner's own app. Everything is encrypted with DASH_PASSWORD (PBKDF2-SHA256, AES-256-GCM); without it only noise can be read.
Optional: YT_API_KEY (public numbers of every channel), OLD_REPO_READ_TOKEN (stages of the older channel)."""
import base64,datetime as D,glob,json,os,shutil,sys,urllib.parse,urllib.request
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,R+'/tools');import lint
IST=D.timezone(D.timedelta(hours=5,minutes=30));NOW=D.datetime.now(IST);g=lambda k:os.environ.get(k,'').strip();O=sys.argv[1];ST=['voice_running','voice_done','rendering','ready']
def yt(p,**q):return json.load(urllib.request.urlopen('https://www.googleapis.com/youtube/v3/'+p+'?'+urllib.parse.urlencode(dict(q,key=g('YT_API_KEY'))),timeout=40))
def numbers(c):
    """subscribers, views and the newest 300 public videos of one channel"""
    if not g('YT_API_KEY'):return None
    try:
        a=yt('channels',part='statistics,contentDetails',**(dict(id=c['yt']) if c.get('yt') else dict(forHandle=c['handle'])))['items'][0];s=a['statistics'];v=[]
        ids=[];pg={}
        try:
            for _ in range(6):   # the newest 300
                q=yt('playlistItems',part='contentDetails',maxResults=50,playlistId=a['contentDetails']['relatedPlaylists']['uploads'],**pg);ids+=[x['contentDetails']['videoId'] for x in q['items']]
                if not q.get('nextPageToken'):break
                pg=dict(pageToken=q['nextPageToken'])
        except urllib.error.HTTPError:pass   # a channel without a public video has no list
        for z in range(0,len(ids),50):v+=[dict(id=x['id'],t=x['snippet']['title'],at=x['snippet']['publishedAt'][:10],v=int(x['statistics'].get('viewCount',0)),l=int(x['statistics'].get('likeCount',0)),c=int(x['statistics'].get('commentCount',0))) for x in yt('videos',part='snippet,statistics',id=','.join(ids[z:z+50]))['items']]
        return dict(subs=int(s.get('subscriberCount',0)),views=int(s.get('viewCount',0)),n=int(s.get('videoCount',0)),videos=v)
    except Exception as e:print(c['name'],'numbers not read:',type(e).__name__);return None
def insta():
    """{instagram name: [reels]} with likes, comments, views as Buffer reports them; None without the key"""
    b=g('BUFFER_API_KEY')
    if not b:return None
    def q(s,**v):
        d=json.load(urllib.request.urlopen(urllib.request.Request('https://api.buffer.com',json.dumps(dict(query=s,variables=v)).encode(),{'Authorization':'Bearer '+b,'Content-Type':'application/json','User-Agent':'new-channels'}),timeout=60))
        if d.get('errors'):raise ValueError(str(d['errors'][0].get('message'))[:160])
        return d['data']
    try:
        o={}
        for a in q('{ account { organizations { id } } }')['account']['organizations']:
            for c in q('query($o: OrganizationId!) { channels(input: {organizationId: $o}) { id name service } }',o=a['id'])['channels']:
                if c['service']!='instagram':continue
                L=[]
                for x in q('query($i: PostsInput!) { posts(input: $i, first: 100) { edges { node { text sentAt externalLink metrics { type value } } } } }',i=dict(organizationId=a['id'],filter=dict(channelIds=[c['id']],status=['sent'])))['posts']['edges']:
                    n=x['node'];m={str(k['type']).lower():k['value'] or 0 for k in n.get('metrics') or []};L.append(dict(t=(n['text'] or '').split('\n')[0][:120],at=(n['sentAt'] or '')[:10],url=n['externalLink'] or '',v=int(m.get('views') or m.get('plays') or m.get('reach') or 0),l=int(m.get('likes') or m.get('reactions') or 0),c=int(m.get('comments') or 0)))
                o[c['name'].lower()]=L
        return o
    except Exception as e:print('Instagram numbers not read:',type(e).__name__,str(e)[:160] if isinstance(e,ValueError) else '');return None
def old():
    t=g('OLD_REPO_READ_TOKEN')
    if not t:return None
    try:
        def get(p):return json.load(urllib.request.urlopen(urllib.request.Request('https://api.github.com/repos/wealthwiztamil/tamil-shorts/'+p,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.github+json','User-Agent':'dash'}),timeout=60))
        T=get('git/trees/main?recursive=1')['tree'];n=sum(x['path'].startswith('data/year/scripts/') and x['path'].endswith('.json') for x in T);s=json.loads(base64.b64decode(get('git/blobs/'+next(x['sha'] for x in T if x['path']=='data/year/state.json'))['content']));P=s.get('posted',{}).values();v=(s.get('voice') or {}).get('episodes',[]);rd=s.get('ready',[]);td=sum(str(p.get('slot','')).startswith(NOW.date().isoformat()) for p in P)
        return dict(posted=len(P),ready=len(rd),rendering=0,voice_done=0,voice_running=len(v),script=n-len(P)-len(rd)-len(v),today=td)
    except Exception as e:print('older channel not read:',type(e).__name__);return None
def build():
    IG=insta();W=json.load(open(R+'/state/work.json'));C=json.load(open(R+'/plan/channels.json'));out=[];det={}
    for c in C:
        k=c['id'];w=W.get(k,{});P={int(a):(b if isinstance(b,dict) else dict(at=str(b))) for a,b in w.get('posted',{}).items()};F={int(os.path.basename(f)[:3]):f for f in glob.glob(f'{R}/scripts/{k}/[0-9]*.txt')};tp=f'{R}/plan/titles-{k}.txt';T=dict(enumerate(open(tp).read().strip().split('\n'),1)) if os.path.exists(tp) else {}
        L=[]
        for n in sorted(set(F)|set(T)):
            h,B=lint.parse(F[n]) if n in F else ({},[]);s='posted' if n in P else next((x for x in reversed(ST) if n in w.get(x,[])),'script' if n in F else 'idea')
            L.append(dict(n=n,t=h.get('title') or T.get(n,''),s=s,at=P.get(n,{}).get('at','')[:16],yt=P.get(n,{}).get('yt',''),log=w.get('log',{}).get(str(n),[]),x=[[b['name'],[q['say'] for q in b['lines'] if q]] for b in B]))
        cnt={x:sum(v['s']==x for v in L) for x in('posted','ready','rendering','voice_done','voice_running','script','idea')};cnt['today']=sum(p['at'].startswith(NOW.date().isoformat()) for p in P.values())
        cnt['failed']=len(w.get('failed',[]));sp=f'{R}/plan/shorts-{k}.txt';S2=open(sp).read().strip().split('\n') if os.path.exists(sp) else []
        for v in L:v['sh']=([v['t'].split(' | ')[0]] if c['short'][0] else [])+S2[v['n']-1:v['n']]
        out.append(dict(reels=(IG or {}).get(c['ig'].lstrip('@').lower()) if c['ig'].startswith('@') else None,id=k,name=c['name'],color=c['color'],yt=c['yt'],ig=c['ig'] if c['ig'].startswith('@') else '',per=c['per_day'],times=[c['long'][0],c['short'][0]],stage=cnt,num=numbers(c)));det[k]=L
    o=dict(id='old',name='Marketing Tips Tamil',handle='@marketingtipstamil',color='#444f5a',yt='',ig='@marketingtipstamil',per=3,times=['',''],stage=old());o['num']=numbers(o);out.append(o)
    hp=R+'/state/history.json';H=json.load(open(hp)) if os.path.exists(hp) else {}
    now={c['id']:[c['num']['subs'],c['num']['views']] for c in out if c['num']}
    if now:H[NOW.date().isoformat()]=now;H=dict(sorted(H.items())[-400:]);json.dump(H,open(hp,'w'),separators=(',',':'))
    pp=R+'/dash/problems.json';return dict(at=NOW.isoformat(timespec='minutes'),ch=out,hist=H,problems=json.load(open(pp)) if os.path.exists(pp) else []),det
if __name__=='__main__':
    pw=g('DASH_PASSWORD')
    if len(pw)<8:sys.exit('DASH_PASSWORD is missing or shorter than 8 letters')
    m,det=build();shutil.rmtree(O,ignore_errors=True);shutil.copytree(R+'/dash',O,ignore=shutil.ignore_patterns('problems.json'));salt=base64.b64decode(open(R+'/state/salt').read());N=600000;key=PBKDF2HMAC(hashes.SHA256(),32,salt,N).derive(pw.encode())
    def enc(name,x):iv=os.urandom(12);open(f'{O}/{name}.enc','wb').write(iv+AESGCM(key).encrypt(iv,json.dumps(x,ensure_ascii=False).encode(),name.encode()))
    enc('main',m)
    for k,L in det.items():enc(k,L)
    json.dump(dict(salt=base64.b64encode(salt).decode(),n=N),open(O+'/lock.json','w'));print('built',len(m['ch']),'channels,',sum(len(x) for x in det.values()),'videos')
