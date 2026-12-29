"""autothumb.py <engine v3 folder> <channel> <n>: a thumbnail of its own for a video that has none: the picture of the first scene, moved to the right, and the words of plan/thumbs.txt (or the first words of the title)."""
import os,re,sys
import lint,scenes
from PIL import Image,ImageOps
E,c,n=sys.argv[1],sys.argv[2],int(sys.argv[3]);sys.path.insert(0,E);import thumb
o=f'{E}/logo/thumb_{c}_{n}.jpg'
if os.path.exists(o):sys.exit(print('has one'))
P=[f'{E}/bgs/{scenes.hid(c,p)}.jpg' for p in scenes.scenes(c,n)];f=next((p for p in P if os.path.exists(p)),None)
art=f'{scenes.R}/art/thumb/{c}_{n}.jpg';art=art if os.path.exists(art) else None   # drawn for this thumbnail: a face or an object, plan/thumbpics.txt
if not(f or art):sys.exit(print('no picture for it'))
T={tuple(l.split('|')[0].split()):[x.strip() for x in l.split('|')[1:]] for l in open(scenes.R+'/plan/thumbs.txt',encoding='utf8') if '|' in l and l[0]!='#'};L=T.get((c,str(n)))
if not L:
    w=re.sub(r'\s+',' ',re.split(r'[|]',lint.parse(f'{scenes.R}/scripts/{c}/{n:03d}.txt')[0]['title'])[0]).strip().split(' ')[:5];k=(len(w)+1)//2;L=[' '.join(w[:k]),' '.join(w[k:])]
if art:
    L=[x for x in L if x];k=n%3
    if k==0:thumb.make(art,o,[f'{q}:{t}' for q,t in zip(('white','yellow'),L)])
    elif k==1:ImageOps.mirror(Image.open(art).convert('RGB')).save('/tmp/am.jpg',quality=95);thumb.styled('/tmp/am.jpg',o,L,4)
    else:thumb.make(art,o,[f'{q}:{t}' for q,t in zip(('yellow','white'),L)],W=640)
    sys.exit(print('made',o,'own picture',k))
st=(n+['fintech','gtc','wallet','vazhi','nattu','kalam'].index(c))%6;L=[x for x in L if x]
if st<5:   # five other arrangements in turn (owner, 28 Dec: never the same template twice)
    A,B=dict(fintech=('#0b4f3c','#0f7d5f'),gtc=('#1b2a86','#3a4fc4'),wallet=('#123a63','#1f6fae'),vazhi=('#6b2a18','#a9552f'),nattu=('#8a2d0f','#d8641f'),kalam=('#12102e','#3a2a78'))[c];thumb.styled(f,o,L,[0,2,1,4,3][st],A,B);sys.exit(print('made',o,'style',st))
I=Image.open(f).convert('RGB').resize((1450,816));b=Image.new('RGB',(1280,720));b.paste(ImageOps.mirror(I),(265-1450,-48));b.paste(I,(265,-48));b.save('/tmp/bg.jpg',quality=95)
thumb.make('/tmp/bg.jpg',o,[f'{q}:{t}' for q,t in zip(('white','yellow'),L) if t]);print('made',o)
