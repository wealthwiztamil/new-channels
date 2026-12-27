"""english.py: English names for the owner's app; YouTube keeps the Tamil ones. plan/english.txt first; a public title that is not there goes once through MyMemory (free) and stays in state/english.json."""
import json,os,re,urllib.parse,urllib.request
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));F=R+'/state/english.json';ta=lambda s:bool(re.search('[\u0b80-\u0bff]',s or ''))
N={};c=None
for l in open(R+'/plan/english.txt',encoding='utf8'):
    if l.startswith('== '):c=l[3:].strip()
    elif l[0].isdigit():a,b=l.strip().split(' ',1);N[c,int(a)]=b
C=json.load(open(F)) if os.path.exists(F) else {};left=30
def name(ch,n,t):return N.get((ch,int(n)),t) if ta(t) else t
def auto(t):
    global left
    if not ta(t):return t
    t=re.sub(r'\s*#\S+','',t.split('\n')[0]).strip()[:200]
    if t in C:return C[t]
    if left<=0:return t
    left-=1
    try:
        r=json.load(urllib.request.urlopen(urllib.request.Request('https://api.mymemory.translated.net/get?'+urllib.parse.urlencode(dict(q=t,langpair='ta|en')),headers={'User-Agent':'Mozilla/5.0'}),timeout=12))
        x=r['responseData']['translatedText']
        if str(r.get('responseStatus'))=='200' and x and not ta(x) and 'MYMEMORY' not in x.upper():C[t]=x[0].upper()+x[1:];return C[t]
    except Exception as e:print('not translated:',type(e).__name__)
    return t
def save():json.dump(C,open(F,'w'),ensure_ascii=False,indent=0)
