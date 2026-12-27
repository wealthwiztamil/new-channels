"""bot.py: the alerts bot takes the owner's orders. Runs every few minutes in GitHub Actions, answers, and stays 4 more minutes after each message.
Only TELEGRAM_CHAT_ID is obeyed. It reads ALERT_BOT_TOKEN's messages only, never those of the older bot.
Orders go to state/control.json, free words to state/notes.json (public repository: no private matters)."""
import datetime as D,html,json,os,re,sys,time,urllib.error,urllib.parse,urllib.request
import control as K
R=K.R;IST=D.timezone(D.timedelta(hours=5,minutes=30));g=lambda k:os.environ.get(k,'').strip();T,ME=g('ALERT_BOT_TOKEN'),g('TELEGRAM_CHAT_ID');API=g('TG_API') or 'https://api.telegram.org';SF=R+'/state/bot.json';STAY=int(g('STAY') or 240)
now=lambda:D.datetime.now(IST);e=lambda s:html.escape(str(s),quote=False)
def tg(m,**q):
    d=urllib.parse.urlencode({k:json.dumps(v) if isinstance(v,(dict,list)) else v for k,v in q.items()}).encode();return json.load(urllib.request.urlopen(f'{API}/bot{T}/{m}',d,timeout=60))['result']
def say(t,kb=None):
    q=dict(chat_id=ME,text=t[:4000],parse_mode='HTML',disable_web_page_preview='true')
    if kb:q['reply_markup']=dict(inline_keyboard=[[dict(text=a,callback_data=b) for a,b in r] for r in kb])
    tg('sendMessage',**q)
MENU=[[('📊 Status','status'),('⚠️ பிரச்சனை','alerts')],[('📦 எத்தனை நாளைக்கு இருக்கு','stock')],[('⏸ நிறுத்து','p?'),('▶️ திரும்ப ஆரம்பி','r?')],[('🕐 நேரம் மாத்து','t?'),('⏭ Video விடு','s?')],[('💡 Topic சேர்','i?'),('📝 குறிப்பு','n!')],[('⚙️ இப்ப இருக்கிற settings','set')]]
pick=lambda a,only=None:[[(c['name'],f"{a}:{c['id']}")] for c in K.CH if only is None or c['id'] in only]
def find(w):
    w=re.sub(r'[^\w]','',w.lower())
    for c in K.CH:
        if w and w in [c['id'],re.sub(r'[^\w]','',c['name'].lower()),*[x.lower() for x in re.findall(r'\w+',c['name']) if len(x)>3 and x.lower() not in('tamil','corner')]]:return c['id']
def nm(c):return e(K.BY[c]['name'])
def work():return json.load(open(R+'/state/work.json'))
def stock():
    import glob
    o=['📦 <b>எத்தனை நாளைக்கு இருக்கு</b>']
    for c in K.CH:
        w=work().get(c['id'],{});r=len(w.get('ready',[]));n=len(glob.glob(f"{R}/scripts/{c['id']}/[0-9]*.txt"))-len(w.get('posted',{}))-r;o.append(f"\n<b>{e(c['name'])}</b>\nVideo ரெடி: {r} = {r/c['per_day']:.0f} நாள்\nScript: {n} = {n/c['per_day']:.0f} நாள்")
    return '\n'.join(o)
def settings():
    d=K.load();o=['⚙️ <b>Settings</b>']
    for c in K.CH:
        k=c['id'];l,s=K.times(k);o.append(f"\n<b>{e(c['name'])}</b>: {'⏸ நிறுத்தியிருக்கு' if K.paused(k) else '▶️ on'}\nFull video {l}"+(f", Short {', '.join(s)}" if s else '')+(f"\nவிட்ட videos: {', '.join(map(str,d['skip'][k]))}" if d['skip'].get(k) else '')+(f"\nபுது topics: {len(d['topics'][k])}" if d['topics'].get(k) else ''))
    return '\n'.join(o)
def clock(x):
    """17:30, 5.30 pm, 5 PM -> 17:30"""
    m=re.fullmatch(r'\s*(\d{1,2})(?:[:.](\d{2}))?\s*(am|pm)?\s*',x.lower())
    if not m:return None
    h,n=int(m[1]),int(m[2] or 0)
    if m[3]:
        if not 1<=h<=12:return None
        h=h%12+(12 if m[3]=='pm' else 0)
    return f'{h:02d}:{n:02d}' if h<24 and n<60 else None
