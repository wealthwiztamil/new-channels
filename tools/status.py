"""status.py: the midnight message on Telegram (and the answer to "report"), one block per channel. python3 tools/status.py [send]
Scripts are counted from the folders; voices, edits, stock and posts come from state/work.json. The older channel's
numbers are read (only read) from its private repo with OLD_REPO_READ_TOKEN."""
import html,base64,glob,json,os,sys,urllib.parse,urllib.request,datetime as D
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));IST=D.timezone(D.timedelta(hours=5,minutes=30));now=D.datetime.now(IST);today=(now-D.timedelta(hours=3)).date().isoformat();   # the message of midnight still speaks of the day that ended
g=lambda k:os.environ.get(k,'').strip()
import reels,pub
IG={}
IN={c['id']:c for c in json.load(open(R+'/plan/channels.json'))}
CH=[(c['id'],c['name'],c['per_day']) for c in json.load(open(R+'/plan/channels.json'))]
def rng(a):
    """[1,2,3,7] -> 1-3, 7"""
    a=sorted(set(map(int,a)));o=[]
    for x in a:
        if o and x==o[-1][1]+1:o[-1][1]=x
        else:o.append([x,x])
    return ', '.join(str(p) if p==q else f'{p}-{q}' for p,q in o)
def block(name,total,posted,today_n,ready,rendering,vdone,vrun,perday,note=''):
    busy=set(posted)|set(ready)|set(rendering)|set(vdone)|set(vrun);left=total-len(busy);n=lambda a:f'{len(a)}'+(f'  (EP {rng(a)})' if 0<len(a)<=60 and name=='Marketing Tips Tamil' else '')
    days=lambda k:f'{k/perday:.0f} நாள்' if k else '0'
    return '\n'.join([f'📺 <b>{name}</b>',f'✅ இன்னைக்கு post: {today_n}   |   மொத்தம்: {len(posted)}',f'🎬 Post பண்ண ரெடி: {n(ready)}'+(f' = {days(len(ready))}' if ready else ''),f'✂️ Editing நடக்குது (GitHub): {n(rendering)}',f'🎙 Voice முடிஞ்சது, video editing இன்னும் ஆரம்பிக்கல: {n(vdone)}',f'⏳ Voice record ஆகிட்டு இருக்கு (Kaggle): {n(vrun)}',f'📝 Script எழுதியாச்சு, voice இன்னும் record ஆகல: {left} = {days(left)}',f'📚 மொத்த scripts: {total}']+([note] if note else []))
def tube(c):
    n=pub.numbers(c);return f"\n▶️ <b>YouTube</b>: {n['subs']:,} subscribers   |   👁 {n['views']:,}   |   {n['n']} videos" if n else ''
def insta(name):
    L=IG.get((name or '').lstrip('@').lower())
    if not (name or '').startswith('@'):return ''
    if L is None:return f'\n📸 Instagram {name}: படிக்க முடியல'
    if not L:return f'\n📸 Instagram {name}: இன்னும் Reel post ஆகல'
    z=lambda k:(lambda t:'–' if t is None else f'{t:,}')(reels.total(L,k));b=max(L,key=lambda x:x.get('v') or 0)
    return f"\n📸 <b>Instagram {name}</b>\nReels: {len(L)}   |   👁 {z('v')}   ❤️ {z('l')}   💬 {z('c')}   🔖 {z('s')}   ↗️ {z('sh')}"+(f"\n🏆 அதிகம் பார்த்தது: {html.escape(b['t'][:70])} ({b['v']:,})" if b.get('v') else '')
def old():
    t=g('OLD_REPO_READ_TOKEN')
    def get(p):
        r=urllib.request.Request('https://api.github.com/repos/wealthwiztamil/tamil-shorts/'+p,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.github+json','User-Agent':'status'});return json.load(urllib.request.urlopen(r,timeout=60))
    if os.environ.get('OLD_STATE'):s=json.load(open(os.environ['OLD_STATE']));N=int(os.environ['OLD_TOTAL'])
    elif not t:return '📺 <b>Marketing Tips Tamil</b>\n⚠️ OLD_REPO_READ_TOKEN இன்னும் சேர்க்கல'
    else:
        try:
            tree=get('git/trees/main?recursive=1')['tree'];N=sum(x['path'].startswith('data/year/scripts/') and x['path'].endswith('.json') for x in tree);sha=next(x['sha'] for x in tree if x['path']=='data/year/state.json');s=json.loads(base64.b64decode(get('git/blobs/'+sha)['content']))
        except Exception as e:return f'📺 <b>Marketing Tips Tamil</b>\n⚠️ படிக்க முடியல ({type(e).__name__})'
    P=s.get('posted',{});ep=[p.get('episode') or 0 for p in P.values()];ep=[x for x in ep if isinstance(x,int) and x>0];td=sum(str(p.get('slot','')).startswith(today) for p in P.values());v=(s.get('voice') or {}).get('episodes',[]);bad=s.get('missed',[]);return block('Marketing Tips Tamil',N,ep,td,s.get('ready',[]),[],[],v,3,f'⚠️ விட்டுப்போனது: {len(bad)}' if bad else '')
def text():
    IG.update(reels.everything());W=json.load(open(R+'/state/work.json'));o=[f'📊 <b>{len(CH)+1} சேனல் status</b>\n{now:%d %b %Y, %I:%M %p}',old()+tube(dict(id='old',handle='@marketingtipstamil'))+insta('@marketingtipstamil')]
    for c,name,pd in CH:
        s=W.get(c,{});p=s.get('posted',{});o.append(block(name,len(glob.glob(f'{R}/scripts/{c}/[0-9]*.txt')),[int(x) for x in p],sum(str(v['at'] if isinstance(v,dict) else v).startswith(today) for v in p.values()),*(s.get(k,[]) for k in('ready','rendering','voice_done','voice_running')),pd)+tube(IN[c])+insta(IN[c].get('ig','')))
    soon=[f"{html.escape(x['ta'])} ({D.date.fromisoformat(x['d']):%d %b})" for x in json.load(open(R+'/plan/calendar.json')) if 0<=(D.date.fromisoformat(x['d'])-now.date()).days<=15]
    if soon:o.append('📅 <b>15 நாளுக்குள்ள:</b> '+', '.join(soon)+'. இதுக்கு content யோசிங்க.')
    n=len(glob.glob(R+'/scripts/shorts/*.txt'));o.append(f'🎞 Money Mastery தனி Shorts scripts: {n}');return '\n\n'.join(o)
if __name__=='__main__':
    m=text()
    if sys.argv[1:]==['send']:
        t,c=g('ALERT_BOT_TOKEN'),g('TELEGRAM_CHAT_ID')
        if not(t and c):print('ALERT_BOT_TOKEN or TELEGRAM_CHAT_ID is not in Secrets yet, nothing sent');sys.exit(0)
        P=['']
        for b in m.split('\n\n'):
            if len(P[-1])+len(b)>3800:P.append('')
            P[-1]+=('\n\n' if P[-1] else '')+b
        try:
            for b in P:urllib.request.urlopen(f'https://api.telegram.org/bot{t}/sendMessage',urllib.parse.urlencode(dict(chat_id=c,text=b,parse_mode='HTML',disable_web_page_preview='true')).encode(),timeout=60)
            print('sent')
        except urllib.error.HTTPError as e:sys.exit(f'Telegram refused: HTTP {e.code}')
    else:print(m)
