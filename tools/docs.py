"""docs.py [report]: docs/3-plan.md from the present state, with "report" also docs/4-report.md (numbers of the day), then every docs/*.md as PDF and Word in docs/files/.
Needs pandoc and Google Chrome. docs/1 and docs/2 are written by hand. No secret is ever in them (public repository)."""
import datetime as D,glob,html,json,os,re,statistics,subprocess,sys
import control as K,pub,reels
R=K.R;IST=D.timezone(D.timedelta(hours=5,minutes=30));NOW=D.datetime.now(IST);C=K.CH;W=json.load(open(R+'/state/work.json'));nf=lambda n:'–' if n is None else f'{n:,}'
esc=lambda s:str(s).replace('|','/').replace('\n',' ').strip()
def titles(c):
    T=[x.strip() for x in open(f'{R}/plan/titles-{c}.txt') if x.strip()];n=0
    for f in sorted(glob.glob(f'{R}/scripts/{c}/[0-9]*.txt')):
        n=int(os.path.basename(f)[:3]);h=next((l[8:].strip() for l in open(f) if l.startswith('# title:')),'')
        if h and n<=len(T):T[n-1]=h
    return T
def soon(w):return sum(isinstance(v,dict) and (bool(v.get('private')) or v['at'][:16]>NOW.strftime('%Y-%m-%dT%H:%M')) for v in w.get('posted',{}).values())   # on YouTube, not public yet
def plan():
    o=[f'# 3. இதுவரைக்கும் என்ன, அடுத்து என்ன\n\nதானா உருவானது: {NOW:%d %b %Y, %I:%M %p}\n\n## எண்ணிக்கை\n\n| சேனல் | தலைப்பு | Script | Voice ஓடுது | Ready (Private) | Posted (Public) | நாளைக்கு எத்தனை |\n| --- | --- | --- | --- | --- | --- | --- |']
    tt=0
    for c in C:
        k=c['id'];w=W[k];T=titles(k);tt+=len(T);o.append(f"| {c['name']} | {len(T)} | {len(glob.glob(f'{R}/scripts/{k}/[0-9]*.txt'))} | {len(w.get('voice_running',[]))} | {len(w.get('ready',[]))+soon(w)} | {len(w.get('posted',{}))-soon(w)} | {c['per_day']} full, {c.get('shorts_per_day',0)} Short/Reel |")
    o.append(f"\nமொத்த தலைப்பு: **{tt}**. ஒரு வருஷத்துக்கு வேணும்: {365*len(C):,}.\n\n## Post நேரம் (IST)\n\n| சேனல் | Full video | Short, Reel |\n| --- | --- | --- |")
    for c in C:l,s=K.times(c['id']);o.append(f"| {c['name']} | {l} | {', '.join(s) or 'இல்ல'} |")
    o.append("| Marketing Tips Tamil | இல்ல | 11 ஜனவரி வரை 07:11, 15:11, 23:11. 12 ஜனவரி முதல் 11:11, 23:11 |\n\n## ஒவ்வொரு video-லயும் என்ன இருக்கும்\n\n1. Hook கேள்வி → \"வாங்க, எப்படின்னு பாக்கலாம்\" → welcome → logo\n2. ஒரு நிஜ வாழ்க்கை கதை\n3. விஷயம், step by step\n4. Calculation அல்லது நேர்ல காட்டுறது\n5. சுருக்கம்\n6. Ending, 10 நொடிக்குள்ள\n\nShort, Reel: அந்த video-ஓட நடுவுல இருந்து, பதிலுக்கு முன்னாடி நிக்கும், full video-ஐ காட்டி முடியும்.\n\n## என்ன resources\n\nScript: Claude. Facts: SEBI, NISM, RBI, AMFI, US அரசு site-கள், பழைய தமிழ் நூல்கள். குரல்: IndicF5, Kaggle. Editing: நம்ம சொந்த engine. Footage: NASA, NOAA, Pixabay. Post: YouTube API, Buffer.\n\nஒவ்வொரு script-ஓட source link, அந்த script file-ல மேல `# src:` வரியில இருக்கு.\n\n## வளர்ச்சிக்கு அடுத்த படிகள்\n\n1. எல்லா சேனலும் 30 நாள் விடாம ஒரே நேரத்துல post ஆகணும்.\n2. 15 நாளுக்கு ஒரு தடவை report பார்த்து, நல்லா போன 2 topic-ஐ தொடரா மாத்தணும்.\n3. Instagram comment-க்கு தானா reply + guide link.\n4. Marketing Tips, Money Mastery-ல மட்டும் ரெண்டாவது Reel. மத்ததுக்கு எண்கள் பார்த்து.\n5. Galaxy Tech Corner: demo video → website enquiry.\n6. ரெண்டு மாசம் கழிச்சு: Jobs & Career சேனல், webinar.\n\n## Upgrade தேவைப்பட்டா\n\n| எப்போ | என்ன |\n| --- | --- |\n| 3-க்கு மேல புது Instagram | இன்னொரு Buffer channel (காசு) |\n| Kaggle 30 மணி நேரம் பத்தலனா | Marketing Tips 2 post, அப்புறம் குறைவான சேனல் |\n| Customer website, CRM ஆரம்பிச்சா | Hostinger VPS |\n| Script stock தீர்ந்தா | Claude plan ஒரு மாசம் |\n\n# எல்லா தலைப்பும்\n")
    for c in C:
        k=c['id'];n=len(glob.glob(f'{R}/scripts/{k}/[0-9]*.txt'));o.append(f"## {c['name']}\n\n"+'\n'.join(f"{i}. {t}{' ✅' if i<=n else ''}" for i,t in enumerate(titles(k),1))+'\n')
    o.append('✅ = script எழுதியாச்சு.\n');x=R+'/plan/titles-gtc-tools.txt';y=R+'/plan/titles-nattu-robotics.txt'
    for f,t in((x,'Galaxy: நீங்களே பண்ணலாம் வரிசை'),(y,'Nattu Boltu: robotics, Arduino, IoT')):
        o.append(f'## {t}\n\n'+'\n'.join('- '+l.strip() for l in open(f) if l.strip() and l[0]!='#')+'\n')
    open(R+'/docs/3-plan.md','w').write('\n'.join(o))
