"""speak.py: turns a script's spoken line (Tamil + English words + digits) into Tamil letters for the voice model.
python3 tools/speak.py scripts/fintech/001.txt   prints every line and the words the lexicon still lacks"""
import re,sys,os
H=os.path.dirname(os.path.abspath(__file__))
LEX={}
for p in open(H+'/lexicon.txt').read().replace('\n','|').split('|'):
    if p.strip():w,t=p.strip().split(' ',1);LEX[w]=t
LET=dict(zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ','ஏ,பி,சி,டி,ஈ,எஃப்,ஜி,ஹெச்,ஐ,ஜே,கே,எல்,எம்,என்,ஓ,பி,க்யூ,ஆர்,எஸ்,டி,யூ,வி,டபிள்யூ,எக்ஸ்,ஒய்,ஸெட்'.split(',')))
U='ஜீரோ ஒன் டூ த்ரீ ஃபோர் ஃபைவ் சிக்ஸ் செவன் எய்ட் நைன் டென் லெவன் ட்வெல்வ் தர்ட்டீன் ஃபோர்ட்டீன் ஃபிஃப்டீன் சிக்ஸ்டீன் செவன்டீன் எய்ட்டீன் நைன்டீன்'.split()
X='_ _ ட்வென்டி தர்ட்டி ஃபார்ட்டி ஃபிஃப்டி சிக்ஸ்டி செவன்டி எய்ட்டி நைன்டி'.split()
def num(s):
    s=str(s).replace(',','')
    if '.' in s:a,b=s.split('.');return num(a or 0)+' பாயிண்ட் '+' '.join(U[int(c)] for c in b)
    v=int(s)
    if v==100:return 'ஹண்ட்ரட்'
    if 2010<=v<=2099 and len(s)==4 and v!=2050:return 'ட்வென்டி '+num(v%100)
    if v<20:return U[v]
    if v<100:return X[v//10]+('' if v%10==0 else ' '+U[v%10])
    if v<1000:return ('' if v//100==1 else U[v//100]+' ')+'ஹண்ட்ரட்'+('' if v%100==0 else ' அண்ட் '+num(v%100))
    for q,nm in((10**7,'க்ரோர்'),(10**5,'லேக்'),(1000,'தௌசண்ட்')):
        if v>=q:return num(v//q)+' '+nm+('' if v%q==0 else ' '+num(v%q))
PUL='\u0bcd';SGN={'ஐ':'\u0bc8','ஆ':'\u0bbe','ஓ':'\u0bcb','உ':'\u0bc1','ஏ':'\u0bc7','இ':'\u0bbf','அ':'','எ':'\u0bc6','ஒ':'\u0bca','ஊ':'\u0bc2','ஈ':'\u0bc0'}
def join(w,s):
    """word + Tamil ending: exam-ஐ எக்ஸாமை, order-க்கு ஆர்டருக்கு, 3-ம் த்ரீயும்"""
    if s=='ம்':s='உம்'
    if w[-1]==PUL:
        if (s[0] in SGN or s[:2]=='க்') and w[-2] in 'கடப' and w[-4:-2] not in('ண்','ங்','ம்') and not w.endswith((w[-2]+PUL)*2):w+=w[-2]+PUL
        if s[0] in SGN:
            return w[:-1]+SGN[s[0]]+s[1:]
        if s[:2]=='க்' or s in('கிட்ட','டன்'):
            return (w[:-1]+'ு' if s!='கிட்ட' else w+' ')+s
        if s.startswith('ன') or s.startswith('ங்'):return w+s
        return w+s
    if s[0] in SGN:return w+('வ' if w[-1] in 'ோொூுஓஊஔவ' and w[-1]!='வ' else 'ய')+SGN[s[0]]+s[1:]
    return w+s
miss=set()
def word(w):
    k=w.lower()
    if w.isupper() and len(w)>1:
        if k in LEX:return LEX[k]
        return ' '.join(LET[c] for c in w if c in LET)
    if len(w)==1 and w.upper() in LET:return LET[w.upper()]
    if k in LEX:return LEX[k]
    miss.add(k);return w
def speak(t):
    t=t.replace('&',' and ').replace('₹','')
    t=re.sub(r'(\d)-(\d)',r'\1 to \2',t);t=re.sub(r'(\d)([A-Z])\b',r'\1 \2',t);t=re.sub(r'%','⁒',t)
    def f(m):
        a,s=m.group(1),m.group(2)
        w=num(a.rstrip('⁒'))+(' பர்சென்ட்' if a.endswith('⁒') else '') if a[0].isdigit() else word(a)
        return join(w,s) if s else w
    t=re.sub(r"(\d[\d,]*\d(?:\.\d+)?⁒?|\d(?:\.\d+)?⁒?|[A-Za-z](?:[A-Za-z.']*[A-Za-z])?)(?:-([\u0b80-\u0bff]+))?",f,t)
    t=re.sub(r'(?<=[\u0b80-\u0bff])-(?=ங்|னு|லா|ன)','',t).replace('-',' ')
    t=re.sub(r'[()"“”]','',t).replace(';',',').replace(':',',');return re.sub(r'\s+',' ',t).strip()
def syl(t):return max(1,sum('\u0b85'<=c<='\u0bb9' and t[i+1:i+2]!=PUL for i,c in enumerate(t)))
def split(t,mx=62):
    """long lines: '|' at sentence ends, so each piece stays short"""
    s=re.findall(r'[^.!?]+[.!?]+|[^.!?]+$',t);o=[]
    for x in s:
        x=x.strip()
        if o and syl(o[-1])+syl(x)<=mx:o[-1]+=' '+x
        elif x:o.append(x)
    if len(o)>1 and syl(o[-1])<8:x=o.pop();o[-1]+=' '+x
    return ' | '.join(o)
def script(f):
    """list of (kind, ...): ('scene',name,picture) ('gap',) ('say',spoken,caption,visual)"""
    o=[]
    for l in open(f,encoding='utf-8'):
        l=l.strip()
        if not l or l[0]=='#':continue
        if l[0]=='[':a=l[1:-1].split('|',1);o.append(('scene',a[0].strip(),a[1].strip() if len(a)>1 else ''))
        elif l=='(gap)':o.append(('gap',))
        else:p=[x.strip() for x in l.split('||')]+['',''];o.append(('say',p[0],p[1],p[2]))
    return o
if __name__=='__main__':
    n=0
    for f in sys.argv[1:]:
        for q in script(f):
            if q[0]=='say':n+=1;s=split(speak(q[1]));(len(sys.argv)==2 and print(n,s))
    print('MISSING',len(miss),' '.join(sorted(miss)))
