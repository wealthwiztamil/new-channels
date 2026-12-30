"""auto.py <channel/001 | cuts/name> : turns a script into a film for the k2 engine: au/<key>.js (scenes), au/<key>.json (lines), a/<key>_<id>.wav (voices).
Lines without a voice yet are timed by their length, so the pictures can be looked at before the voice is there."""
import sys,os,re,json,glob,wave,shutil,subprocess
R='/home/claude/new-channels/';sys.path.insert(0,R+'tools')
import lint,speak
norm=lambda t:re.sub(r'\W','',t)
VS=os.environ.get('VOICES','/home/claude/voicestore')
def cache():
    """sentence -> recorded file (the private store)"""
    f=VS+'/index.json';return {k:VS+'/'+v for k,v in json.load(open(f)).items()} if os.path.exists(f) else {}
ICON=[(r'umbrella','2602-fe0f'),(r'\bhouse|\bhome loan|mortgage','1f3e0'),(r'\bschool|college|education','1f393'),(r'\btea\b','2615'),(r'thief|steal|theft of','1f977'),(r'\bwrong|\bloss|\blost','1f4c9'),(r'\binflation','1f388'),(r'compound','1f4c8'),(r'duplicate|rename','1f4d1'),(r'notebook','1f4d3'),(r'download','2b07-fe0f'),(r'history|version','1f552'),(r'\bpdf|bill|invoice','1f9fe'),(r'visiting card|business card','1faaa'),(r'instagram','1f4f7'),(r'\brecall\b|memory|remember|ஞாபக','1f9e0'),(r'\bphotos?\b|camera|போட்டோ','1f4f7'),(r'\bpan\b|\bid\b|identity|aadhaar','1faaa'),(r'address|home\b|வீடு','1f3e0'),(r'\bcity\b|ஊர்','1f3d9-fe0f'),(r'\bdate\b|calendar|தேதி','1f4c5'),(r'log ?in|password|enrol','1f511'),(r'activate|approve|safety belt|same\b','2705'),(r'centre|\bplace\b|location|இடம்','1f4cd'),(r'^study|learn|படி(ப்பு|க்க)','1f4dd'),(r'problem|risk','26a0-fe0f'),(r'they understand|you understand|குமார்|அருண்|கார்த்திக்|ரவி|மீனா|customer','1f464'),(r'discount','1f3f7-fe0f'),(r'whatsapp|message|செய்தி','1f4ac'),(r'தூங்க|sleep|11 மணி|11 pm','1f634'),(r'email','1f4e7'),(r'phone|mobile','1f4f1'),(r'pass(?! mark)|jackpot|ஜெயி','1f3c6'),(r'fail|தப்பு|wrong','274c'),(r'licen|உரிமம்','1faaa'),(r'certificate|சான்றி','1f4dc'),(r'nism','1f393'),(r'sebi|regulator','1f3db-fe0f'),(r'doctor','1fa7a'),(r'tip','1f6ab'),(r'₹|rupee|பணம்|கட்டண|விலை|commission','1fa99'),(r'money|\$|dollar|bill|premium|saving|fee','1f4b0'),(r'form|kyc|policy|declaration','1f4dd'),(r'report|review','1f4ca'),(r'chart|market|share|trading','1f4c8'),(r'risk|warning|கவனி|எச்சரி','26a0-fe0f'),(r'trick|ஞாபக|remember','1f4a1'),(r'goal','1f3af'),(r'memory','1f4d2'),(r'comment','1f4ac'),(r'subscribe','1f514'),(r'link|description|site','1f517'),(r'english|வார்த்தை|word','1f524'),(r'பேச|பதில்','1f4ac'),(r'காசு','1f4b5'),(r'பால்','1f95b'),(r'\border','1f6d2'),(r'வழி','1f9ed'),(r'mileage|petrol','26fd'),(r'cycle','1f6b2'),(r'காவலர்','1f6e1-fe0f'),(r'பம்பரம்|சுத்து','1f504'),(r'வெடி','1f4a5'),(r'model|brain','1f9e0'),(r'use ஆகும்|tools','1f9f0'),(r'chatbot|agent','1f916'),(r'customer|people|மக்கள்|பேர்|யார்','1f91d'),(r'மார்க்|mark','1f4af'),(r'^(v-a|5a?|xv|15|viii|8|50|60)\b','1f4d8'),(r'derivat|f&o|லாபம்|வளர','1f4c8'),(r'வேலை','1f4bc'),(r'முயற்சி|try','1f4aa'),(r'விட்டு|வேண்டாம்','1f6d1'),(r'படிக்க|theory|கதை','1f4d6'),(r'arn|register','1f194'),(r'number|கணக்கு|calculat|math','1f9ee'),(r'நிமிஷ|மணி|time|நேரம்|second|hour|year|வருஷ|மாச|month|day|நாள்','23f1-fe0f'),(r'question|கேள்வி|\?','2753'),(r'exam|series|chapter|படி','1f4d8'),(r'office|broker|company','1f3e2'),
 (r'deer','1f98c'),(r'theft|hail','1f327-fe0f'),(r'crash|collision|hit','1f4a5'),(r'\bcar\b|driver|parking','1f697'),(r'injur|hospital|medical','1f3e5'),(r'insur|coverage|liabil|deductible','1f6e1-fe0f'),(r'loan|lease|credit','1f4b3'),(r'phone|\bcall\b','1f4de'),(r'quote|compare','2696-fe0f'),
 (r'டீ|tea|menu|coffee|காபி','2615'),(r'cake','1f382'),(r'goal|இலக்கு','1f3af'),(r'brain|model','1f9e0'),(r'tool','1f9f0'),(r'memory','1f4d2'),(r'chatbot|agent|\bai\b','1f916'),(r'sheet|list','1f4cb'),(r'password|otp|privacy','1f512'),(r'staff|மனுஷ','1f9d1-200d-1f4bc'),(r'coding|setup','1f4bb'),(r'கடை|shop|hotel|business','1f3ea'),(r'yes|okay|சரி|correct','2705')]
def icon(t,vis=''):
    t=re.sub(r'(number|line|step|risk|myth) (\d|one|two|three|four)','',t.lower())
    for r,i in ICON:
        if re.search(r,t) and os.path.exists(f'ic/{i}.webp'):return i
    if vis not in('warn','tick'):
        for r,i in IC2:
            if re.search(r,t) and os.path.exists(f'ic/{i}.webp'):return i
    return {'warn':'26a0-fe0f','tick':'2705'}.get(vis,'1f4a1')