def do(a,s):
    """one order; s is the small memory of what was asked last. Returns None or (text, keyboard)"""
    d=K.load();p=a.split(':')
    if a in('start','menu','help'):return 'என்ன பண்ணணும்?',MENU
    if a=='status':
        import status;return status.text(),None
    if a=='alerts':
        P=[x['text'] for x in json.load(open(R+'/state/alerts.json')).values()];return ('\n\n'.join(P) if P else '✅ கடைசியா check பண்ணப்போ எந்த பிரச்சனையும் இல்ல.'),None
    if a=='stock':return stock(),None
    if a=='set':return settings(),MENU[2:4]
    if a=='p?':return 'எந்த channel-ஐ நிறுத்தணும்?',pick('p',[c['id'] for c in K.CH if not K.paused(c['id'])])
    if a=='r?':
        L=[c['id'] for c in K.CH if K.paused(c['id'])];return ('எந்த channel-ஐ ஆரம்பிக்கணும்?',pick('r',L)) if L else ('எல்லா channel-ம் ஓடிட்டு தான் இருக்கு.',None)
    if a in('t?','s?','i?'):return {'t':'எந்த channel-ஓட நேரம்?','s':'எந்த channel-ல?','i':'எந்த channel-க்கு topic?'}[a[0]],pick(a[0])
    if a=='n!':s['ask']='n';return '📝 என்ன மாத்தணும்னு எழுதுங்க. அடுத்து Claude அல்லது ChatGPT திறக்கும்போது அது செய்யும்.\n\n⚠️ Password, key, சொந்த விஷயம் எழுதாதீங்க.',None
    if len(p)>1 and p[1] in K.BY:
        k,c=p[0],p[1]
        if k in 'pr':
            d['paused'][c]=k=='p';K.save(d);return (f'⏸ <b>{nm(c)}</b> நிறுத்தியாச்சு. நீங்க ஆரம்பிக்க சொல்ற வரைக்கும் எதுவும் post ஆகாது.' if k=='p' else f'▶️ <b>{nm(c)}</b> திரும்ப ஆரம்பிச்சாச்சு.'),[[('▶️ திரும்ப ஆரம்பி','r:'+c)]] if k=='p' else None
        if k=='t':
            l,h=K.times(c)
            if len(p)==2 and h:return f'<b>{nm(c)}</b>: எது?',[[(f'Full video ({l})',f't:{c}:long'),(f"Short ({', '.join(h)})",f't:{c}:short')]]
            w=p[2] if len(p)>2 else 'long'
            if w not in('long','short'):return None
            s['ask']=f't:{c}:{w}';return 'புது நேரத்தை அனுப்புங்க. உதாரணம்: <b>5:30 PM</b>'+(' (ரெண்டுனா: 1 PM, 7 PM)' if w=='short' and len(h)>1 else ''),None
        if k=='s':s['ask']='s:'+c;return f'<b>{nm(c)}</b>: எத்தனையாவது video-வை விடணும்? Number மட்டும் அனுப்புங்க.',None
        if k=='i':s['ask']='i:'+c;return f'<b>{nm(c)}</b>: புது topic என்ன?',None
        if k in('ok','redo') and len(p)==3 and p[2].isdigit():
            if k=='redo':s['ask']=f'redo:{c}:{p[2]}'
            d['verdict'].setdefault(c,{})[p[2]]=dict(say=k,at=now().isoformat(timespec='minutes'));K.save(d);return (f'✅ <b>{nm(c)}</b> video {p[2]}: OK. அடுத்த நேரத்துல post ஆகும்.' if k=='ok' else f'🔁 <b>{nm(c)}</b> video {p[2]}: post ஆகாது. என்ன மாத்தணும்னு எழுதுங்க.'),None
def note(kind,c,t,x=''):
    f=R+'/state/notes.json';L=json.load(open(f)) if os.path.exists(f) else [];L.append(dict(at=now().isoformat(timespec='minutes'),kind=kind,channel=c,video=x,text=t[:1500],done=False));json.dump(L,open(f,'w'),ensure_ascii=False,indent=1)
