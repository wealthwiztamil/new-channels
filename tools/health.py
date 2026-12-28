"""health.py [send]: looks for problems and warns ahead on Telegram. Each warning is sent once; state/alerts.json remembers it.
Channels come from plan/channels.json; CHECK_KEYS=1 also tests every key. Never prints a secret."""
import datetime as D,glob,json,os,re,sys,urllib.error,urllib.parse,urllib.request
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));IST=D.timezone(D.timedelta(hours=5,minutes=30));NOW=D.datetime.now(IST);S=os.environ.get('CHECK_KEYS')=='1';g=lambda k:os.environ.get(k,'').strip()
C=json.load(open(R+'/plan/channels.json'));day=lambda n:(NOW+D.timedelta(days=n)).strftime('%d %b')
def post(u,d,h={}):return json.load(urllib.request.urlopen(urllib.request.Request(u,d,h),timeout=40))
def english(i,what,why):
    """the same warning in English for the app: (what, why, what to do)"""
    k=i.split('-')[0];n=(re.search(r'\d+',what) or [''])[0]
    if k=='limit':return (what.replace('முடிஞ்சது','used'),'The free allowance is nearly used up','See More, Limits')
    return {'key':('YouTube key is missing or stopped','The key is not in GitHub Secrets, or app access was removed','Make a new key in OAuth Playground and update the Secret'),'stock4':(f'Videos left for only {n} days','Voice or editing is slow, or stopped','Tell Claude: "stock is low"'),'stock7':(f'Videos left for only {n} days','Voice or editing is slow, or stopped','Tell Claude: "stock is low"'),
     'script':(f'New scripts left for only {n} days','The written scripts are running out','Ask Claude for the next scripts'),'fail':(re.sub(r'fail ஆயிடுச்சு','failed',what),re.sub(r'[\u0b80-\u0bff]+','',why).strip() or 'See the log','Send this message to Claude'),'buffer':('Buffer key is missing or stopped','The key ended, or a newer one was made','Make a new key in Buffer and update BUFFER_API_KEY'),
     'ig':('Instagram is not connected in Buffer','The connection was lost','Buffer > Channels > Reconnect'),'late':(re.sub(r'video வரல','video did not come',what),'Nothing finished was ready, or an earlier step stopped' if 'ரெடியான' in why else 'Voice or upload stopped on the way','Send this message to Claude')}.get(k,(f'A key ends in {n} days' if k.startswith('exp') else re.sub(r'[\u0b80-\u0bff]+','',what),'Its last day is near' if k.startswith('exp') else '','Replace the key before that day' if k.startswith('exp') else 'Send this to Claude'))
