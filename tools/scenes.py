"""scenes.py pictures <folder> <channel n>... | clips <engine folder> <channel n>
pictures: one realistic picture for every scene line "[name | what the picture shows]" (FLUX.2 on Cloudflare, free daily part), named by its words, so the same scene is never drawn twice.
clips: real moving footage for the same scenes: NASA for Zero Light, Pixabay for all; taken only when its own tags hold the words of the scene. Writes scenes.json for the engine."""
import base64,glob,hashlib,json,os,re,subprocess,sys,time,urllib.error,urllib.request,uuid
import lint,meta
R=lint.__file__.rsplit('/tools/',1)[0];g=lambda k:os.environ.get(k,'').strip()
LOOK=dict(fintech='modern Indian setting',gtc='small town Tamil Nadu, India, warm light',wallet='American home or street',vazhi='Tamil Nadu, India, village life, golden light, timeless, no modern things unless named',nattu='Indian setting, extreme close up macro photography, bright clear colours',kalam='cinematic documentary, dark, vast, mysterious, blue tones')
def clean(p):
    """a drawing machine shows "cutaway with rooms" as a doll's house and writes false letters: such words are left out"""
    p=re.sub(r'\b[Bb]ike(s?)\b',r'Indian commuter motorcycle\1',p)   # "bike" was drawn as a bicycle
    if re.search(r'\b(phone|laptop|tablet|computer|monitor)\b',p,re.I) and not re.search(r'pocket|broken|dead|switched off|dark screen',p):   # a white, empty screen looked like a mistake (owner, 28 Dec)
        p=re.sub(r'\b(an? |with )*(blank|empty|three blank) (search result|chat box|cards?|screen)','a colourful page',p)
        p+=', the screen is lit and full of colour with '+('a street map and a red pin' if re.search('map|search|shop|location',p) else 'small coloured tiles and photographs')
    q=[re.sub(r'\b(a )?(giant |glass |real looking )*(cutaway|cross section) (of |view of )?(a |an |the )?','',x).strip() for x in p.split(',') if not re.search(r'cutaway with|cut away|rooms|thin pipes|arrows|label',x)] or [re.sub(r'(giant )?cutaway of (a )?','',p.split(',')[0]).split(' with ')[0]]
    q=', '.join(x for x in q if x) or p;return re.sub(r'\b(street|sign ?board|shop) sign\b|\bsign board\b','blank sign board without writing',re.sub(r'old Tamil letters','an old weathered stone',q))
hid=lambda c,p:'ft_'+hashlib.sha1((c+'|'+clean(p).lower()).encode()).hexdigest()[:12]
def scenes(c,n):return [b['pic'] for b in lint.parse(f'{R}/scripts/{c}/{n:03d}.txt')[1] if b['pic'] and not re.match('end$|முடிவு',b['name'],re.I)]
def longer(c,n):return [b['pic'] for b in lint.parse(f'{R}/scripts/{c}/{n:03d}.txt')[1] if  b['pic'] and not re.match('end$|முடிவு',b['name'],re.I) and sum(bool(x) for x in b['lines'])>4]
def flux(o,what,model='@cf/black-forest-labs/flux-2-klein-4b'):
    b=uuid.uuid4().hex;F=dict(prompt=what,width='1280',height='720');d=''.join(f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n' for k,v in F.items())+f'--{b}--\r\n'
    r=json.load(urllib.request.urlopen(urllib.request.Request(f"https://api.cloudflare.com/client/v4/accounts/{g('CF_ACCOUNT_ID')}/ai/run/{model}",d.encode(),{'Authorization':'Bearer '+g('CF_API_TOKEN'),'Content-Type':'multipart/form-data; boundary='+b}),timeout=180));open(o,'wb').write(base64.b64decode(r['result']['image']))
def pictures(D,W):
    os.makedirs(D,exist_ok=True);new=0
    for c,n in W:
        for p,far in [(p,'') for p in scenes(c,n)]+[(p,'b') for p in longer(c,n)]:   # b: the same scene once more from another side, for scenes with many lines
            f=f'{D}/{hid(c,p)}{far}.jpg'
            if os.path.exists(f):continue
            q=re.sub(r'\b(a |the )?(teacher|three men|the three men)\b','a man',clean(p))+(', seen from another side and distance' if far else '')
            for k in range(3):
                try:flux(f,f'Realistic photograph: {q}. {LOOK[c]}. Natural, believable, sharp, 35mm photo. Any person is an adult man, modestly dressed. No text, no letters, no numbers, no logos, no watermark.');new+=1;break
                except urllib.error.HTTPError as e:
                    t=e.read().decode()[:300].replace(g('CF_ACCOUNT_ID'),'...');print('refused',e.code,t)
                    if e.code==429 or 'neurons' in t:print('drawn',new,'free part of today is used');return new
                    time.sleep(4)
                except Exception as e:print('again',type(e).__name__);time.sleep(4)
    print('drawn',new);return new
STOP=set('a an the of on in with and or at to from by for beside behind inside under over near its his her one two three four five small big large giant real looking old new same first last while like then into onto up down after before cutaway hand holding'.split())
def get(u,h={}):return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'new-channels/1.0',**h}),timeout=90).read()
USED=R+'/state/film.json'   # clip -> the videos it was in; a clip of the last videos is not taken again unless nothing else fits
def asks(c,p):
    """search words of a scene, from exact to wide"""
    q=[]
    for x in clean(p).lower().split(',')[:3]:
        w=[y for y in re.findall('[a-z]{3,}',x) if y not in STOP]
        for n in(4,3,2):
            if len(w)>=n:q.append(' '.join(w[:n]))
        if len(w)>3:q.append(' '.join(w[-2:]))
    return list(dict.fromkeys(q))[:7]
