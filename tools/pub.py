"""pub.py: the numbers of every channel, read in the best way that is open:
1 YT_API_KEY, 2 one of the channels' own keys if it may read, 3 the public pages (channel page and video feed, newest 15 videos; subscribers rounded as YouTube shows them).
numbers(c) -> dict(subs, views, n, videos=[{id,t,at,time,v,l,c}], how) or None"""
import html,json,os,re,urllib.error,urllib.parse,urllib.request
g=lambda k:os.environ.get(k,'').strip();_t=None
UA={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0 Safari/537.36','Accept-Language':'en-US,en;q=0.9','Cookie':'SOCS=CAI'}
def token():
    """an access token of one of our own channels that may read, or ''"""
    global _t
    if _t is None:
        _t=''
        for k in [x for x in os.environ if x.startswith('YT_REFRESH_') and g(x)]:
            try:
                q=json.load(urllib.request.urlopen('https://oauth2.googleapis.com/token',urllib.parse.urlencode(dict(client_id=g('YT_CLIENT_ID'),client_secret=g('YT_CLIENT_SECRET'),refresh_token=g(k),grant_type='refresh_token')).encode(),timeout=30))
                if set(q.get('scope','').split())&{'https://www.googleapis.com/auth/youtube','https://www.googleapis.com/auth/youtube.readonly','https://www.googleapis.com/auth/youtube.force-ssl'}:_t=q['access_token'];break
            except Exception:pass
    return _t
def yt(p,**q):
    h={}
    if g('YT_API_KEY'):q['key']=g('YT_API_KEY')
    else:h={'Authorization':'Bearer '+token()}
    return json.load(urllib.request.urlopen(urllib.request.Request('https://www.googleapis.com/youtube/v3/'+p+'?'+urllib.parse.urlencode(q),headers=h),timeout=40))
def api(c):
    a=yt('channels',part='statistics,contentDetails,snippet',**(dict(id=c['yt']) if c.get('yt') else dict(forHandle=c['handle'])))['items'][0];s=a['statistics'];v=[];ids=[];pg={}
    try:
        for _ in range(6):   # the newest 300
            q=yt('playlistItems',part='contentDetails',maxResults=50,playlistId=a['contentDetails']['relatedPlaylists']['uploads'],**pg);ids+=[x['contentDetails']['videoId'] for x in q['items']]
            if not q.get('nextPageToken'):break
            pg=dict(pageToken=q['nextPageToken'])
    except urllib.error.HTTPError:pass   # a channel without a public video has no list
    for z in range(0,len(ids),50):
        for x in yt('videos',part='snippet,statistics,status',id=','.join(ids[z:z+50]))['items']:
            if x['status']['privacyStatus']!='public':continue
            n=x['statistics'];v.append(dict(id=x['id'],t=x['snippet']['title'],at=x['snippet']['publishedAt'][:10],time=x['snippet']['publishedAt'],v=int(n.get('viewCount',0)),l=int(n.get('likeCount',0)),c=int(n.get('commentCount',0))))
    return dict(subs=int(s.get('subscriberCount',0)),views=int(s.get('viewCount',0)),n=int(s.get('videoCount',0)),videos=v,how='api',id=a['id'],title=a.get('snippet',{}).get('title',''))
def num(s):
    s=s.replace(' thousand','K').replace(' million','M')
    m=re.match(r'([\d.,]+)\s*([KMB]?)',s.strip());return int(float(m[1].replace(',',''))*dict(K=1e3,M=1e6,B=1e9).get(m[2],1)) if m else 0
def get(u):return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read().decode('utf8','replace')
def page(c):
    p=get('https://www.youtube.com/'+(f"channel/{c['yt']}" if c.get('yt') else c['handle'])+'/about?hl=en&gl=US')
    i=c.get('yt') or (re.search(r'"(?:externalId|browseId)":"(UC[\w-]{22})"',p) or [0,''])[1]
    s=re.search(r'"subscriberCountText":"([\d.,]+[KMB]?)',p) or re.search(r'"accessibilityLabel":"([\d.,]+ ?(?:thousand|million)?) subscribers?',p);n=re.search(r'"videoCountText":"([\d.,]+[KMB]?)',p) or re.search(r'subscribers?, ([\d.,]+) videos?"',p);w=re.search(r'"viewCountText":"([\d.,]+)',p)
    if not i:raise ValueError('no channel id')
    v=[]
    try:
        for x in re.findall(r'<entry>.*?</entry>',get('https://www.youtube.com/feeds/videos.xml?channel_id='+i),re.S):
            f=lambda r,d='':(re.search(r,x,re.S) or [0,d])[1]
            v.append(dict(id=f(r'<yt:videoId>(.*?)<'),t=html.unescape(f(r'<title>(.*?)<')),at=f(r'<published>(.*?)<')[:10],time=f(r'<published>(.*?)<'),v=int(f(r'views="(\d+)"','0')),l=int(f(r'starRating count="(\d+)"','0')),c=None))
    except urllib.error.HTTPError as e:print(c['name'],'feed: HTTP',e.code)
    return dict(subs=num(s[1]) if s else 0,views=num(w[1]) if w else sum(q['v'] for q in v),n=num(n[1]) if n else len(v),videos=v,how='page',id=i)
def numbers(c):
    for f in ([api] if g('YT_API_KEY') or token() else [])+[page]:
        try:return f(c)
        except Exception as e:print(c.get('name') or c.get('handle'),f.__name__,'not read:',type(e).__name__,getattr(e,'code',''))
if __name__=='__main__':
    R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));L=json.load(open(R+'/plan/channels.json'))+[dict(name="Marketing Tips Tamil",handle="@marketingtipstamil")]+json.load(open(R+"/plan/watch.json"))
    for c in L:
        n=numbers(c);print(c['name'],'|',{k:v for k,v in (n or {}).items() if k!='videos'},'| newest:',[(x['time'][:16],x['v'],x['l'],x['c']) for x in (n or {}).get('videos',[])[:3]])