def problems():
    """[{id, ch, bad (True: stopped now), what, why, do, when}]"""
    o=[];add=lambda i,ch,bad,what,why,do,when='':o.append(dict(id=i,ch=ch,bad=bad,what=what,why=why,do=do,when=when,en=english(i,what,why)));W=json.load(open(R+'/state/work.json'))
    for c in C:
        w=W.get(c['id'],{});n=c['name'];k=g(c['key'])
        if S:
            if not k:add('key-'+c['id'],n,True,'YouTube key இல்ல',c['key']+' GitHub Secrets-ல இல்ல','Key எடுத்து அந்த பேர்ல சேர்க்கணும்')
            else:
                try:post('https://oauth2.googleapis.com/token',urllib.parse.urlencode(dict(client_id=g('YT_CLIENT_ID'),client_secret=g('YT_CLIENT_SECRET'),refresh_token=k,grant_type='refresh_token')).encode())
                except urllib.error.HTTPError as e:
                    if e.code in(400,401):add('key-'+c['id'],n,True,'YouTube key நின்னுடுச்சு','App access delete ஆகியிருக்கலாம், இல்ல key பழசாகியிருக்கலாம்','OAuth Playground-ல புது key எடுத்து '+c['key']+'-ஐ Update பண்ணுங்க','இனி upload ஆகாது')
                except Exception:pass   # Google or the network did not answer: no alarm, the next run asks again
        if len(w.get('posted',{}))>=3:   # a channel that has just begun is known to have no stock; stock matters only once the channel is running
            busy=set(map(int,w['posted']));left=(len(w.get('ready',[]))+sum(p.get('at','')>NOW.isoformat() for p in w['posted'].values()))/c['per_day'];tot=len(glob.glob(f"{R}/scripts/{c['id']}/[0-9]*.txt"));sc=(tot-len(busy)-len(w.get('ready',[])))/c['per_day']
            for lim in(4,7):
                if left<lim:add(f"stock{lim}-{c['id']}",n,left<1,f'{left:.0f} நாளைக்கு தான் video இருக்கு','Voice அல்லது editing மெதுவா போகுது, இல்ல நின்னிருக்கு','Claude கிட்ட "stock குறையுது" சொல்லுங்க',f'{day(int(left))}-ல நின்னுடும்');break
            if sc<7:add('script-'+c['id'],n,False,f'{max(0,sc):.0f} நாளைக்கு தான் புது script இருக்கு','எழுதின scripts தீரப் போகுது','Claude கிட்ட அடுத்த scripts கேளுங்க')
        for e in w.get('failed',[]):add(f"fail-{c['id']}-{e.get('n')}-{e.get('stage')}",n,True,f"Video {e.get('n')}: {e.get('stage')} fail ஆயிடுச்சு",e.get('why','காரணம் log-ல இருக்கு'),'Claude கிட்ட இந்த message-ஐ அனுப்புங்க')
    b=g('BUFFER_API_KEY')
    if S and not b:add('buffer','Instagram',True,'Buffer key இல்ல','BUFFER_API_KEY GitHub Secrets-ல இல்ல','Buffer key-ஐ சேர்க்கணும்')
    if b:
        def q(s,**v):
            d=post('https://api.buffer.com',json.dumps(dict(query=s,variables=v)).encode(),{'Authorization':'Bearer '+b,'Content-Type':'application/json','User-Agent':'new-channels'})
            if d.get('errors'):raise ValueError
            return d['data']
        try:
            have={x['name'].lower() for a in q('{ account { organizations { id } } }')['account']['organizations'] for x in q('query($o: OrganizationId!) { channels(input: {organizationId: $o}) { name service isDisconnected } }',o=a['id'])['channels'] if not x.get('isDisconnected')}
            for c in C:
                i=c['ig'].lstrip('@').lower()
                if c.get('buffer')=='new' and i not in have:add('ig-'+c['id'],c['name'],True,f'Instagram @{i} Buffer-ல இல்ல','Instagram connection பிரிஞ்சிருக்கு','Buffer → Channels → Reconnect','Reel போகாது')
        except urllib.error.HTTPError as e:
            if e.code in(401,403):add('buffer','Instagram',True,'Buffer key நின்னுடுச்சு','Key முடிஞ்சிருக்கு, இல்ல புதுசு எடுத்திருக்கீங்க','Buffer-ல புது key எடுத்து BUFFER_API_KEY-ஐ Update பண்ணுங்க','Reel போகாது')
        except Exception:pass
    if S:   # free allowances: told once at 85 %, before anything stops
        try:
            import limits
            for x in limits.build()['items']:
                if x['id'] in('kaggle','github') and x['used'] is not None and x['used']>=.85*x['all']:add(f"limit-{x['id']}-{x['reset'][:10]}",x['name'],x['used']>=x['all'],f"{x['name']}: {x['used']:g} / {x['all']} முடிஞ்சது",'இலவச அளவு தீரப் போகுது','ஒண்ணும் பண்ண வேண்டாம், தானா திரும்ப வரும்' if x['id']=='kaggle' else 'Claude கிட்ட "GitHub minutes save பண்ணு" சொல்லுங்க',x['reset'][:10])
        except Exception as e:print('limits:',type(e).__name__)
    for k,v in json.load(open(R+'/state/expiry.json')).items():
        if k!='_' and v:
            n=(D.date.fromisoformat(v)-NOW.date()).days
            if n<=7:add(f'exp{"3" if n<=3 else "7"}-{k}-{v}',k,n<0,f'{k} இன்னும் {max(n,0)} நாள்ல முடியுது','Key-ஓட கடைசி தேதி '+v,'அதுக்குள்ள key-ஐ மாத்தணும்',v)
    return o