def words(t,s):
    a=s.pop('ask',None);d=K.load();low=t.strip().lstrip('/').split('@')[0].strip()
    if t.startswith('/') and low in('start','menu','help','status','alerts','stock','settings'):return do('set' if low=='settings' else low,s)
    m=re.match(r'/?(pause|resume|நிறுத்து|ஆரம்பி)\s+(.+)',t.strip(),re.I)
    if m and find(m[2]):return do(('p:' if m[1].lower() in('pause','நிறுத்து') else 'r:')+find(m[2]),s)
    if not a:
        if len(t.split())<3:return 'என்ன பண்ணணும்?',MENU
        note('note','',t);return '📝 குறிச்சு வச்சுட்டேன். அடுத்து Claude அல்லது ChatGPT திறக்கும்போது செய்யும்.\nநீங்களே மாத்தக்கூடியது கீழ இருக்கு:',MENU
    p=a.split(':')
    if p[0]=='n':note('note','',t);return '📝 குறிச்சு வச்சுட்டேன்.',None
    if p[0]=='i':d['topics'].setdefault(p[1],[]).append(t[:300]);K.save(d);note('topic',p[1],t);return f'💡 <b>{nm(p[1])}</b>: topic சேர்த்தாச்சு. அடுத்த scripts எழுதும்போது வரும்.',None
    if p[0]=='redo':note('redo',p[1],t,p[2]);return '📝 குறிச்சு வச்சுட்டேன். மாத்தின பிறகு video திரும்ப வரும்.',None
    if p[0]=='s':
        if not t.strip().isdigit():s['ask']=a;return 'Number மட்டும் அனுப்புங்க, உதாரணம்: 12',None
        n=int(t);
        if str(n) in work().get(p[1],{}).get('posted',{}):return f'Video {n} ஏற்கனவே post ஆயிடுச்சு.',None
        L=d['skip'].setdefault(p[1],[]);n in L or L.append(n);K.save(d);return f'⏭ <b>{nm(p[1])}</b>: video {n}-ஐ விட்டுட்டு அடுத்தது போகும்.',None
    if p[0]=='t':
        L=[clock(x) for x in t.split(',')];old=K.times(p[1])
        if not all(L) or (p[2]=='long' and len(L)>1) or len(L)>3:s['ask']=a;return 'நேரம் புரியல. இப்படி அனுப்புங்க: <b>5:30 PM</b>',None
        d['times'].setdefault(p[1],{})[p[2]]=L[0] if p[2]=='long' else sorted(L);K.save(d);return f"🕐 <b>{nm(p[1])}</b> {'Full video' if p[2]=='long' else 'Short'}: {', '.join(L)}. அடுத்த post-ல இருந்து இந்த நேரம்.",None
def run():
    s=json.load(open(SF)) if os.path.exists(SF) else {};end=time.time()+5;n=0;stop=time.time()+20*60
    while time.time()<min(end,stop):
        U=tg('getUpdates',offset=s.get('offset',0),timeout=min(25,max(1,int(end-time.time()))),allowed_updates=['message','callback_query'])
        for u in U:
            s['offset']=u['update_id']+1;q=u.get('callback_query');m=u.get('message') or {};who=str((q or {}).get('from',{}).get('id') or m.get('chat',{}).get('id') or '')
            if who!=ME:continue
            n+=1;end=time.time()+STAY
            try:
                if q:
                    try:tg('answerCallbackQuery',callback_query_id=q['id'])
                    except urllib.error.HTTPError:pass   # the tap is older than Telegram allows; the order still counts
                    r=do(q.get('data',''),s)
                else:r=words(m['text'],s) if m.get('text') else ('எழுத்துல அனுப்புங்க, voice / photo இன்னும் புரியாது.',None)
                say(*(r or ('என்ன பண்ணணும்?',MENU)))
            except Exception as x:print('order failed:',type(x).__name__);say('⚠️ அது இப்ப முடியல. கொஞ்ச நேரம் கழிச்சு திரும்ப அனுப்புங்க.')
            json.dump(s,open(SF,'w'))
    print(n,'orders')
if __name__=='__main__':
    if not(T and ME):print('ALERT_BOT_TOKEN or TELEGRAM_CHAT_ID is not in Secrets yet');sys.exit(0)
    run()