RISKY=re.compile('கோடீஸ்வர|பங்கு|லட்ச|profit|nifty|ஆக்கப்போக|வளரப்போக|வாங்க வேண்டிய|crore')   # titles that promise riches or name shares: never suggested (SEBI rules, no tips)
STOP=set('tamil shorts the and for with youtube video part chapter unit nism in of to a is'.split())
def words(t):return {w.lower() for w in re.findall(r'[A-Za-z][A-Za-z]{2,}|[\u0b80-\u0bff]{3,}',re.sub(r'#\w+','',t))}-STOP
def hints(L,k='v'):
    """what the better half shares; only said when there are enough videos"""
    L=[x for x in L if x.get(k) is not None]
    if len(L)<10:return [f'இன்னும் {10-len(L)} video வந்தா தான் நம்பி சொல்ல முடியும். இப்போதைக்கு முதல் 5-ஐ மட்டும் பாருங்க.']
    m=statistics.median(x[k] for x in L);o=[];A={}
    for x in L:
        for w in words(x['t']):A.setdefault(w,[]).append(x[k])
    G=sorted(((statistics.mean(v)/max(1,m),w,len(v)) for w,v in A.items() if len(v)>=3 and not RISKY.search(w)),reverse=True)
    if any(RISKY.search(x['t']) for x in sorted(L,key=lambda x:-x[k])[:5]):o.append('முதல் 5-ல "கோடீஸ்வரர்", share பேர் மாதிரி தலைப்பு இருக்கு. Views வந்தாலும் அதை தொடர வேண்டாம்: SEBI rules, monetization ரெண்டுக்கும் ஆபத்து.')
    if G and G[0][0]>=1.4:o.append('**அதிகம் பண்ணுங்க:** '+', '.join(f'"{w}" ({n} video, சராசரியை விட {r:.1f} மடங்கு)' for r,w,n in G[:3] if r>=1.4))
    B=[g for g in G[::-1] if g[0]<=.6][:3]
    if B:o.append('**மாத்திப் பாருங்க:** '+', '.join(f'"{w}" ({n} video, சராசரியில {r*100:.0f}%)' for r,w,n in B))
    q=[x[k] for x in L if '?' in x['t']];z=[x[k] for x in L if '?' not in x['t']]
    if len(q)>=3 and len(z)>=3:
        a,b=statistics.median(q),statistics.median(z)
        if max(a,b)>=1.3*max(1,min(a,b)):o.append(f"**தலைப்பு:** கேள்வியா இருக்கிறது {nf(round(a))}, இல்லாதது {nf(round(b))} views. {'கேள்வி' if a>b else 'நேரடி'} தலைப்பு நல்லது.")
    s=[x for x in L if x.get('s')]
    if s:x=max(s,key=lambda x:x['s']/max(1,x['v'] or 1) if (x['v'] or 0)>=100 else 0);o.append(f"**அதிகம் save:** {esc(x['t'])[:80]}. இதே மாதிரி list, plan வகை Reel போடுங்க.") if (x['v'] or 0)>=100 else 0
    return o or ['பெரிய வித்தியாசம் எதுவும் இல்ல. இதே மாதிரி தொடருங்க, ஒரு புது topic முயற்சி பண்ணுங்க.']