def late():
    """a video that should be public by now but is not: which one, and why"""
    import control as K,pub
    o=[];W=json.load(open(R+'/state/work.json'))
    A=[(c,K.times(c['id'])[0:1],W.get(c['id'],{})) for c in C if W.get(c['id'],{}).get('posted') and not K.paused(c['id'])]+[(dict(id='old',name='Marketing Tips Tamil',handle='@marketingtipstamil'),('07:11','15:11','23:11') if NOW.date().isoformat()<'2027-01-12' else ('11:11','23:11'),None)]
    for c,T,w in A:
        due=[t for d in(0,1) for x in T for t in [D.datetime.combine(NOW.date()-D.timedelta(days=d),D.time(*map(int,x.split(':'))),IST)] if D.timedelta(minutes=45)<=NOW-t<=D.timedelta(hours=5)]
        if not due or (w is not None and K.auto()):continue   # while videos go out as soon as they are ready, there is no fixed time to miss
        n=pub.numbers(c)
        if not n:continue   # YouTube did not answer: no alarm without looking
        P=[D.datetime.fromisoformat(v['time'].replace('Z','+00:00')) for v in n['videos'] if v.get('time')]
        first=min((p['at'] for p in (w or {}).get('posted',{}).values()),default='')   # nothing was promised before the first one
        for t in due:
            if first and t.isoformat(timespec='minutes')<first:continue
            if any(abs(p-t)<=D.timedelta(minutes=44) or t<=p<=NOW for p in P):continue
            if w is None:why='பழைய channel வேலை நடந்த இடத்துல தடங்கல். Voice (Kaggle) அல்லது upload நின்னிருக்கலாம்'
            elif w.get('failed'):e=w['failed'][-1];why=f"Video {e.get('n')}: {e.get('stage')} fail. {e.get('why','')}"
            elif not w.get('ready'):why='Post பண்ண ரெடியான video இல்ல. '+('Voice இன்னும் ஆகிட்டு இருக்கு' if w.get('voice_running') else 'Editing முடியல' if w.get('rendering') or w.get('voice_done') else 'புது voice ஆரம்பிக்கல')
            else:why='Video ரெடியா இருக்கு, ஆனா YouTube-ல public ஆகல'
            o.append(dict(id=f"late-{c['id']}-{t:%m%d-%H%M}",ch=c['name'],bad=True,what=f"{t:%d %b, %I:%M %p} video வரல",why=why,do='Claude கிட்ட இந்த message-ஐ அனுப்புங்க',when=''));o[-1]['en']=english(o[-1]['id'],o[-1]['what'],why)
    return o
def telegram(m):
    t,c=g('ALERT_BOT_TOKEN'),g('TELEGRAM_CHAT_ID')
    if not(t and c):print('Telegram secrets are not there yet');return False
    try:urllib.request.urlopen(f'https://api.telegram.org/bot{t}/sendMessage',urllib.parse.urlencode(dict(chat_id=c,text=m,parse_mode='HTML',disable_web_page_preview='true')).encode(),timeout=60);return True
    except urllib.error.HTTPError as e:print('Telegram refused: HTTP',e.code);return False
def text(p):return f"{'🛑' if p['bad'] else '⚠️'} <b>{p['ch']}</b>: {p['what']}\nகாரணம்: {p['why']}\nசெய்ய வேண்டியது: {p['do']}"+(f"\nஎப்போ: {p['when']}" if p['when'] else '')
if __name__=='__main__':
    P=problems()+late();f=R+'/state/alerts.json';old=json.load(open(f)) if os.path.exists(f) else {};new={}
    json.dump(P,open(R+'/dash/problems.json','w'),ensure_ascii=False)
    for p in P:
        i=p['id'];print(('STOPPED ' if p['bad'] else 'WARNING ')+i);o=old.get(i) or {};new[i]=dict(told=o.get('told',''),text=text(p))
        if not new[i]['told'] and sys.argv[1:]==['send'] and telegram(text(p)):new[i]['told']=NOW.isoformat(timespec='minutes')
    for i,o in old.items():
        if i not in new and o.get('told') and i.split('-')[0] in('key','buffer','ig','fail') and sys.argv[1:]==['send']:telegram('✅ சரியாயிடுச்சு:\n'+o['text'].split('\n')[0])
    json.dump(new,open(f,'w'),ensure_ascii=False,indent=0);print(len(P),'problems')