# realistic pictures: words of the line or of the scene -> picture. Checked in order; the line counts first.
PIC=dict(
 fintech=[(r'வருமான|commission|கோடி|trail|₹','fin_coins'),(r'5, 15, 8|5 கொடு|5a →|ஞாபக trick','fin_blocks'),(r'fail','fin_fail'),(r'licence','fin_licence'),(r'form|kyc','fin_form'),(r'report|sales','fin_report'),(r'negative|−|தப்பான|red pen|wrong','fin_redpen'),(r'நம்பிக்கை|myth|sticky|commerce|english','fin_sticky'),(r'question paper|மாதிரி கேள்வி|exam computer|regulator யார்|eps','fin_paper3'),(r'door|எந்த exam','fin_doors'),(r'பண்ற 3 தப்பு|crumple|question bank|papers','fin_crumple'),(r'படிகள்|stair|step','fin_stairs'),(r'summary|description','fin_summary'),(r'chart|broker|f&o|futures','fin_screen')],
 wallet=[(r'80,000|injur','us_policy'),(r'repair|estimate|bill','us_bill'),(r'declaration|write down|quotes|policy|deductible|liabil|coverage|numbers','us_policy'),(r'\bcar\b|parking|bumper|driver','shop'),(r'\$|cost|sav|premium|price|break-even','us_coins'),(r'chart|market','fin_screen')],
 gtc=[(r'11 மணி|11 pm|night|தூங்க|asleep','msg1'),(r'டீ மாஸ்டர்|kettle|order → டீ','tea1'),(r'menu board|டீ ₹|board','menu1'),(r'cash|payment|பணம்|₹','cash1'),(r'goal','goal1'),(r'brain|model','brain1'),(r'\btools?\b|setup','tools1'),(r'memory|customers','note1'),(r'எழுது|படிகள்|notebook|list','home1'),(r'message|reply|chat|okay|order','done1'),(r'டீ|tea','tea1')],
 vazhi=[(r'நீர்|மழை|ஆறு|தெப்பம்|காடு','rain1'),(r'கணியன்|காலத்தை','leaf1'),(r'வண்டி|ஊர்|வந்த','dusk1'),(r'இரவு|விளக்கு|பயிற்சி','wait1'),(r'கோபம்|ஒலி|பேச்சு','horn1'),(r'தேநீர்|கடை','tea1'),(r'நாள்|எழுத','home1'),(r'சொல்|பாடல்|பொருள்','old_leaf_no')])
ROOM=dict(fintech=['rclass','rtrade','rhome'],gtc=['rhome','rclass','rtrade'],wallet=['rhome','rtrade','rclass'],vazhi=['rhome'])
ACC=['#d8452e','#2f6fd6','#b3261e','#d9611a','#7c3aa8','#14866d','#0e7490','#a8324f','#3a4fc4','#9a5b00'];CAST=['arun','karthik','ravi']
NAME=dict(fintech='Money Mastery Tamil',gtc='Galaxy Tech Corner',wallet='Wallet & Wall Street',vazhi='வழித்தோன்றல்',nattu='Nattu Boltu',kalam='Zero Light Tamil')
LOGO=dict(fintech='mx1',gtc='gx1',wallet='wx1',vazhi='vr1',nattu='nr1',kalam='zx1')
ENG=[(r'silencer|exhaust|புகை','enr_f1'),(r'spark|தீப்பொறி|வெடி|power|சக்தி','enr_e1'),(r'compress|நசுக்','enr_d1'),(r'intake|இழு|air|காத்து|petrol|mixture|filter','enr_c2'),(r'connecting|crank|flywheel|சுத்து|rpm','enr_g1'),(r'valve|plug','enr_b2'),(r'cylinder|piston|stroke|parts|cc','enr_b1'),(r'oil|seize|உருக|சூடு','enr_c0'),(r'engine','enr_a2')]
BIKE=[(r'signal|start|throttle|speed|kilomet','bike3'),(r'chain|சத்தம்|சக்கர','bike4'),(r'cost|செலவு|₹|service|mechanic','bike2')]
FLM={k:v for f in glob.glob('film/*.json') if not f.endswith('_m.json') for k,v in((os.path.basename(f)[:-5]+'_'+a,b) for a,b in json.load(open(f)).items() if isinstance(b,int))}
OWN=[False]   # a script with '# own: yes' shows only our own pictures and their moving copies, no found footage
def scene(ch,p):
    """the realistic picture and the moving clip of this scene (tools/scenes.py), if they are here"""
    import scenes
    i=scenes.hid(ch,p);s=(json.load(open('scenes.json')) if os.path.exists('scenes.json') else {}).get(i,{});return (i if os.path.exists(f'bgs/{i}.jpg') else None),[[i+t,s[q]] for t,q in(('','film'),('mv','mv'),('r2','film2'),('mvb','mvb')) if s.get(q) and (q[:2]=='mv' or not OWN[0])]   # real footage first, then the photos that were turned into moving pictures