def finds(c,q):
    """clips of the free stores for some search words: id, film address, small picture, words"""
    o=[]
    if g('PEXELS_API_KEY'):
        try:
            for v in json.loads(get('https://api.pexels.com/videos/search?'+urllib.parse.urlencode(dict(query=q,per_page=15,orientation='landscape')),{'Authorization':g('PEXELS_API_KEY')}))['videos']:
                F=sorted((x for x in v['video_files'] if (x.get('width') or 0)>=1280 and x['width']>x['height']),key=lambda x:abs(x['width']-1920))
                if F and v['duration']>=4 and not re.search('green.?screen|chroma|mock.?up|blank|white-screen',v['url'].lower()):o.append((f"px{v['id']}",F[0]['link'],v['image'],v['url'].lower(),'Pexels'))
        except Exception as e:print('Pexels:',type(e).__name__,getattr(e,'code',''))
    if g('PIXABAY_API_KEY'):
        try:
            for v in json.loads(get('https://pixabay.com/api/videos/?'+urllib.parse.urlencode(dict(key=g('PIXABAY_API_KEY'),q=q,per_page=30,safesearch='true',min_width=1280))))['hits']:
                f=v['videos'].get('medium') or v['videos']['large'];th=f.get('thumbnail') or v['videos']['tiny'].get('thumbnail')
                if th and v['duration']>=4 and not re.search('green.?screen|chroma|mock.?up|template|blank|white screen',v['tags'].lower()) and f.get('width',0)>=1280 and f['width']>f['height']:o.append((f"pb{v['id']}",f['url'],th,v['tags'].lower(),'Pixabay'))
        except Exception as e:print('Pixabay:',type(e).__name__,getattr(e,'code',''))
    if g('COVERR_API_KEY'):
        try:
            for v in json.loads(get('https://api.coverr.co/videos?'+urllib.parse.urlencode(dict(query=q,page_size=20,urls='true')),{'x-api-key':g('COVERR_API_KEY')}))['hits']:
                u=v.get('urls') or {};f=u.get('mp4_download') or u.get('mp4');th=v.get('thumbnail') or v.get('poster');w=(' '.join(v.get('tags') or [])+' '+(v.get('title') or '')).lower()
                if f and th and not v.get('is_vertical') and float(v.get('duration') or 0)>=4 and not re.search('green.?screen|chroma|mock.?up|blank',w):o.append((f"cv{v['id']}",f,th,w,'Coverr'))
        except Exception as e:print('Coverr:',type(e).__name__,getattr(e,'code',''))
    return [x for x in o if not re.search(r'woman|women|girl|bikini|lingerie|dance|logo|flag|cartoon',x[3])]
class Eye:
    """looks at a small picture and says how well it fits the words (CLIP, runs on this machine, free)"""
    def __init__(s):
        import torch;from transformers import CLIPModel,CLIPProcessor
        s.t=torch;n='openai/clip-vit-base-patch32';s.m=CLIPModel.from_pretrained(n).eval();s.p=CLIPProcessor.from_pretrained(n);s.seen={}
    def norm(s,x):
        x=x if hasattr(x,'norm') else x.pooler_output;return x/x.norm(dim=-1,keepdim=True)
    def words(s,T):
        with s.t.no_grad():return s.norm(s.m.get_text_features(**s.p(text=T,return_tensors='pt',padding=True,truncation=True)))
    def pics(s,U):
        import io;from PIL import Image
        N=[u for u in U if u not in s.seen];P=[]
        for u in N:
            try:P.append((u,Image.open(io.BytesIO(get(u))).convert('RGB')))
            except Exception:s.seen[u]=None
        if P:
            with s.t.no_grad():F=s.norm(s.m.get_image_features(**s.p(images=[x for _,x in P],return_tensors='pt')))
            for (u,_),f in zip(P,F):s.seen[u]=f
        return [s.seen[u] for u in U]
