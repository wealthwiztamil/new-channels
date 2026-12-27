"""reels.py <out.json>: Instagram Reels of every account in one Buffer (key BUFFER_API_KEY), with views, likes, comments, saves, shares, reach.
Buffer renews these numbers about once a day. It has no follower count. The older Buffer (Marketing Tips, Money Mastery) is read by a job in the
private repository, which leaves reels.json in the private branch new-channels-voices; old() reads it from there. Never prints a key."""
import base64,json,os,sys,urllib.request
g=lambda k:os.environ.get(k,'').strip()
KEY=dict(v=('views','plays','videoviews','video_views','impressions'),l=('likes','reactions'),c=('comments',),s=('saves','saved'),sh=('shares','reposts'),r=('reach',),f=('follows',))
def fetch(b):
    def q(s,**v):
        d=json.load(urllib.request.urlopen(urllib.request.Request('https://api.buffer.com',json.dumps(dict(query=s,variables=v)).encode(),{'Authorization':'Bearer '+b,'Content-Type':'application/json','User-Agent':'new-channels'}),timeout=60))
        if d.get('errors'):raise ValueError(str(d['errors'][0].get('message'))[:160])
        return d['data']
    o={}
    for a in q('{ account { organizations { id } } }')['account']['organizations']:
        for c in q('query($o: OrganizationId!) { channels(input: {organizationId: $o}) { id name service } }',o=a['id'])['channels']:
            if c['service']!='instagram':continue
            L=[];after=None;seen=set()
            for _ in range(5):   # the newest 500 are enough
                P=q('query($i: PostsInput!, $a: String) { posts(input: $i, first: 100, after: $a) { pageInfo { hasNextPage endCursor } edges { node { id text sentAt externalLink metrics { type value } } } } }',i=dict(organizationId=a['id'],filter=dict(channelIds=[c['id']],status=['sent'])),a=after)['posts']
                for x in P['edges']:
                    n=x['node'];m={str(k['type']).lower():k['value'] or 0 for k in n.get('metrics') or []};seen|=set(m)
                    L.append(dict(t=(n['text'] or '').strip().split('\n')[0][:120],at=(n['sentAt'] or '')[:10],url=n['externalLink'] or '',id=n.get('id'),**{k:next((int(m[z]) for z in Z if z in m),None) for k,Z in KEY.items()}))
                if not P['pageInfo']['hasNextPage']:break
                after=P['pageInfo']['endCursor']
            o[c['name'].lower()]=L;print('@'+c['name'],len(L),'reels; numbers given:',', '.join(sorted(seen)) or 'none yet')
    return o
def old():
    t=g('OLD_REPO_READ_TOKEN')
    if not t:return {}
    try:return json.load(urllib.request.urlopen(urllib.request.Request('https://api.github.com/repos/wealthwiztamil/tamil-shorts/contents/reels.json?ref=new-channels-voices',headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.github.raw','User-Agent':'dash'}),timeout=60))
    except Exception as e:print('older Reels not read:',type(e).__name__);return {}
def everything():
    """{account: [reels]}; an account that is missing here could not be read"""
    o=old()
    try:
        if g('BUFFER_API_KEY'):o.update(fetch(g('BUFFER_API_KEY')))
    except Exception as e:print('Instagram numbers not read:',type(e).__name__,str(e)[:160] if isinstance(e,ValueError) else '')
    return o
total=lambda L,k:None if not L or all(x.get(k) is None for x in L) else sum(x.get(k) or 0 for x in L)
if __name__=='__main__':json.dump(fetch(g('BUFFER_API_KEY')),open(sys.argv[1],'w'),ensure_ascii=False)