def chunk(L,i,m):
    """the page of at most m lines that holds line i, all pages about the same length"""
    p=-(-len(L)//m);z=-(-len(L)//max(1,p));a=i//z*z;return L[a:a+z],i-a
def star(s):
    """the part of a headline that is coloured"""
    s=s.replace('*','').strip()
    for d in(': ',' = ',' → '):
        if d in s:a,b=s.split(d,1);return f'{a}{d}*{b}*'
    m=re.search(r'[.?!] (?=\S)',s)
    if m:return s[:m.end()]+'*'+s[m.end():]+'*'
    w=s.split(' ');k=max(1,(len(w)+1)//2);return ' '.join(w[:-k]+['*'+' '.join(w[-k:])+'*']) if len(w)>1 else f'*{s}*'
def num(s):
    m=re.findall(r'(?<![\w.])[₹$]?−?\d[\d,]*(?:\.\d+)?%?(?:\s(?:Lakhs?|Crores?|Million|Billion|Trillion|AM|PM|km|kg|Years?|Months?|Days?|Weeks?|Hours?|Minutes?|Seconds?|லட்சம்|கோடி|வருஷம்|நாள்)(?!\w))?(?![\w])',s);m=[x.rstrip(',') for x in m if x];return m[-1] if len(m)==1 else ''
def lakh(n):
    t=str(n);return t if len(t)<4 else ','.join(re.findall(r'\d{1,2}(?=(?:\d\d)*$)',t[:-3]))+','+t[-3:]
def chain(e):
    """can a simple calculator do it key by key? No brackets, no powers, and the row from left to right gives the right answer (100+5*2 does not)"""
    l=e.replace(' ','').split('=')[0]
    if not re.fullmatch(r'\d*\.?\d+(?:[-+*/]\d*\.?\d+)*',l):return False
    x=None
    for o,n in re.findall(r'(^|[-+*/])(\d*\.?\d+)',l):x=float(n) if x is None else eval(f'{x!r}{o}{n}')
    return abs(x-eval(l))<1e-6*max(1,abs(x))
def calc(v,s):
    e=v[5:].replace(' ','');e=e.replace('**','^').replace('*','×').replace('/','÷').replace('-','−')
    if '=' not in e:return None
    l,r=e.split('=');l=re.sub(r'(?<![\d.])0\.','.',l);sg=[x.strip() for x in s.split('=')]
    pr=lambda q:re.sub(r'×\.\$?(\d+)',lambda m:f' × {float("0."+m[1])*100:g}%',re.sub(r'(?<![.\d])\d+(?:\.\d+)?',lambda m:('$' if '$' in s else '')+((f'{int(m[0]):,}' if '$' in s else lakh(int(m[0]))) if '.' not in m[0] else m[0]),q));left=sg[-2] if len(sg)>1 else pr(l);right=re.sub(r'→.*','',sg[-1]).strip() if len(sg)>1 else pr(r)
    return dict(w=['calc',dict(items=[[.12,left],[.62,'= '+right]])],keys=[[.12,'C'+l],[.62,'=']])
def quiz(s,ans):
    m=re.split(r'\s(?=[ABC] [^\s])',s)
    if len(m)<3:return None
    return ['quiz',dict(q=m[0],opts=[[.35+.18*i,x[2:].strip(' ,')] for i,x in enumerate(m[1:])],ans='ABC'.find(ans[:1]))]
def breath(src,dst,text='',most=.34,to=.28,stop=.30):
    """speech flows (owner, 28 Dec 19:07) but a full stop is heard (19:50): no stop inside a line longer than `most`, none is stretched except at a full stop, up to `stop`. A line spoken much faster than the others is slowed a little."""
    import numpy as np,soundfile as sf
    x,q=sf.read(src);x=x if x.ndim==1 else x.mean(1);w=int(q*.01)
    if text:
        r=speak.syl(text)/max(.5,len(x)/q-.15)
        if r>7.9 and len(x)/q>1:
            sf.write('/tmp/_b.wav',x,q);subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/_b.wav','-af',f'atempo={max(.86,7.4/r):.3f}','-ar',str(q),'/tmp/_c.wav'],check=True);x,q=sf.read('/tmp/_c.wav')
    n=len(x)//w;e=np.sqrt((x[:n*w].reshape(n,w)**2).mean(1)+1e-12);t=max(e.max()*.03,1e-4);G=[];i=0
    while i<n:
        if e[i]<t:
            j=i
            while j<n and e[j]<t:j+=1
            if i>12 and j<n-12 and j-i>=3:G.append([i,j,0])
            i=j
        else:i+=1
    P=[p for p in re.split(r'(?<=[.!?])\s+',text) if p.strip()];tot=sum(map(speak.syl,P)) or 1;k=0
    for p in P[:-1]:   # which stop belongs to this full stop: the longest one near the place
        k+=speak.syl(p);at=k/tot*n;c=[g for g in G if abs((g[0]+g[1])/2-at)<max(25,n*.12) and not g[2]]
        if c:max(c,key=lambda g:(g[1]-g[0])-abs((g[0]+g[1])/2-at)*.15)[2]=1
    o=[];a=0
    for i,j,s in G:
        d=(j-i)*.01
        if d>most:h=int(to/2*q);o.append(x[a:i*w+h]);a=j*w-h
        elif s and d<stop:m=(i+j)//2*w;o+=[x[a:m],np.zeros(int((stop-d)*q))];a=m
    sf.write(dst,np.concatenate(o+[x[a:]]),q)
pc_menu=lambda s:False
# another kind of letters from video to video ('' = Anek)
FONT=dict(fintech=['','mukta','baloo','hind','cata'],gtc=['cata','','baloo','mukta'],wallet=['','hind','cata','mukta'],vazhi=['serif','arima','cata',''],nattu=['baloo','','coiny','cata'],kalam=['cata','serif','arima','mukta'])
COVER=dict(fintech=('SHARE MARKET & MONEY','1f4c8','#0b4f3c','#0f7d5f','#f2b632','#0f7d5f'),gtc=('AI & AUTOMATION','1f916','#1b2a86','#3a4fc4','#ffb52e','#2f49d1'),wallet=('MONEY TIPS USA','1f4b5','#123a63','#1f6fae','#f2b632','#1f5f9e'),vazhi=('தமிழ் இலக்கியம்','1fa94','#6b2a18','#a9552f','#f0c04a','#9a3f1e'),nattu=('HOW IT WORKS','2699-fe0f','#0f1c8a','#2036d8','#ffe14a','#b8500f'),kalam=('மர்மம் & உண்மை','1f30c','#0a1030','#2a2f6e','#ffcf4a','#4a2fa0'))
def cover(ch,k,h):
    """the cover of every Short and Reel: same family as on Marketing Tips Tamil, in the colours of the channel, without a number"""
    n=int(re.sub(r'\D','',k.split('/')[-1])[:3] or 0);L=None;look=own='';f=R+'plan/covers.txt'
    if os.path.exists(f):
        for l in open(f,encoding='utf8'):
            p=[z.strip() for z in l.split('|')]
            if len(p)>=3 and p[0]==os.path.basename(k):L=p[1:3];ic=p[3] if len(p)>3 else '';look=p[4] if len(p)>4 else '';own=p[5] if len(p)>5 else ''
    if not L and os.path.exists(R+'plan/thumbs.txt'):
        for l in open(R+'plan/thumbs.txt',encoding='utf8'):
            p=[z.strip() for z in l.split('|')]
            if len(p)>=3 and p[0].split()==[ch,str(n)]:L=p[1:3];ic=p[3] if len(p)>3 else ''
    if not L:
        t=re.sub(r'#\w+','',h['title']).split('|')[0].strip();t=re.split(r'(?<=[!?:])\s',t)[0].rstrip(':');w=t.split()[:7];q=max(1,len(w)//2);L=[' '.join(w[:q]),' '.join(w[q:])];ic=''
    q=[p.split('|')[1].strip(' ]') for p in re.findall(r'^\[.*\]',open(f'{R}scripts/{ch}/{n:03d}.txt',encoding='utf8').read(),re.M) if '|' in p] if os.path.exists(f'{R}scripts/{ch}/{n:03d}.txt') else []
    pic=next((z for z in (scene(ch,p)[0] for p in q) if z),'');st=(n+list(COVER).index(ch)+(ch=='wallet'))%4;st=2 if not pic and st==1 else st
    if own:pic=scene(ch,own)[0] or pic   # covers.txt, fields 5 and 6: the style (0-3) and the picture, so that two Shorts of one number do not look alike
    if look:st=int(look)
    c=list(COVER[ch]);v=(n//4+(1 if look else 0))%3   # three sets of colours in turn: a style comes back only in another colour (Vazhithondral keeps its own)
    if v and ch!='vazhi':c[2:6]=[('#3b0f5c','#7b2cbf','#ffd166','#7b2cbf'),('#0f3d3e','#14807f','#ff9f1c','#0f6b6a')][v-1]
    c=tuple(c);i=ic or icon(' '.join(L));i=c[1] if i=='1f4a1' or not os.path.exists(f'ic/{i}.webp') else i
    return dict(cat=c[0],i=i,a=c[2],b=c[3],p=c[4],hi=c[5],l=[x for x in L if x],ch=NAME[ch],logo=ch,st=st,pic=pic)
def formulas(k):
    """plan/formula.txt: channel/number | the sum as written after calc: | the formula in words"""
    F={};f=R+'plan/formula.txt';k=re.sub(r'^cuts/([a-z]+)(\d{3}).*',r'\1/\2',k)
    if os.path.exists(f):
        for l in open(f,encoding='utf8'):
            p=[z.strip() for z in l.split('|')]
            if len(p)==3 and p[0]==k:F[p[1].replace(' ','')]=p[2]
    return F
FXW=[('rain',r'மழை|\brain'),('fire',r'\bfire|\bheat|\bburn|\bhot\b|நெருப்பு|சூடு|எரி|\bdebt\b|danger|ஆபத்து'),('electric',r'electric|current|battery|மின்|lightning|\bspark|motor|voltage'),('bubbles',r'underwater|trench|submarine|தண்ணிக்குள்ள|கடலுக்கு அடியில'),('money',r'profit|லாபம்|salary|சம்பளம்|rich|\bwin|பணக்கார|ஆசை|crore|கோடி|million'),('coins',r'₹|\$|பணம்|money|lakh|லட்சம்|\bprice|\bcost|premium|invest'),('code',r'\bAI\b|agent|automation|chatgpt|claude|gemini|\bcode|robot|software|algorithm|n8n'),('leaves',r'மரம்|இலை|விதை|\bplant|\bseed|\bleaf|\btree|\bsoil|மண்|farm'),('stars',r'space|galaxy|\bmoon|planet|விண்|நட்சத்திர|night|இரவு|dream'),('confetti',r'\bpass\b|success|congrat|வெற்றி|well done|certificate'),('smoke',r'mystery|மர்ம|fog|ghost|பயம்|dead|இறந்'),('petals',r'love|அன்பு|heart|நெஞ்ச|மனம்|friend|நட்பு')]
FXD=dict(fintech=['coins','gold','stars','money'],gtc=['code','electric','stars','gold'],wallet=['money','gold','coins','stars'],vazhi=['petals','marigold','jasmine','leaves','gold'],nattu=['leaves','gold','electric','smoke'],kalam=['smoke','stars','snow','gold'])
FXO=dict(vazhi={'rain','fire','petals','leaves','stars','bubbles'},kalam={'rain','fire','bubbles','stars','smoke','electric','leaves'},nattu={'rain','fire','electric','bubbles','leaves','confetti'},wallet={'fire','money','coins','confetti','stars'},fintech={'fire','money','coins','confetti','stars'},gtc={'fire','money','coins','code','electric','confetti'})
def effects(ch,S,V,num,cut):
    """what moves in the picture (engine k10.js): from the words of the scene, else the channel's own list in turn; never the same twice in a row; about one scene in four rests"""
    T={i:(a+' '+b) for i,a,b in V};G={};pv='';booms=0;LZ=[-9]
    for i in S:G.setdefault(i[0],[]).append(i)
    for z,(c,I) in enumerate((c,I) for c,I in G.items() if c!='l'):
        P_=[i for i in I if S[i].get('pic') or S[i].get('film')];t=' '.join(T.get(i,'') for i in I)
        hit=[(len(re.findall(r,t,re.I)),k) for k,r in FXW if k in FXO[ch] and k!=pv and re.search(r,t,re.I)];D=FXD[ch]
        # owner, 29 Dec 08:50: not everywhere, only where it belongs, and never where words get hard to read
        if hit and (max(hit)[0]>=2 or z==0 and ch not in("gtc","fintech")) and (z+num)%5!=4:k=max(hit)[1]
        elif (z+num)%5==2:k=D[(z//5+num)%len(D)]
        else:pv='';continue
        if k==pv:k=D[(z+num+1)%len(D)]
        P_=[i for i in P_ if (S[i].get('w') or [''])[0] in('cap','big','','obj','vs','icons','capl') and len(str((S[i].get('w') or ['',''])[1:]))<170]
        if z-LZ[0]<3:P_=[]
        for i in P_[:2]:S[i]['fxp']=k
        if P_:pv=k;LZ[0]=z
        for i in I:   # a burst only where there is something to be glad about, or money; at most three in a video
            if booms<(1 if cut else 3) and i!=I[0] and S[i].get('w',[''])[0] not in('poem','fullvid','end10','quiz','chart','web','live','duo'):
                b='confetti' if re.search(r'\bpass\b|success|வெற்றி|correct answer|சரியான பதில்',T.get(i,''),re.I) and 'confetti' in FXO[ch] else 'coins' if ch in('fintech','wallet') and re.search(r'profit|லாபம்|\bsave[sd]?\b|extra money|கிடைக்கும்',T.get(i,''),re.I) else ''
                if b:S[i]['boom']=b;booms+=1;break
def LIVE():return json.load(open(R+'plan/live.json',encoding='utf8'))
PK=[('ring',r'\bcalls?\b|\bring|கால்'),('pay',r'\bpay|\bupi\b|₹ ?\d|received|paid'),('chat',r'whatsapp|message|repl(?:y|ies)|\bchat|\bDM\b|பதில்|comment|token'),('sheet',r'sheet|excel|\brow|column|formula|price list|stock|\bitem'),('doc',r'pdf|invoice|\bbill|quotation|document|report|\bform\b|responses|receipt|policy'),('cal',r'calendar|booking|appointment|\bdate|\bdays?\b|schedule|morning'),('bot',r'\bAI\b|agent|\bbot|automat|n8n|robot|claude|chatgpt'),('notif',r'alert|order|reminder|notification|email|mail|otp'),('profile',r'profile|customer|\bshop|google map|business'),('site',r'website|\bpage|domain|google|link|settings|studio|browser|\bfile|\bdata|template|inbox|search')]
def panel(x):return next((k for k,r in PK if re.search(r,x,re.I)),'card')
TRL=dict(fintech=['whip','photo','slices','zoom','split','page','push','iris'],gtc=['glitch','whip','blocks','zoom','split','spin','push','photo'],wallet=['photo','whip','page','zoom','slices','split','iris'],vazhi=['leak','page','fade','iris','push'],nattu=['iris','slices','photo','spin','split','whip','zoom'],kalam=['leak','zoom','fade','glitch','iris','split'])
PS=[('pay',r'\bpaid\b|received|\bupi\b|payment'),('chat',r'whatsapp|\bmessages?\b|\bchat|\bDM\b|\breply|replies'),('sheet',r'sheet|excel|\brows?\b|column|formula|price list|tab name|dropdown|vlookup|template'),('ring',r'\bcalls?\b|ringing'),('doc',r'\bpdf|invoice|\bbill\b|quotation|statement|\bform\b|receipt|policy|agreement|document|notice'),('cal',r'calendar|appointment|every month|\bdate\b|deadline|due date|\bdays?\b'),('chart',r'chart|market|shares?\b|stocks?\b|real return|\breturns\b|inflation|growth|nifty|sensex|\bsip\b|compound'),('bot',r'\bAI\b|agent|\bbot|automat|n8n|robot|claude|chatgpt|gemini'),('site',r'website|\bpage|domain|google|browser|\bopen a|settings|sign in|app password'),('notif',r'alert|reminder|notification|e-?mail')]
IC2=[(r'\bheat|\bhot\b|friction|\bburn','1f525'),(r'\bcold|\bcool|\bice\b','2744-fe0f'),(r'\bwater|\bwet\b|\bliquid','1f4a7'),(r'\bgas\b|\bair\b|vapou?r|steam','1f4a8'),(r'\bdoor','1f6aa'),(r'\bleaf|\bleaves|\bwaste','1f342'),(r'\bsoil|compost|fertili[sz]er','1f331'),(r'\bworm','1fab1'),(r'motor|compressor|engine|gear|speed','2699-fe0f'),(r'brake','1f6d1'),(r'electric|current|power','26a1'),(r'\bship','1f6a2'),(r'\bplane|flight','2708-fe0f'),(r'\bsend|\bshare\b','1f4e8'),(r'\bselect|\bpress|\btap|dropdown','1f446'),(r'copy|list','1f4cb'),(r'paste|pin','1f4cc'),(r'check|done|correct|right','2705'),(r'danger|limit|risk|mistake|careful|warn|trap','26a0-fe0f'),(r'loss|\bfall|\bdrop\b|decreas|near zero','1f4c9'),(r'quantity|number|digit','1f522'),(r'price|tag|rate\b','1f3f7-fe0f'),(r'amount|total|gst|tax','1f9fe'),(r'\bitem|product|order|stock','1f4e6'),(r'save|saving|money|₹|\$|cost|cash|fund|income|salary','1f4b0'),(r'invest|grow|profit','1f4c8'),(r'when|day|month|year|time|term|week','1f4c5'),(r'seed|plant','1f331'),(r'rat\b','1f400'),(r'who|people|customer|family|name','1f465'),(r'link|url','1f517'),(r'key|password|otp','1f511'),(r'secret|private|safe|protect','1f512'),(r'design|colou?r','1f3a8'),(r'print','1f5a8-fe0f'),(r'write|type|tell|note','1f4dd'),(r'search|find|look|read','1f50d'),(r'stop|don.?t|never|avoid','1f6d1'),(r'calculat|sum|add|formula','1f9ee'),(r'data|file|folder','1f5c2-fe0f'),(r'start|launch|begin|fast|quick','1f680'),(r'what|why|how|\?','2753')]
def beside(ch,S,V):
    """beside a written board stands the thing itself (engine k13.js), another one for each line; a chapter without any keeps the whole width"""
    G={};CN=[len(V)]
    for i in S:
        if (S[i].get('w') or [''])[0]=='surf':G.setdefault(i[0],[]).append(i)
    for I in G.values():
        R={}
        for i in I:
            x=S[i]['w'][1]['L'][-1].replace('*','');k=next((k for k,r in PS if re.search(r,x,re.I) and (ch=='gtc' or k in('doc','cal','chart'))),'');n=icon(x);n=n if n!='1f4a1' and not re.search(r'decreas|near zero',x,re.I) else next((q for r,q in IC2 if re.search(r,x,re.I) and os.path.exists(f'ic/{q}.webp')),'')
            tail=x.split(':')[-1].strip(' "');m=re.search(r'[₹$][\d,]+(?: Lakh| Crore)?',x)
            lab=dict(pay=m[0] if m else 'Paid',ring='Customer',chat=tail if len(tail)<46 else 'Hi! How can I help?',sheet=tail if len(tail)<20 else 'My Shop Sheet',doc=next((w for w in('Invoice','Bill','Quotation','Statement','Form','Receipt','Policy','Agreement','Notice') if w.lower() in x.lower()),'Document'),cal='Calendar',chart='down' if re.search(r'fall|loss|drop|inflation|crash|less|down',x,re.I) else 'up',bot='AI',site=tail if len(tail)<17 else 'My Page',notif=tail if len(tail)<18 else 'New Alert').get(k,'')
            if n in('1f4b0','1fa99'):CN[0]+=1;n=['1f4b0','1fa99','1f4b5','1f3e6','1f4b3','1f437'][CN[0]%6]
            if k:R[i]=[k,lab,n or '1f4f1' if k!='bot' else '1f916']
            elif n:R[i]=['pic','',n]
        if len(R)*2<len(I):continue
        f=next(iter(R.values()));pv=None
        for i in I:
            q=R.get(i) or pv or f
            if q==pv:S[i]['w'][1]['q0']=1
            S[i]['w'][1]['q']=pv=q
def build(k):
    ch=k.split('/')[0];nm=k.split('/')[1];cut=ch=='cuts'
    if cut:ch=re.match('[a-z]+',nm)[0]
    key=f"{ch}_{re.sub('[^a-z0-9]','',nm[len(ch):] if cut else nm)}"+('s' if cut else '')
    h,B=lint.parse(f'{R}scripts/{k}.txt');OWN[0]=h.get('own')=='yes';C=cache();S={};CH={};V=[];PZ={};FO=formulas(k);TH=next((q for q in(f'logo/thumb_{ch}_{int(re.sub(chr(92)+"D","",k.split("/")[-1])[:3] or 0)}.jpg',f'logo/thumb_{ch}.jpg') if os.path.exists(q)),f'logo/thumb_{ch}.jpg');num0=int(re.sub(r'\D','',k.split('/')[-1])[:3] or 0);n=nc=0;letters=[c for c in 'abcdefghijkmnopqrstuvwxyz'];bi=-1;miss=[];last=None;used=[];lastp=None
    doc=ch in('nattu','vazhi','kalam');full=h.get('full')
    FT=lint.parse(f'{R}scripts/{full}.txt')[0]['title'].split('|')[0].strip() if full else '';FT=re.split(r'(?<=[!?])\s|: (?=முழு)| \+ ',FT)[0]
    wb=0
    for b in B:
        ls=b['lines']
        if not any(ls):continue
        bi+=1;c=letters[bi];pic=b['pic'].lower();CH[c]=dict(bg=ROOM.get(ch,['rhome'])[bi%len(ROOM.get(ch,['x']))],ac='#ffb52e' if ch=='nattu' else '#e3a13a' if ch=='vazhi' else ['#ff8a5c','#6fc3ff','#ffd166','#5fe0c0','#ffa24d'][bi%5] if ch=='kalam' else ACC[bi%len(ACC)],name='' if doc or bi<2 or b['name'] in('End','முடிவு','Hook') else re.sub(r'^\d+ ','',b['name']) if ch=='wallet' else '')
        SP,SF=scene(ch,b['pic']) if b['pic'] else (None,None);who='arun' if 'teacher' in pic else 'ravi' if re.search('ravi|student|young man',pic) else CAST[bi%3];acc=[];rows=[];prev=[];SL=[];vp=[x for x in ls if x and x['vis'] not in('poem','end','fullvid','logo') and not x['vis'].startswith('list')] if ch=='vazhi' and bi and ('பொருள்' in b['name'] or bi%2==0) and not any(x and x['vis'] in('end','fullvid') for x in ls) else []
        SQ=dict(fintech=['board','note','mon','sticky','white','glass','slate'],gtc=['glass','note','white','sticky','slate'],wallet=['note','white','glass','board','sticky']).get(ch);SM=SQ[(bi+num0)%len(SQ)] if not doc and bi and b['name']!='Try it' else '';REAL=bi and b['name']!='Try it' and (ch=='gtc' and bi%3!=1 or ch=='fintech' and bi%3==2);SM='' if REAL and any(scene(ch,b['pic'])) else SM;j=0;grp='';PL=[re.sub(r"[‘’]",'',re.sub(r'\s+([;,])',r'\1',x['show'])) for x in ls if x and x['vis']=='poem']
        for x in ls:
            if x is None:
                if last:PZ[last]=.42
                continue
            n+=1;j+=1;i=f'{c}{j}';say=x['say'];sh=x['show'];v=x['vis'];low=(say+' '+sh).lower();o={}
            if v=='logo':i='l0'
            if ch=='wallet':t=say.replace("Bankrate's 2026","Bankrate's twenty twenty six").replace('...',',')
            else:t=speak.split(speak.speak(say))
            f=C.get(norm(t)) or C.get(norm(t.replace('அஃபிஷல்','அஃபிஷியல்').replace('டிமேட்','டீமேட்')));V.append([i,t,' ' if doc else sh]);dst=f'a/{key}_{i}.wav'
            if v=='logo':
                w=f'{VS}/opening_{ch}.wav'
                if os.path.exists(w):shutil.copy(w,dst)
                else:miss.append(n);subprocess.run(['ffmpeg','-y','-v','error','-f','lavfi','-i','anullsrc=r=24000:cl=mono','-t','4.6',dst],check=True)
            elif f:breath(f,dst,t if ch!='wallet' else '')
            else:
                miss.append(n)
                if os.path.exists(dst):os.remove(dst)
            who2='karthik' if 'குமார்' in say else 'ravi' if 'ரவி' in say else who
            pose='panic' if v=='warn' and who2!='arun' else 'cheer' if v=='tick' and who2!='x' else 'think' if '?' in sh else 'talk'
            if re.search(r'\d',say) and ch!='vazhi':PZ[i]=.32
            elif say.rstrip().endswith('?'):PZ[i]=.4
            if v=='logo':S[i]=dict(h='',clip=['z_logo_'+ch,0,30],snd='logo');CH.setdefault('l',CH[c]);last=i;continue
            if v=='end':
                pos=lambda w:next((max(.03,low.index(q)/max(1,len(say))) for q in w if q in say.lower()),None);A=dict(like=pos(['like','விருப்பம்']),share=pos(['share','பகிர']),save=pos(['save']),comment=pos(['comment','எழுதுங்கள்']));sb=pos(['subscribe','இணைந்திருங்கள்'])
                E=[['like',-1],['share',-1]] if not A['like'] else [];lb=dict(like='விருப்பம்',share='பகிர்வு',comment='கருத்து',save='சேமிப்பு') if ch=='vazhi' else None
                it=[[q,a] for q,a in A.items() if a is not None];its=(E+([['save',-1]] if E and any('save' in (q or {}).get('say','').lower() for q in ls) else [])+it)
                w=dict(items=its);w.update(words=lb) if lb else 0
                if sb:w.update(sub=sb);w.update(off='இணைந்திருங்கள்',on='நன்றி!') if lb else 0
                S[i]=dict(h=star('பிடித்திருந்தால் சொல்லுங்கள்' if ch=='vazhi' else 'Before you go...' if ch=='wallet' else 'பிடிச்சிருந்தா மறக்காதீங்க'),w=['end10',w],at=[400,225,1120,790],ppl=[] if doc else [['karthik','cheer',230],['arun','wave',1700]],tat=[60,430,960,900])
                if doc:S[i]['pic']='old_leaf_no' if ch=='vazhi' else (lastp or [None])[0] or 'night1' if ch=='kalam' else 'bike1'
                last=i;continue
            if v=='fullvid':
                S[i]=dict(h=star('பதில் முழு வீடியோல இருக்கு' if ch not in('vazhi','wallet') else 'முழுப் பாடலும் பொருளும் இங்கே' if ch=='vazhi' else 'The answer is in the full video'),tat=[40,470,1000,1000],th=TH,w=['fullvid',dict(t=FT,ch=NAME[ch],logo=ch,at=.06,fo=.45,go=.66,th=TH)])
                if doc:S[i]['pic']='old_leaf_no' if ch=='vazhi' else (lastp or [None])[0] or 'night1' if ch=='kalam' else 'bike2'
                last=i;continue
            if v.startswith('calc:') and (q:=calc(v,sh)):
                nc+=1;fo=FO.get(v[5:].replace(' ',''));cs=[5,1,5,3,2][(num0+nc)%5] if fo else [0,3,5,1,2,4][(num0+nc)%6]
                if cs==0 and not chain(v[5:]):cs=[3,1,2,4][(num0+nc)%4]   # the calculator with keys only for a plain row of keys
                if fo:q['w'][1]['f']=fo
                S[i]=dict(nh=cs==5,h='' if cs==5 else star(sh if '=' not in sh else ("Let's do the math" if ch=='wallet' else sh.split('=')[0].strip())),**{'w':q['w'],'keys':q['keys'],'cs':cs});last=i;continue
            lm=re.match(r'list:(\d+)',v);ln=int(lm[1]) if lm else 0
            if v=='poem':
                S[i]=dict(h='',pic='old_stone_no' if '[பாடல்' in open(f'{R}scripts/{k}.txt').read() and bi<9 or cut else 'old_leaf_no',w=['poem',dict(zip(('L','n'),chunk(PL,len(rows),6)))]);rows.append(1);last=i;continue
            URL=re.search(r'(?<![\w@])((?:[a-z0-9-]+\.)+(?:com|in|org|gov|net|dev|io)(?:/[a-z0-9/._-]*)?)(?![\w.])',sh,re.I)
            if (URL and 'ends with' not in sh.lower()) or v.startswith('web:'):   # an address: typed in a browser, laptop and phone in turn
                wb+=1;S[i]=dict(h='',nh=True,ppl=[],w=['web',dict(u=v[4:].strip() if v.startswith('web:') else URL[1].lower(),m=(num0+wb)%2,en=ch=='wallet' or None)]);last=i;continue
            if len(re.findall(' = ',sh))>1:sh=re.sub(r' · (?=[^·=]+ = )',', ',sh)   # two meanings in one line: two rows
            PR=[[y.strip() for y in z.split('|')] for z in sh.split(' / ')] if v.startswith('tab') else [[y.strip() for y in z.split(': ',1)] for z in re.split(r', (?=[^,:]+: )',sh)] if re.search(r'^[^,:]+: [^:]+, [^,:]+: [^:]+$',sh) and (v in('compare','list','flow') or len(re.findall(': ',sh))>2) else [[y.strip() for y in z.split(' = ',1)] for z in re.split(r', (?=[^,=]+ = )',sh)] if len(re.findall(' = ',sh))>1 and not v.startswith(('calc','quiz')) and not re.search(r'\d+ = .* = ',sh) else None
            if PR and all(len(z)==2 for z in PR):   # name and value in rows, each with its own name (owner, 28 Dec: "50, 15" and "60, 8" stood together)
                S[i]=dict(h='',nh=True,ppl=[],w=['tab',dict(h=v[4:].strip() if v.startswith('tab:') else re.sub(r'^\d+ ','',b['name']) if ch not in('nattu','kalam','vazhi') else '',r=PR,s=num0+n)]);last=i;continue
            FL=[y.strip() for y in sh.split('→')] if v=='flow' else []
            if ch in('gtc','fintech','wallet') and len(FL)==2 and (n+num0)%3 and all(len(y)<26 for y in FL):   # two living things and an arrow
                K_=[panel(FL[0]),panel(FL[1])];K_[0]={'ring':'profile','pay':'card','notif':'card'}.get(K_[0],K_[0])
                S[i]=dict(h='',nh=True,ppl=[],w=['duo',dict(a=[K_[0],FL[0],icon(FL[0].lower(),'')],b=[K_[1],FL[1],icon(FL[1].lower(),'')],h=star(b['name'] and re.sub(r'^\d+ ','',b['name']) if b['name'] not in('Hook','End','Welcome') else ''),s=num0+n)]);last=i;continue
            if ch in('nattu','kalam') and v in('flow','') and ('→' in sh or v=='flow'):   # how one thing becomes the next: two pictures and an arrow (owner, 29 Dec 09:31: the same on all channels), only where both have a picture
                Z=[y.strip() for y in re.split(r'→|, | = ',sh)];I_=[icon(y) for y in Z]
                if len(Z)==2 and all(len(y)<26 for y in Z) and '1f4a1' not in I_ and I_[0]!=I_[1]:
                    S[i]=dict(h='',nh=True,ppl=[],w=['duo',dict(a=['card',Z[0],I_[0]],b=['card',Z[1],I_[1]],h='',s=num0+n)]);last=i;continue
            if ch in('gtc',) and v in('big','tick','') and re.search(r'\bcalls?\b|phone ring',sh+' '+say,re.I) and re.search(r'customer|google|profile|shop|கடை',say,re.I):
                S[i]=dict(h='',nh=True,ppl=[],w=['duo',dict(a=['profile','My Shop','1f3ea'],b=['ring','Customer','1f9d1-200d-1f4bc'],h=star(sh),s=num0+n)]);last=i;continue
            if v.startswith('live:'):   # plan/live.json: the sheet and its bill, the comment and its message; "live:cake 2" writes row 2
                q,m=(v[5:].split()+['1'])[:2];S[i]=dict(h='',nh=True,ppl=[],w=['live',dict(LIVE()[q],n=int(m),h=star(sh))]);last=i;continue
            if v.startswith('chart:'):S[i]=dict(h='',nh=True,ppl=[],w=['chart',dict(k=v[6:].strip(),h=star(sh),s=num0+n,en=ch=='wallet' or None)]);last=i;continue
            if v.startswith('abbr:'):S[i]=dict(h='',w=['abbr',dict(s=sh,w=v[5:].split(';'))],nh=True,pic='home1',ppl=[]);last=i;continue
            if v.startswith('row:'):   # say || 5A | 100 | 50 || row:Exam;Marks;Pass
                if rows and rows[0][0]!=v:rows=[]
                rows.append((v,[c.strip() for c in sh.split('|')]));S[i]=dict(h=star(grp or b['name']),w=['tbl',dict(cols=v[4:].split(';'),rows=[q[1] for q in rows])],at=[110,215,1700,770],ppl=[]);last=i;continue
            rl=REAL and (SP or SF) and '→' not in sh and not v.startswith('quiz') and v!='compare' and ' vs ' not in sh   # real footage with captions instead of a board
            pts=(doc or rl) and (ln or v=='list')
            if pts:
                if ln==1:acc=[]
                acc.append(sh);acc=acc[-6:]
            if (doc or rl) and (SP or SF or ch=='kalam'):
                if not(SP or SF) and lastp:SP,SF=lastp
                o=dict(h='',w=['cap',dict(t=star(sh),no=ln or None) if ch!='vazhi' else dict(t=star(sh),mid=v=='big')])
                st=[0,1,2,3,1][(bi+num0)%5] if bi else 0
                if not pts:
                    if v=='big' and len(prev)>1:prev=[]
                    if st:o['w'][1].update(st=st,prev=prev[-2:])
                    prev.append(sh)
                if vp and x in vp:
                    a,b_=chunk([z['show'] for z in vp],vp.index(x),4);o['w']=['page',dict(L=a,n=b_,h=b['name'] if len(a)>1 and not any(b['name'].strip()==q.strip() for q in a) else '')]
                if pts:o['w']=['capl',dict(h=star(grp) if grp else '',items=acc[:-1]+[star(acc[-1])])]
                elif v=='big':grp=sh
                if SF:o['film']=SF[(j-1)//2%len(SF)]
                elif SP:o.update(pic=SP+'b' if (j-1)//2%2 and os.path.exists(f'bgs/{SP}b.jpg') else SP,pz=1 if j%2 else -1)
                else:o.update(pic='space' if os.path.exists('bgs/space.jpg') else 'night1',pz=1)
                if ch=='nattu' and v in('warn','tick','compare') and not pts:o['w'][1]['i']=icon(low,v)
                if o.get('film') and cut:o['cx']=800
                if rl:V[-1][2]=' ';CH[c]['ac']='#ffb52e'
                lastp=(SP,SF);S[i]=o;last=i;continue
            if ch=='vazhi' and vp and x in vp:
                a,b_=chunk([z['show'] for z in vp],vp.index(x),4);S[i]=dict(h='',pic='old_leaf_no',w=['page',dict(L=a,n=b_,h=b['name'] if len(a)>1 and not any(b['name'].strip()==q.strip() for q in a) else '')]);last=i;continue
            if ch=='nattu':
                e=next((q for r,q in ENG if re.search(r,sh.lower())),None) or next((q for r,q in ENG if re.search(r,low)),None);bk=next((q for r,q in BIKE if re.search(r,sh.lower())),None);txt=star(sh)
                w=['cap',dict(t=txt,no=ln or None)];o=dict(h='',w=w)
                if j==1 and bi==0:o['film']=['enr_a1',FLM['enr_a1']]
                elif bk:o.update(pic=bk,pz=1 if j%2 else -1)
                elif e:o['film']=[e,FLM[e]]
                else:o.update(pic=['bike1','bike2','bike4','bike3'][n%4],pz=1 if j%2 else -1)
                if v in('warn','tick') and not ln:w[1]['i']=icon(low,v)
                st=[0,1,2,3,1][(bi+num0)%5] if bi else 0
                if st and not ln:w[1].update(st=st,prev=prev[-2:]);w[1].pop('i',None)
                if not ln:prev=(prev if v!='big' or len(prev)<2 else [])+[sh]
                if pts:w=o['w']=['capl',dict(h=star(grp) if grp else '',items=acc[:-1]+[star(acc[-1])])]
                elif v=='big':grp=sh
                if o.get('film') and cut:o['cx']=800
                S[i]=o;last=i;continue
            pc=next((q for r,q in PIC.get(ch,[]) if re.search(r,sh.lower())),None) or (next((q for r,q in PIC.get(ch,[]) if re.search(r,pic)),None) if j%2 else None)
            if ch=='vazhi':
                pc=pc or ['old_leaf_no','leaf1','rain1','dusk1','wait1'][n%5]
                if used and used[-1]==pc:pc=['leaf1','rain1','dusk1','wait1','old_leaf_no','bell1'][n%6]
                used.append(pc);S[i]=dict(h='',pic=pc,pz=1 if n%2 else -1,w=['cap',dict(t=star(sh),mid=v=='big')]);last=i;continue
            flm=SF[(j//3)%len(SF)] if SF and ch!='vazhi' and j%3 else None
            if SP and ch!='vazhi' and not k.endswith('001'):pc=SP if j%3 else None   # every second line: the realistic picture of this scene, between them the drawn people
            elif used and pc and used[-1]==pc:pc=None
            used.append(pc)
            if ln:
                acc=[a for a in acc if a[1]!=sh]+[[-1,sh,icon(low,v)]];it=[list(a) for a in acc[-5:]];it[-1][0]=.06;o['w']=['list',dict(items=it)];o['h']=star(grp or sh);pose='pointup' if who2=='arun' else 'talk'
                if who2=='arun' and not cut:o['stick']=330+min(4,len(it)-1)*110
            elif v.startswith('quiz:') and (q:=quiz(sh,v[5:])):o['w']=q;o['h']='';pose='think'
            elif sh.count('→')>1 and ', ' in sh:
                P_=sh.split(', ');o['w']=['list',dict(items=[[round(.05+.8*a/len(P_),2),q,icon(q)] for a,q in enumerate(P_)])];o['h']=star(grp or re.split('[.,?!]',say)[0])
            elif '→' in sh:
                P_=[q.strip() for q in sh.split('→')];o['w']=['flow',dict(items=[[round(.05+.8*a/len(P_),2),q,icon(q)] for a,q in enumerate(P_)])];o['h']=star(P_[0]+' → '+P_[-1] if len(P_)>2 else sh)
            elif v in('compare','list') or re.search(r' vs |≠| = ',sh):
                P_=[q.strip() for q in re.split(r' vs |≠| = ' if re.search(r' vs |≠| = ',sh) else r'(?<=\D), |: ',sh) if q.strip()]
                if len(P_)==2:o['w']=['vs',dict(l=dict(k=.05,i=icon(P_[0]),s=P_[0]),r=dict(k=.5,i=icon(P_[1]),s=P_[1],bg='#fde4df' if v=='warn' or '≠' in sh else '#dcf3e4'))];o['h']=star(sh)
                elif 2<len(P_)<6:o['w']=['icons',dict(cols=min(3,len(P_)),items=[[round(.05+.75*a/len(P_),2),q,icon(q)] for a,q in enumerate(P_)])];o['h']=star(grp or sh)
            if 'w' not in o:
                q=num(sh);o['w']=['obj',dict(i=icon(sh+(' ' if re.search('[a-zஅ-ஹ]{3}',sh.lower()) else say),v))]
                if icon(sh,v)=='1f4a1':o['w'][1]['i']=icon(low,v)
                if q and len(q)<9 and not re.search(r'\d,\s\d',sh):o['w'][1]['n']=q
                if v=='warn':o['w'][1].update(bad=1,c='#e0382b')
                if v=='tick':o['w'][1].update(ok=True,c='#0f9d58')
                o['h']=star(sh)
            if '[Try it' in '['+b['name'] and ch=='gtc':
                M=[["1 kg cake எவ்வளவு?",1]] if j<5 else []
                if j==2:o.update(w=['chat',dict(m=[[.1,'என் கடைல 1 kg cake எவ்வளவு?',1]])])
                if j==3:o.update(w=['chat',dict(m=[[-1,'என் கடைல 1 kg cake எவ்வளவு?',1],[.35,'உங்க கடையோட விலை எனக்கு தெரியாது.',0,'#ffe3de']])])
                if 5<=j<=7:o.update(w=['chat',dict(m=[[-1 if a<j-5 else .1,z,1] for a,z in enumerate(['நீ என் cake shop-ஓட helper.','1 kg cake ₹650, half kg ₹350. Shop time 9 AM - 9 PM.','List-ல இல்லனா, owner-கிட்ட கேட்டு சொல்றேன்னு சொல்லு.']) if a<=j-5])]);o.pop('stick',None)
                if j==8:o.update(w=['chat',dict(m=[[-1,'என் கடைல 1 kg cake எவ்வளவு?',1],[.4,'1 kg cake ₹650. எப்போ வேணும்?',0,'#dcf3e4']])])
                if 2<=j<=8:o['at']=[640,215,1180,780];o['h']=star(sh);pc=None
            if flm and o['w'][0] not in('quiz','chat'):
                o['film']=flm;o.pop('stick',None);o['at']=[60,230,760,700]
                if cut:o.pop('at')
            elif pc and o['w'][0] not in('quiz','chat'):
                o['pic']=pc;o['pz']=1 if n%2 else -1;o.pop('stick',None);o['at']=[1120,230,760,700] if pc in('goal1','note1','home1') and not cut else [60,230,760,700]
                if cut:o.pop('at')
            else:
                if not os.path.exists(f'sp/{who2}_{pose}_00.webp'):pose='talk'
                o['ppl']=[[who2,pose,1600]] if o['w'][0]!='chat' else [[who2,'talk',300]]
            if SM and o['w'][0] in('obj','list') and not pc_menu(sh):   # written on a surface, the earlier lines stay
                if ln==1 or len(SL)>=4 or (v=='big' and len(SL)>2):SL=[]
                SL.append(sh);o={'h':star(re.sub(r'^\d+ ','',b['name'])),'w':['surf',dict(k=SM,L=SL[:-1]+[star(sh)])],'ppl':[],'at':[150,185,1620,810]}
            if not ln:grp=sh
            S[i]=o;last=i
    os.makedirs('au',exist_ok=True)
    keys={i:s.pop('keys') for i,s in S.items() if 'keys' in s}
    for i in keys:S[i]['ppl']=[]
    if not doc:beside(ch,S,V)
    if doc:   # a phone or a bulb pasted on an earthworm says nothing: only tick and warning stay
        for q in S.values():
            if q.get('stick') and not re.search('2705|26a0|274c',json.dumps(q['stick'])):q.pop('stick')
    if not doc:   # 28 Dec, owner: no human dolls at all; what they stood beside now takes the middle of the picture
        for i,q in S.items():
            if q.get('ppl'):
                q['ppl']=[];q.pop('stick',None)
                if q.get('w') and q['w'][0] not in('surf','tbl','end10','fullvid') and not cut:q['at']=[300,205,1320,790]
            if q.get('w') and q['w'][0]=='end10' and not cut:q['at']=[400,225,1120,790]
    effects(ch,S,V,num0,bool(cut))
    open(f'au/{key}.js','w').write(f'const S={json.dumps(S,ensure_ascii=False)};\nconst CH={json.dumps(CH,ensure_ascii=False)};\nbook(S,CH,{{rooms:1,tr:'+json.dumps((lambda q,k:q[k%len(q):]+q[:k%len(q)])(TRL[ch],num0*2+(3 if cut else 0)))+','+("wall:'net'," if ch in('gtc','vazhi') else '')+f'keys:{json.dumps(keys,ensure_ascii=False)}'+(',font:'+json.dumps(FONT[ch][num0%len(FONT[ch])]) if FONT[ch][num0%len(FONT[ch])] else '')+(",cur:'$'" if ch=='wallet' else '')+(',tall:1,cover:'+json.dumps(cover(ch,k,h),ensure_ascii=False) if cut else '')+'});\n')
    json.dump(dict(lines=V,pause=PZ,title=h['title'],miss=miss),open(f'au/{key}.json','w'),ensure_ascii=False);return key,len(V),miss
if __name__=='__main__':
    for k in sys.argv[1:]:
        a,b,m=build(k);print(a,b,'lines, voices still missing:',len(m),m if len(m)<25 else '')