BAD=['a woman or a girl','a cartoon or an animation with text','a bird or a pet animal','an empty blurred background','a sheet of music with notes or a musical instrument','a page of printed text in a foreign language','a prayer, a church or a religious book','a party, a wedding or a stage']
PAPER=re.compile(r'\b(books?|workbooks?|textbooks?|notebooks?|pages?|papers?|documents?|forms?|certificates?|newspapers?|letters?|exam|syllabus|calculator|passbook|statements?|bills?|contracts?|screen|website|app)\b',re.I)
WRONG='music piano guitar violin song score concert bible quran church mosque temple prayer wedding party christmas halloween casino poker cigarette alcohol beer wine gun soldier protest'.split()
ADJ=set('a an the of and or with old big huge small tiny little young new blue green red white black brown gold golden deep dark bright warm cold soft calm rough fast slow empty blank neat plain fresh dry wet two three four five six ten many some one single first last low high long short wide open closed close up view aerial top side near far inside outside seen from above very real same half full'.split())
def shows(p,tags):
    """the thing the scene is about must stand in the clip's own words: a dung beetle came for a clay piggy bank, a sewing machine for folded silk (29 Dec 16:35)"""
    h=re.split(r',|\b(?:with|beside|over|on|in|at|under|near|holding|showing|and|against|before|inside|behind|taking|flying|ready|burning|turned)\b',re.sub(r'\b(aerial view|close up|view) of\b','',p.lower()))
    h=next((x for x in h if [w for w in re.findall(r'[a-z]+',x) if w not in ADJ]),p.lower());H=[w for w in re.findall(r'[a-z]+',h) if w not in ADJ and len(w)>2];T=set(re.findall(r'[a-z]+',tags))
    n=sum(bool({w,w.rstrip('s'),w+'s',w+'es'}&T) for w in H);return bool(H) and n>=min(2,len(H))
def choose(eye,c,p,used,old):
    """the two best clips of a scene that really show it"""
    if PAPER.search(p):return []   # a filmed page can be anything: a music book stood in an exam video (owner, 29 Dec 16:35); our own drawn picture is used
    C={}
    for q in asks(c,p):
        for x in finds(c,q):C.setdefault(x[0],x)
        if len(C)>60:break
    if not C:return []
    if c in('kalam','vazhi'):C={k:x for k,x in C.items() if not any(w in x[3] and w not in p.lower() for w in 'cruise yacht skyscraper traffic smartphone laptop submarine buoy container'.split())}   # nothing modern in old stories
    C={k:x for k,x in C.items() if not any(w in x[3] and w not in p.lower() for w in WRONG)}
    C={k:x for k,x in C.items() if shows(p,x[3])}
    if not C:return []
    X=list(C.values())[:80];W=eye.words(['a video of '+clean(p)[:200],'a video of '+clean(p).split(',')[0]]+[b for b in BAD if not (b.startswith('a bird') and re.search('bird|crow|hen|chick|animal|dog|cat|cow|fish',p))]);F=eye.pics([x[2] for x in X]);o=[]
    for x,f in zip(X,F):
        if f is None:continue
        v=[float(f@w) for w in W];sc=(v[0]+v[1])/2-(.03 if x[0] in old else 0)
        if x[0] not in used and x[0] not in old and max(v[2:])<sc+.012:   # a film that was in another video never comes back (owner, 2 Jan)
            o.append((sc,x))
    o.sort(key=lambda q:-q[0]);o=[q for q in o if q[0]>=LIMIT][:2];print(f"{'%.3f'%o[0][0] if o else 'none '} {len(X)} seen | {p[:70]} | {', '.join(q[1][4]+' '+re.sub('https://[^ ]*video/','',q[1][3])[:50] for q in o)}");return [q[1] for q in o]
LIMIT=.298
def frames(E,name,src,sec=8):
    subprocess.run(['ffmpeg','-y','-v','error','-t',str(sec),'-i',src,'-an','-vf','scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30','-start_number','0','-q:v','4',f'{E}/film/{name}_%04d.jpg'],check=True,timeout=400);return len(glob.glob(f'{E}/film/{name}_[0-9]*.jpg'))
class Depth:
    def __init__(s):
        from transformers import pipeline;s.f=pipeline('depth-estimation',model='depth-anything/Depth-Anything-V2-Small-hf')
    def __call__(s,f):
        import numpy as np;from PIL import Image
        return np.asarray(s.f(Image.open(f).convert('RGB').resize((1036,588)))['depth'],dtype='float32')
