"""links.py: opens every source link of every script and writes plan/links-bad.txt with those that are gone (404, 410, no such site). A site that only refuses robots (401, 403, 429, 5xx) counts as there."""
import concurrent.futures as F,glob,os,re,ssl,urllib.error,urllib.parse,urllib.request
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));U={}
for f in glob.glob(R+'/scripts/*/*.txt')+glob.glob(R+'/plan/links-*.txt'):
    if f.endswith('links-bad.txt'):continue
    for l in open(f,encoding='utf8'):
        if l.startswith('# src:') or '/plan/' in f:
            for u in re.findall(r'https?://[^\s;|]+',l):U.setdefault(u.rstrip('.,)'),set()).add(os.path.relpath(f,R))
def go(u):
    q=urllib.parse.quote(u,safe=":/?#[]@!$&'()*+,;=%~")
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(q,headers={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) Chrome/130 Safari/537.36','Accept':'*/*'}),timeout=30) as r:return u,r.status
        except urllib.error.HTTPError as e:return u,e.code
        except Exception as e:x=type(getattr(e,'reason',e)).__name__
    return u,x
G=dict(F.ThreadPoolExecutor(12).map(go,sorted(U)));bad={u:s for u,s in G.items() if s in(404,410) or s=='gaierror'};odd={u:s for u,s in G.items() if u not in bad and s!=200}
open(R+'/plan/links-bad.txt','w').write(''.join(f"{s} | {u} | {', '.join(sorted(U[u]))}\n" for u,s in sorted(bad.items())))
print(len(G),'links,',len(bad),'gone');print('\n'.join(f'GONE {s} {u} {sorted(U[u])[:3]}' for u,s in bad.items()));print('\n'.join(f'ODD {s} {u}' for u,s in odd.items()))