def report():
    IG=reels.everything();H=json.load(open(R+'/state/history.json'));Y=sorted(H);old=next((d for d in Y if d>=(NOW.date()-D.timedelta(days=16)).isoformat()),None)
    A=[(c['id'],c.get('en') or c['name'],c,c['ig']) for c in C]+[('old','Marketing Tips Tamil',dict(id='old',handle='@marketingtipstamil'),'@marketingtipstamil')]+[(w['id'],w['name'],w,'') for w in json.load(open(R+'/plan/watch.json'))]
    o=[f'# 4. வளர்ச்சி report\n\n{NOW:%d %b %Y}. மாசத்துக்கு 2 தடவை (1, 16 தேதி) தானா வரும்.\n']
    for k,n,c,ig in A:
        o.append(f'## {n}\n');N=pub.numbers(c)
        if N:
            g=H.get(old,{}).get(k) if old else None;d0,d1=(N['subs']-g[0],N['views']-g[1]) if g else (0,0);L=N['videos'];o.append(f"**YouTube:** {nf(N['subs'])} subscribers{f' ({d0:+,})' if g else ''}, {nf(N['views'])} views{f' ({d1:+,})' if g else ''}, {N['n']} videos.\n")
            if L:
                o.append('| | YouTube முதல் 5 | Views | Likes |\n| --- | --- | --- | --- |\n'+'\n'.join(f"| {i} | [{esc(x['t'])[:90]}](https://youtu.be/{x['id']}) | {nf(x['v'])} | {nf(x['l'])} |" for i,x in enumerate(sorted(L,key=lambda x:-(x['v'] or 0))[:5],1))+'\n');o+=['- '+x for x in hints(L)]+['']
            else:o.append('இன்னும் video இல்ல.\n')
        else:o.append('YouTube எண்கள் இப்போ கிடைக்கல.\n')
        L=IG.get(ig.lstrip('@').lower()) if ig.startswith('@') else None
        if L:
            o.append(f"**Instagram {ig}:** {len(L)} Reels, {nf(reels.total(L,'v'))} views, {nf(reels.total(L,'l'))} likes, {nf(reels.total(L,'s'))} saves, {nf(reels.total(L,'sh'))} shares.\n\n| | Instagram முதல் 5 | Views | Likes | Saves |\n| --- | --- | --- | --- | --- |\n"+'\n'.join(f"| {i} | {'['+esc(x['t'])[:90]+']('+x['url']+')' if x['url'] else esc(x['t'])[:90]} | {nf(x['v'])} | {nf(x['l'])} | {nf(x['s'])} |" for i,x in enumerate(sorted(L,key=lambda x:-(x['v'] or 0))[:5],1))+'\n');o+=['- '+x for x in hints(L)]+['']
        elif L==[]:o.append(f'**Instagram {ig}:** இன்னும் Reel இல்ல.\n')
    open(R+'/docs/4-report.md','w').write('\n'.join(o))