def move(E,name,f,D,kind,n=150,dust=False):
    """a photo becomes a moving picture: near things move more than far things, as if a camera went past"""
    import cv2,numpy as np
    im=cv2.resize(cv2.imread(f),(1920,1080),interpolation=cv2.INTER_CUBIC);d=cv2.resize(D,(1920,1080));lo,hi=np.percentile(d,[2,98]);d=np.clip((d-lo)/max(1e-6,hi-lo),0,1);d=cv2.dilate(d,np.ones((9,9)));d=cv2.GaussianBlur(d,(0,0),9).astype('float32')
    Y,X=np.mgrid[0:1080,0:1920].astype('float32');rx,ry=X-960,Y-540;R=np.random.default_rng(kind);P=R.random((70,5))
    for i in range(n):
        u=i/(n-1);e=u*u*(3-2*u);a=e*2-1
        if kind%4==0:z=1.07+.07*e;zz=z+.075*e*d;mx,my=960+rx/zz,540+ry/zz                       # goes in
        elif kind%4==1:mx,my=960+rx/1.09+a*(12+52*(d-.45)),540+ry/1.09                             # to the side
        elif kind%4==2:mx,my=960+rx/1.09-a*(12+52*(d-.45)),540+ry/1.09-a*8                          # to the other side
        else:mx,my=960+rx/(1.08+.04*e)+a*18*(d-.5),540+ry/(1.08+.04*e)+a*(8+36*(d-.45))              # rises
        o=cv2.remap(im,mx.astype('float32'),my.astype('float32'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        if dust:
            q=np.zeros((540,960),np.uint8)
            for x,y,s,v,b in P:cv2.circle(q,(int((x+.05*np.sin(i*.02+b*6))*960)%960,int((y-v*.0012*i)%1*540)),1+int(s*2.4),int(60+110*b),-1,cv2.LINE_AA)
            q=cv2.resize(cv2.GaussianBlur(q,(0,0),1.6),(1920,1080));o=cv2.add(o,cv2.merge([q,q,q]))
        cv2.imwrite(f'{E}/film/{name}_{i:04d}.jpg',o,[cv2.IMWRITE_JPEG_QUALITY,90])
    return n
OWN={l.split()[0] for l in open(R+'/plan/own-pics.txt',encoding='utf8') if l[:3]=='ft_'} if os.path.exists(R+'/plan/own-pics.txt') else set()   # the owner's own pictures: no film in their place
def clips(E,c,n):
    S={};os.makedirs(E+'/film',exist_ok=True);L=scenes(c,n);far=set(longer(c,n))
    try:U=json.load(open(USED))
    except Exception:U={}
    me=f'{c}{n:03d}';old={k for k,v in U.items() if [x for x in v if x!=me]};used=set();src=set();real=mv=0
    try:eye=Eye()
    except Exception as e:print('no eye:',type(e).__name__,str(e)[:200]);eye=None
    try:dep=Depth()
    except Exception as e:print('no depth:',type(e).__name__,str(e)[:200]);dep=None
    for j,p in enumerate(L):
        i=hid(c,p);
        if i in S:continue
        S[i]={}
        if eye and i not in OWN:
            for k,x in enumerate(choose(eye,c,p,used,old)):
                try:
                    open('/tmp/clip.mp4','wb').write(get(x[1]));m=frames(E,i+['','r2'][k],'/tmp/clip.mp4')
                    if m>60:S[i][['film','film2'][k]]=m;used.add(x[0]);U[x[0]]=(U.get(x[0],[])+[me])[-4:];src.add(x[4]);real+=1
                except Exception as e:print('clip left out:',type(e).__name__)
        for t,q in(('','mv'),('b','mvb')):
            f=f'{E}/bgs/{i}{t}.jpg'
            if not os.path.exists(f):continue
            if not t:S[i]['pic']=i
            if dep and not(t and len(S[i])>3):
                try:S[i][q]=move(E,i+q,f,dep(f),j+(2 if t else 0),dust=c=='kalam');mv+=1
                except Exception as e:print('photo stays still:',type(e).__name__,str(e)[:120])
    json.dump(S,open(E+'/scenes.json','w'));json.dump(U,open(USED,'w'),indent=0);print(c,n,len(S),'scenes,',real,'real clips,',mv,'moving photos',src)
if __name__=='__main__':
    a,D=sys.argv[1:3];W=list(zip(sys.argv[3::2],map(int,sys.argv[4::2])))
    import urllib.parse
    if a=='pictures':pictures(D,W)
    else:clips(D,*W[0])
