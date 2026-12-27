"""footage.py nasa|pixabay|pexels "search words" [n]: free footage into footage/, with its credit in footage/credits.json.
NASA needs no key (public domain; no NASA logo, no recognisable people as endorsement). Pixabay needs PIXABAY_API_KEY (Pexels gives no new keys since Dec 2026)."""
import json,os,sys,re,urllib.error,urllib.request as U,urllib.parse as P
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));D=R+'/footage'
def get(u,h={}):return U.urlopen(U.Request(u,headers={'User-Agent':'new-channels/1.0',**h}),timeout=60).read()
esc=lambda u:P.quote(u.replace('http://','https://'),safe=':/?=&%~')
def nasa(q,n):
    for i in json.loads(get('https://images-api.nasa.gov/search?'+P.urlencode(dict(q=q,media_type='video'))))['collection']['items'][:n]:
        F=[f for f in json.loads(get(esc(i['href']))) if f.endswith('.mp4')];b=next((f for k in('~large','~orig','~medium','~mobile') for f in F if k in f),F[0] if F else None)
        if b:d=i['data'][0];yield d['nasa_id'],esc(b),dict(title=d['title'],by='NASA '+(d.get('center') or ''),page='https://images.nasa.gov/details/'+P.quote(d['nasa_id']))
def pexels(q,n):
    for v in json.loads(get('https://api.pexels.com/videos/search?'+P.urlencode(dict(query=q,per_page=n,orientation='landscape')),{'Authorization':os.environ['PEXELS_API_KEY']}))['videos']:
        f=min((f for f in v['video_files'] if f['file_type']=='video/mp4'),key=lambda f:abs((f.get('width') or 0)-1920));yield f"pexels-{v['id']}",f['link'],dict(title=q,by=v['user']['name']+' / Pexels',page=v['url'])
def pixabay(q,n):
    try:J=json.loads(get('https://pixabay.com/api/videos/?'+P.urlencode(dict(key=os.environ['PIXABAY_API_KEY'],q=q,per_page=max(3,n),safesearch='true'))))
    except urllib.error.HTTPError as e:sys.exit(f'Pixabay answered {e.code}')  # never print the address: the key is in it
    for v in J['hits'][:n]:
        f=next(v['videos'][k] for k in('large','medium','small') if v['videos'].get(k,{}).get('url'));yield f"pixabay-{v['id']}",f['url'],dict(title=q,by=v['user']+' / Pixabay',page=v['pageURL'])
if __name__=='__main__':
    os.makedirs(D,exist_ok=True);c=D+'/credits.json';C=json.load(open(c)) if os.path.exists(c) else {}
    for k,u,m in dict(nasa=nasa,pixabay=pixabay,pexels=pexels)[sys.argv[1]](sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 3):
        o=re.sub(r'[^\w-]+','_',k)[:80]+'.mp4';open(f'{D}/{o}','wb').write(get(u));C[o]=m;print(o,m['by'])
    json.dump(C,open(c,'w'),ensure_ascii=False,indent=1)