CSS='''@page{size:A4;margin:18mm 16mm}body{font:11.5pt/1.55 "Noto Sans Tamil","Noto Sans","Nirmala UI",sans-serif;color:#1b1f24}h1{font-size:21pt;line-height:1.25;margin:0 0 8pt}h1:not(:first-of-type){break-before:page}h2{font-size:14.5pt;margin:18pt 0 6pt;color:#0b5a53;break-after:avoid}p,li{orphans:2;widows:2}table{border-collapse:collapse;width:100%;font-size:10pt;margin:8pt 0}td,th{border:.6pt solid #c9d1d6;padding:4pt 6pt;text-align:left;vertical-align:top;overflow-wrap:anywhere}th{background:#eaf4f2}tr{break-inside:avoid}pre{background:#f3f5f6;border-radius:5pt;padding:8pt 10pt;white-space:pre-wrap;overflow-wrap:anywhere;font-size:10pt;break-inside:avoid}code{font-family:"Noto Sans Mono","Noto Sans Tamil",monospace;font-size:.92em}a{color:#0b5a9d}'''
def widths(f):
    from docx import Document
    from docx.shared import Cm
    d=Document(f)
    for t in d.tables:
        m=[max(6,min(38,max(len(c.text)*.45 for c in col.cells))) for col in t.columns];z=17/sum(m);t.autofit=False
        for col,w in zip(t.columns,m):
            col.width=Cm(w*z)
            for c in col.cells:c.width=Cm(w*z)
    d.save(f)
def files():
    O=R+'/docs/files';os.makedirs(O,exist_ok=True)
    F=sorted(glob.glob(R+'/docs/[0-9]*.md'))+[R+'/HANDOVER.md']
    for f in F:
        b=os.path.basename(f)[:-3].replace('HANDOVER','Handover');h=f'/tmp/{b}.html';t=open(f).read()
        x=subprocess.run(['pandoc','-f','gfm','-t','html',f],capture_output=True,text=True,check=True).stdout
        open(h,'w').write(f'<!doctype html><html lang="ta"><meta charset="utf-8"><title>{html.escape(t.split(chr(10))[0].strip("# "))}</title><style>{CSS}</style>{x}</html>')
        ch=next(c for c in('google-chrome','google-chrome-stable','chromium') if subprocess.run(['which',c],capture_output=True).returncode==0)
        subprocess.run([ch,'--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={O}/{b}.pdf','file://'+h],check=True,capture_output=True)
        subprocess.run(['pandoc','-f','gfm',f,'-o',f'{O}/{b}.docx'],check=True);subprocess.run([sys.executable,R+'/tools/docstyle.py',f'{O}/{b}.docx'],check=True,capture_output=True);widths(f'{O}/{b}.docx');print(b,os.path.getsize(f'{O}/{b}.pdf')>>10,'KB')
def skill():
    import zipfile
    z=zipfile.ZipFile(R+'/docs/files/youtube-automation.skill','w',zipfile.ZIP_DEFLATED);z.write(R+'/docs/skill/SKILL.md','youtube-automation/SKILL.md')
    for f in sorted(glob.glob(R+'/docs/[0-9]*.md'))+[R+'/HANDOVER.md',R+'/PLAN.md']:z.write(f,'youtube-automation/references/'+os.path.basename(f).replace('HANDOVER','Handover'))
    z.close()
if __name__=='__main__':
    plan()
    if 'report' in sys.argv:report()
    files()
    skill()
