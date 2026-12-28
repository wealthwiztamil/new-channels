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
def full(c,n):
    f=f'{R}/scripts/{c}/{n:03d}.txt';h,B=lint.parse(f);C=BY[c];L=links(c,h,h['title']+' '+h.get('desc',''));en=c=='wallet';vz=c=='vazhi'
    d=[re.sub(r'(?<![/\w.])galaxytechcorner\.com','https://galaxytechcorner.com',h['desc']),'']+(['Sources:' if en else 'ஆதாரங்கள்:' if vz else 'Official links:' if c=='fintech' else 'Sources:']+L+[''] if L else [])
    if os.path.exists(f'{R}/notes/{c}-{n:03d}.pdf'):d[1:1]=['','📄 இந்த பாடத்தோட 1 Page Notes (PDF): https://wealthwiztamil.github.io/new-channels/notes/#'+f'{c}-{n:03d}']
    if c=='fintech':d+=['⚠️ கவனிக்க: இந்த video கல்வி நோக்கத்துக்காக மட்டும். எந்த share, fund, crypto-ஐயும் வாங்குங்க, விக்குங்கனு நாங்க சொல்லல.','நாங்க SEBI registered adviser இல்ல, NISM-ஓட official channel-உம் இல்ல. Invest பண்றதுக்கு முன்னாடி registered adviser-கிட்ட கேளுங்க.','']
    if c=='gtc':d+=['இலவசமா கத்துக்க (official):']+[': '.join(x.strip() for x in l.split('|')) for l in open(R+'/plan/links-gtc.txt') if l.strip() and l[0]!='#']+['','Website, app, CRM, automation வேணுமா? https://galaxytechcorner.com','']
    if c=='wallet':d+=['For education only. Not financial, tax, legal or insurance advice.','']
    d+=['The voice in this video is made with AI from the creator\'s own voice.' if en else 'இந்தக் காணொளியின் குரல், உருவாக்கியவரின் சொந்தக் குரலில் இருந்து கணினியால் செய்யப்பட்டது.' if vz else 'இந்த video-ல வர்ற குரல், என் சொந்த குரல்ல இருந்து AI-ஆல உருவாக்கினது.']
    tags=[x.strip() for x in C['keys'].split(',')][:14];return dict(title=h['title'][:100],desc='\n'.join(d)[:4900],tags=tags,key=key(f),kind='long')
def short(c,n,f,yt=''):
    h,B=lint.parse(f);t=h['title'];u=f'https://youtu.be/{yt}' if yt else 'https://www.youtube.com/channel/'+BY[c]['yt'];w=dict(wallet='Full video: ',vazhi='முழுக் காணொளி: ').get(c,'முழு video: ')
    q=[re.sub(r'\s+','',x.strip().title()) for x in BY[c]['keys'].split(',')][:5]
    return dict(title=(t if '#Shorts' in t or c=='vazhi' else t+' #Shorts')[:100],desc=w+u+'\n\n'+' '.join('#'+re.sub(r'[^\w\u0b80-\u0bff]','',x) for x in q),tags=[x.strip() for x in BY[c]['keys'].split(',')][:10],key=key(f),kind='short',
        reel=t.replace('#Shorts','').strip()+'\n\n'+dict(wallet='Full video on our YouTube channel. Link in bio.',vazhi='முழுக் காணொளி வழித்தோன்றல் தளத்தில். இணைப்பு முகப்பில்.').get(c,f"முழு video நம்ம YouTube channel, {BY[c]['name']}-ல இருக்கு. Link bio-ல.")+'\n\n'+' '.join('#'+re.sub(r'[^\w\u0b80-\u0bff]','',x) for x in q))
def items(c,n):return [full(c,n)]+[short(c,n,f) for f in cuts(c,n)]
if __name__=='__main__':
    for x in items(sys.argv[1],int(sys.argv[2])):print('---',x['key'],x['kind'],'\n'+x['title']+'\n'+x['desc']+'\n',x['tags'])
