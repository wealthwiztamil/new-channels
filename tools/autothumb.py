"""autothumb.py <engine v3 folder> <channel> <n>: a thumbnail of its own for a video that has none: the picture of the first scene, moved to the right, and the words of plan/thumbs.txt (or the first words of the title)."""
import os,re,sys
import lint,scenes
from PIL import Image,ImageOps
E,c,n=sys.argv[1],sys.argv[2],int(sys.argv[3]);sys.path.insert(0,E);import thumb
o=f'{E}/logo/thumb_{c}_{n}.jpg'
if os.path.exists(o):sys.exit(print('has one'))
P=[f'{E}/bgs/{scenes.hid(c,p)}.jpg' for p in scenes.scenes(c,n)];f=next((p for p in P if os.path.exists(p)),None)
if not f:sys.exit(print('no picture for it'))
T={tuple(l.split('|')[0].split()):[x.strip() for x in l.split('|')[1:]] for l in open(scenes.R+'/plan/thumbs.txt',encoding='utf8') if '|' in l and l[0]!='#'};L=T.get((c,str(n)))
if not L:
    w=re.sub(r'\s+',' ',re.split(r'[|]',lint.parse(f'{scenes.R}/scripts/{c}/{n:03d}.txt')[0]['title'])[0]).strip().split(' ')[:5];k=(len(w)+1)//2;L=[' '.join(w[:k]),' '.join(w[k:])]
I=Image.open(f).convert('RGB').resize((1450,816));b=Image.new('RGB',(1280,720));b.paste(ImageOps.mirror(I),(265-1450,-48));b.paste(I,(265,-48));b.save('/tmp/bg.jpg',quality=95)
thumb.make('/tmp/bg.jpg',o,[f'{q}:{t}' for q,t in zip(('white','yellow'),L) if t]);print('made',o)
