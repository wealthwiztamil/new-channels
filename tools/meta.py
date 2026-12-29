"""meta.py <channel> <number>: title, description and tags of a full video and of its Shorts, from the scripts, the link list and plan/channels.json"""
import glob,json,os,re,sys
import lint
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));BY={c['id']:c for c in json.load(open(R+'/plan/channels.json'))}
def cuts(c,n):return sorted(glob.glob(f'{R}/scripts/cuts/{c}{n:03d}*.txt'))
def key(f):
    """name of the finished file, the same as in the engine's auto.py"""
    p=f.split('/scripts/')[1][:-4];d,b=p.split('/')
    if d!='cuts':return f"{d}_{re.sub('[^a-z0-9]','',b)}"
    c=re.match('[a-z]+',b)[0];return f"{c}_{re.sub('[^a-z0-9]','',b[len(c):])}s"
def links(c,h,T):
    o=[]
    if c=='fintech' and os.path.exists(R+'/plan/links-fintech.txt'):
        for l in open(R+'/plan/links-fintech.txt'):
            p=[x.strip() for x in l.split('|')]
            if len(p)==3 and l[0]!='#' and (p[0]=='all' or re.search(rf'\b{re.escape(p[0])}\b',T)):o.append(p[1]+': '+p[2])
    return o or [x.strip() for x in h.get('src','').split(';') if x.strip().startswith('http')]
def words(c,t,desc='',m=14):
    """tags of this one video (owner, 29 Dec): the English words of its own title first, then what people search for on that subject; never the same list for all"""
    t=t.replace('#Shorts','');head=re.sub(r'\s+',' ',re.sub(r'[^\w\u0b80-\u0bff&\- ]',' ',re.split('[:|?]',t)[0])).strip();o=[]
    if head:o+=[head]+([head+' tamil'] if re.search('[A-Za-z]',head) and c!='wallet' and 'tamil' not in head.lower() else [])
    X=[]
    for l in open(R+'/plan/tags.txt',encoding='utf8'):
        p=[x.strip() for x in l.rstrip('\n').split(' | ')]
        if len(p)==3 and p[0]==c:X.append(p)
    for q in(t,desc):o+=[y.strip() for p in X if p[1]!='.' and any(re.search(rf'\b{a.strip()}s?\b' if a.isascii() else a.strip(),q,re.I) for a in p[1].split('|')) for y in p[2].split(',')] if q is t or len(o)<3 else []
    o+=[y.strip() for p in X if p[1]=='.' for y in p[2].split(',')]+[BY[c]['name']]
    r=[];k=0
    for x in o:
        if x.lower() not in [y.lower() for y in r] and k+len(x)+3<470 and len(r)<m:r.append(x);k+=len(x)+3
    if BY[c]['name'] not in r:r[-1]=BY[c]['name']
    return r
def hashes(c,T,n=3):return ' '.join('#'+re.sub(r'[^\w\u0b80-\u0bff]','',x.title() if x.isascii() else x) for x in [y for y in T[1:] if y!=BY[c]['name']][:n]+[BY[c]['name']])
def full(c,n):
    f=f'{R}/scripts/{c}/{n:03d}.txt';h,B=lint.parse(f);C=BY[c];L=links(c,h,h['title']+' '+h.get('desc',''));en=c=='wallet';vz=c=='vazhi'
    d=[re.sub(r'(?<![/\w.])galaxytechcorner\.com','https://galaxytechcorner.com',h['desc']),'']+(['Sources:' if en else 'ஆதாரங்கள்:' if vz else 'Official links:' if c=='fintech' else 'Sources:']+L+[''] if L else [])
    if os.path.exists(f'{R}/notes/{c}-{n:03d}.pdf'):d[1:1]=['','📄 இந்த பாடத்தோட 1 Page Notes (PDF): https://wealthwiztamil.github.io/new-channels/notes/#'+f'{c}-{n:03d}']
    if c=='fintech':d+=['⚠️ கவனிக்க: இந்த video கல்வி நோக்கத்துக்காக மட்டும். எந்த share, fund, crypto-ஐயும் வாங்குங்க, விக்குங்கனு நாங்க சொல்லல.','நாங்க SEBI registered adviser இல்ல, NISM-ஓட official channel-உம் இல்ல. Invest பண்றதுக்கு முன்னாடி registered adviser-கிட்ட கேளுங்க.','']
    if c=='gtc':d+=['இலவசமா கத்துக்க (official):']+[': '.join(x.strip() for x in l.split('|')) for l in open(R+'/plan/links-gtc.txt') if l.strip() and l[0]!='#']+['','Website, app, CRM, automation வேணுமா? https://galaxytechcorner.com','']
    if c=='wallet':d+=['For education only. Not financial, tax, legal or insurance advice.','']
    d+=['The voice in this video is made with AI from the creator\'s own voice.' if en else 'இந்தக் காணொளியின் குரல், உருவாக்கியவரின் சொந்தக் குரலில் இருந்து கணினியால் செய்யப்பட்டது.' if vz else 'இந்த video-ல வர்ற குரல், என் சொந்த குரல்ல இருந்து AI-ஆல உருவாக்கினது.']
    tags=words(c,h['title'],h.get('desc',''));d+=['',hashes(c,tags)];return dict(title=h['title'][:100],desc='\n'.join(d)[:4900],tags=tags,key=key(f),kind='long')
def short(c,n,f,yt=''):
    h,B=lint.parse(f);t=h['title'];u=f'https://youtu.be/{yt}' if yt else 'https://www.youtube.com/channel/'+BY[c]['yt'];w=dict(wallet='Full video: ',vazhi='முழுக் காணொளி: ').get(c,'முழு video: ')
    T=words(c,t,full(c,n)['title'],12)
    return dict(title=(t if '#Shorts' in t or c=='vazhi' else t+' #Shorts')[:100],desc=w+u+'\n\n'+hashes(c,T),tags=T,key=key(f),kind='short',
        reel=t.replace('#Shorts','').strip()+'\n\n'+dict(wallet='Full video on our YouTube channel. Link in bio.',vazhi='முழுக் காணொளி வழித்தோன்றல் தளத்தில். இணைப்பு முகப்பில்.').get(c,f"முழு video நம்ம YouTube channel, {BY[c]['name']}-ல இருக்கு. Link bio-ல.")+'\n\n'+hashes(c,T,5))
def items(c,n):return [full(c,n)]+[short(c,n,f) for f in cuts(c,n)]
if __name__=='__main__':
    for x in items(sys.argv[1],int(sys.argv[2])):print('---',x['key'],x['kind'],'\n'+x['title']+'\n'+x['desc']+'\n',x['tags'])
