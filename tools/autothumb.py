"""autothumb.py <engine v3 folder> <channel> <n>: a thumbnail of its own for a video that has none, in the style of its channel (engine thumbx.py; owner, 29 Dec: colourful, content inside, never one model for all).
Order: plan/thumbx.json (a design made by hand) -> art/thumb/<ch>_<n>.png (person or object cut out of the picture drawn for it) or .jpg -> the picture of the first scene. Words: plan/thumbs.txt, else the title."""
import json,os,re,sys
import lint,scenes
E,c,n=sys.argv[1],sys.argv[2],int(sys.argv[3]);sys.path.insert(0,E);import thumbx
R=scenes.R;o=f'{E}/logo/thumb_{c}_{n}.jpg';k=f'{c}_{n}'
if os.path.exists(o) and sys.argv[4:]!=['again']:sys.exit(print('has one'))
full=lambda f:f if not f or f.startswith('/') else f'{R}/{f}' if os.path.exists(f'{R}/{f}') else f
def pair(L):   # one thing, an arrow, the next thing (plan/links.json)
    try:import tallx;return tallx.wide(c,n,L,R)
    except ImportError:return None
S=json.load(open(R+'/plan/thumbx.json',encoding='utf8')) if os.path.exists(R+'/plan/thumbx.json') else {}
q=S.get(k)
if q:
    for a in('cut','bg','shot'):
        if q.get(a):q[a]=full(q[a])
    for z in q.get('cuts',[]):z[0]=full(z[0])
    need=[q[a] for a in('cut','bg','shot') if q.get(a)]+[z[0] for z in q.get('cuts',[])]
    if not all(os.path.exists(f) or os.path.exists(f'{E}/{f}') or os.path.exists(f'{E}/cut/{f}.png') for f in need):print('a picture of the design is not there yet');q=None
if not q:
    P=[f'{E}/bgs/{scenes.hid(c,p)}.jpg' for p in scenes.scenes(c,n)];P=[p for p in P if os.path.exists(p)];art=f'{R}/art/thumb/{k}'
    shot=art+'.jpg' if os.path.exists(art+'.jpg') else P[0] if P else None
    T={tuple(l.split('|')[0].split()):[x.strip() for x in l.split('|')[1:]] for l in open(R+'/plan/thumbs.txt',encoding='utf8') if '|' in l and l[0]!='#'}
    t=re.sub(r'\s+',' ',lint.parse(f'{R}/scripts/{c}/{n:03d}.txt')[0]['title'].split('|')[0]).strip();h=t.split(':')[0].strip();L=T.get((c,str(n)))
    if not L:w=(t.split(':',1)[1] if ':' in t else t).split()[:5];m=(len(w)+1)//2;L=[' '.join(w[:m]),' '.join(w[m:])]
    q=pair(L) if c=='gtc' or not os.path.exists(art+'.jpg') and not os.path.exists(art+'.png') else None   # a face drawn for it comes first, except on Galaxy
    if not q and not shot:sys.exit(print('no picture for it'))
    q=q or thumbx.auto(c,n,L,h[:34],shot,art+'.png' if os.path.exists(art+'.png') else None)
thumbx.draw({k:q},lambda _:o);print('made',o)
