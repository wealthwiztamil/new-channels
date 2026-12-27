"""scenes.py pictures <folder> <channel n>... | clips <engine folder> <channel n>
pictures: one realistic picture for every scene line "[name | what the picture shows]" (FLUX.2 on Cloudflare, free daily part), named by its words, so the same scene is never drawn twice.
clips: real moving footage for the same scenes: NASA for Zero Light, Pixabay for all; taken only when its own tags hold the words of the scene. Writes scenes.json for the engine."""
import base64,glob,hashlib,json,os,re,subprocess,sys,time,urllib.error,urllib.request,uuid
import lint,meta
R=lint.__file__.rsplit('/tools/',1)[0];g=lambda k:os.environ.get(k,'').strip()
LOOK=dict(fintech='modern Indian setting',gtc='small town Tamil Nadu, India, warm light',wallet='American home or street',vazhi='Tamil Nadu, India, village life, golden light, timeless, no modern things unless named',nattu='Indian setting, extreme close up macro photography, bright clear colours',kalam='cinematic documentary, dark, vast, mysterious, blue tones')
def clean(p):
    """a drawing machine shows "cutaway with rooms" as a doll's house and writes false letters: such words are left out"""
    q=[re.sub(r'\b(a )?(giant |glass |real looking )*(cutaway|cross section) (of |view of )?(a |an |the )?','',x).strip() for x in p.split(',') if not re.search(r'cutaway with|cut away|rooms|thin pipes|arrows|label',x)] or [re.sub(r'(giant )?cutaway of (a )?','',p.split(',')[0]).split(' with ')[0]]
    q=', '.join(x for x in q if x) or p;return re.sub(r'\b(street|sign ?board|shop) sign\b|\bsign board\b','blank sign board without writing',re.sub(r'old Tamil letters','an old weathered stone',q))
hid=lambda c,p:'ft_'+hashlib.sha1((c+'|'+clean(p).lower()).encode()).hexdigest()[:12]
def scenes(c,n):return [b['pic'] for b in lint.parse(f'{R}/scripts/{c}/{n:03d}.txt')[1] if b['pic'] and not re.match('end$|முடிவு',b['name'],re.I)]
def longer(c,n):return [b['pic'] for b in lint.parse(f'{R}/scripts/{c}/{n:03d}.txt')[1] if c in('kalam','vazhi','nattu') and b['pic'] and not re.match('end$|முடிவு',b['name'],re.I) and sum(bool(x) for x in b['lines'])>2]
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
words=lambda p:[w for w in re.findall('[a-z]{3,}',p.split(',')[0].lower()) if w not in STOP]
def get(u,h={}):return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'new-channels/1.0',**h}),timeout=90).read()
def find(c,p,used):
    w=words(p)[:4]
    if not w:return None
    if c=='kalam':
        import footage
        try:
            for k,u,m in footage.nasa(' '.join(w[:3]),3):
                if k not in used and sum(x[:5] in m['title'].lower() for x in w)>=min(2,len(w)):used.add(k);return u,'NASA'
        except Exception as e:print('NASA:',type(e).__name__)
    if not g('PIXABAY_API_KEY'):return None
    for q in(' '.join(w[:3]),' '.join(w[:2])):
        try:J=json.loads(get('https://pixabay.com/api/videos/?'+urllib.parse.urlencode(dict(key=g('PIXABAY_API_KEY'),q=q,per_page=20,safesearch='true',min_width=1280))))
        except Exception as e:print('Pixabay:',type(e).__name__,getattr(e,'code',''));return None
        for v in J['hits']:
            T=v['tags'].lower();ok=sum(x in re.split(r'[^a-z]+',T) for x in w[:3])
            if v['id'] in used or len(w)<2 or ok<min(3,len(w)) or v['duration']<5 or re.search('woman|girl|bikini|dance|logo|flag',T) or any(a in T and a not in p.lower() for a in 'bird swan duck dog cat insect butterfly animal fish monkey'.split()):continue
            f=v['videos'].get('medium') or v['videos']['large']
            if f.get('width',0)>=1280 and f.get('width',0)>f.get('height',0):used.add(v['id']);return f['url'],'Pixabay'
    return None
def clips(E,c,n):
    import urllib.parse
    S={};used=set();src=set();k=0;os.makedirs(E+'/film',exist_ok=True)
    for p in scenes(c,n):
        i=hid(c,p);S[i]={}
        if os.path.exists(f'{E}/bgs/{i}.jpg'):S[i]['pic']=i
        r=find(c,p,used) if c not in('fintech',) else None
        if r:
            t='/tmp/clip.mp4'
            try:
                open(t,'wb').write(get(r[0]));subprocess.run(['ffmpeg','-y','-v','error','-t','7','-i',t,'-vf','scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30','-start_number','0','-q:v','4',f'{E}/film/{i}_%04d.jpg'],check=True,timeout=300)
                m=len(glob.glob(f'{E}/film/{i}_*.jpg'))
                if m>60:S[i]['film']=m;src.add(r[1]);k+=1
            except Exception as e:print('clip left out:',type(e).__name__)
    json.dump(S,open(E+'/scenes.json','w'));print(c,n,len(S),'scenes,',sum('pic' in x for x in S.values()),'pictures,',k,'clips',src)
if __name__=='__main__':
    a,D=sys.argv[1:3];W=list(zip(sys.argv[3::2],map(int,sys.argv[4::2])))
    import urllib.parse
    if a=='pictures':pictures(D,W)
    else:clips(D,*W[0])
