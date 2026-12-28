"""see.py: what stands on every channel right now, as everybody sees it (public key, reads only). Twins (same title twice) are named."""
import json,os,re,urllib.parse,urllib.request,collections
import control as K
R=K.R;W=json.load(open(R+'/state/work.json'));A=os.environ['YT_API_KEY'].strip()
def yt(p,**q):return json.load(urllib.request.urlopen('https://www.googleapis.com/youtube/v3/'+p+'?'+urllib.parse.urlencode(dict(q,key=A)),timeout=60))
for c in K.CH:
    k=c['id'];P=W[k]['posted'];own={}
    for n,p in P.items():
        own[p['yt']]=f'video {n}'
        for o in p.get('old',[]):own[o]=f'video {n} OLD'
        for s in p.get('shorts',[]):own[s['yt']]=f'short {n}'
    s=yt('channels',part='statistics',id=c['yt'])['items'][0]['statistics']
    try:up=[x['contentDetails']['videoId'] for x in yt('playlistItems',part='contentDetails',playlistId='UU'+c['yt'][2:],maxResults=50)['items']]
    except Exception as e:up=[];print('list:',getattr(e,'code',''))
    ids=list(dict.fromkeys(up+list(own)));V={}
    for i in range(0,len(ids),50):
        for v in yt('videos',part='snippet,status,contentDetails,statistics',id=','.join(ids[i:i+50]))['items']:V[v['id']]=v
    print('##',k,'subs',s.get('subscriberCount'),'views',s.get('viewCount'),'public',len(up));T=collections.Counter(re.sub(r'\W','',v['snippet']['title']) for v in V.values() if v['status']['privacyStatus']=='public')
    for i in ids:
        v=V.get(i)
        if not v:print('  ',i,own.get(i,''),'NOT VISIBLE (private or deleted)');continue
        if i in own or T[re.sub(r'\W','',v['snippet']['title'])]>1:print('  ',i,own.get(i,'not ours'),v['status']['privacyStatus'],v['contentDetails']['duration'],'views',v['statistics'].get('viewCount'),'TWIN' if T[re.sub(r'\W','',v['snippet']['title'])]>1 else '',v['snippet']['title'][:60])
