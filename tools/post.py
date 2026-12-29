"""post.py next | made <c> <n> <folder> | post <c> <n> <folder> [test]
next: the first video that the owner said OK to and that is not posted yet -> "c n" (or nothing).
made: a finished video goes into the stock (state/work.json) and to Telegram with the OK button.
post: uploads the full video and its Shorts to YouTube, timed for the next free place, and the Reel through Buffer. "test" = private, no time, no Reel."""
import datetime as D,json,os,sys,urllib.parse,urllib.request
import control as K,meta
R=K.R;F=R+'/state/work.json';IST=D.timezone(D.timedelta(hours=5,minutes=30));NOW=D.datetime.now(IST);g=lambda k:os.environ.get(k,'').strip();W=json.load(open(F))
def save():json.dump(W,open(F,'w'),ensure_ascii=False,indent=1)
def tell(t,kb=None):
    q=dict(chat_id=g('TELEGRAM_CHAT_ID'),text=t[:4000],parse_mode='HTML',disable_web_page_preview='true')
    if kb:q['reply_markup']=json.dumps(dict(inline_keyboard=[[dict(text=a,callback_data=b) for a,b in kb]]))
    urllib.request.urlopen(f"https://api.telegram.org/bot{g('ALERT_BOT_TOKEN')}/sendMessage",urllib.parse.urlencode(q).encode(),timeout=60).read()
def send(S,tok,f,cap):
    """the copy on Telegram: three tries; when Telegram does not take it, the video still goes on to YouTube"""
    import time
    for i in range(3):
        try:return S.send(tok,S.small(f),cap)
        except Exception as e:print('Telegram did not take it:',type(e).__name__);time.sleep(20)
def slots(c,n):
    """the next free time for the full video and the times of its Shorts after it"""
    l,s=K.times(c);busy={p.get('at','')[:16] for p in W[c]['posted'].values()};at=lambda d,h:D.datetime.combine(d,D.time(*map(int,h.split(':'))),IST);d=NOW.date()
    while True:
        t=at(d,l)
        if t>NOW+D.timedelta(minutes=20) and t.isoformat()[:16] not in busy:break
        d+=D.timedelta(days=1)
    q=sorted(at(d+D.timedelta(days=i),h) for i in(0,1) for h in s);return t,[x for x in q if x>t]
def upload(c,m,f,when,public=False):
    import upload as U
    os.environ['YT_REFRESH']=g('K_'+c);t=U.token();b=dict(snippet=dict(title=m['title'],description=m['desc'],tags=m['tags'],categoryId='27',defaultLanguage='en' if c=='wallet' else 'ta',defaultAudioLanguage='en' if c=='wallet' else 'ta'),status=dict(privacyStatus='private',selfDeclaredMadeForKids=False,containsSyntheticMedia=True))
    if public:b['status']['privacyStatus']='public'
    elif when:b['status']['publishAt']=when.astimezone(D.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    r=urllib.request.Request('https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status',json.dumps(b).encode(),{'Authorization':'Bearer '+t,'Content-Type':'application/json; charset=UTF-8','X-Upload-Content-Length':str(os.path.getsize(f)),'X-Upload-Content-Type':'video/mp4'})
    u=urllib.request.urlopen(r,timeout=60).headers['Location'];v=json.load(urllib.request.urlopen(urllib.request.Request(u,open(f,'rb').read(),{'Content-Type':'video/mp4','Authorization':'Bearer '+t},method='PUT'),timeout=1200))
    th=f[:-4]+'.jpg'
    for i in range(1 if m['kind']=='long' else 4) if os.path.exists(th) else []:   # YouTube takes the cover of a Short only after it has worked on the video
        if i or m['kind']!='long':
            import time;time.sleep(15)
        try:urllib.request.urlopen(urllib.request.Request('https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId='+v['id'],open(th,'rb').read(),{'Content-Type':'image/jpeg','Authorization':'Bearer '+t}),timeout=120).read();break
        except Exception as e:print('thumbnail not set:',type(e).__name__,getattr(e,'code',''))
    s=v['status'];print('uploaded',c,m['key'],v['id'],s['privacyStatus'],s.get('publishAt',''));return v['id']
def why(e):
    try:m=json.load(e)['error'];return (m if isinstance(m,str) else m.get('message',''))[:200]
    except Exception:return f'{type(e).__name__} {str(e)[:160]}'
if __name__=='__main__':
    a=sys.argv[1]
    if a=='next':
        for c in K.CH:
            c=c['id']
            for n in K.order(c,W[c].get('ready',[])):
                if str(n) not in W[c]['posted'] and K.verdict(c,n)=='ok' and not K.paused(c) and not K.skipped(c,n):print(c,n);sys.exit()
        sys.exit()
    if a=='stopped':
        tell(f"🛑 <b>{K.BY[sys.argv[2]]['name']}</b>: Video {sys.argv[3]} உருவாகல.\nகாரணம்: Voice கிடைக்கல, இல்ல editing நின்னுடுச்சு.\nசெய்ய வேண்டியது: Claude கிட்ட இந்த message-ஐ அனுப்புங்க.");sys.exit()
    c,n,d=sys.argv[2],int(sys.argv[3]),sys.argv[4];I=[(m,f"{d}/{m['key']}.mp4") for m in meta.items(c,n)];name=K.BY[c]['name']
    if a=='again':   # a posted full video with a mistake: the new one goes public, the owner hides the old one (the key may only upload)
        m,f=I[0];P=W[c]['posted'][str(n)]
        import check_video as V
        bad=V.fault(f,'long')
        if bad:sys.exit('not good enough: '+bad)
        new=upload(c,m,f,None,False);P.setdefault('old',[]).append(P['yt']);P['yt']=new;save()
        tell(f"🔁 <b>{name}</b> video {n}: திருத்தின video Private-ல இருக்கு. பாத்துட்டு சரியா இருந்தா Public ஆக்குங்க: https://studio.youtube.com/video/{new}/edit\nஅப்புறம் பழசை Unlisted ஆக்குங்க: https://studio.youtube.com/video/{P['old'][-1]}/edit");sys.exit()
    if a=='shorts':   # Shorts and Reels made later for a number that is already posted: the first goes out now, each further one at the next Short time that is free
        P=W[c]['posted'][str(n)];have={e['key'] for e in P['shorts']};day,ti=NOW.date(),K.times(c)[1];busy={e['at'][:16] for p in W[c]['posted'].values() for e in p['shorts']};free=(t for i in range(30) for h in sorted(ti) for t in [D.datetime.combine(day+D.timedelta(days=i),D.time(*map(int,h.split(':'))),IST)] if t>NOW+D.timedelta(minutes=30) and t.isoformat()[:16] not in busy);first=True
        import check_video as V,shutil
        for cut in meta.cuts(c,n):
            m=meta.short(c,n,cut,P.get('yt',''));f=f"{d}/{m['key']}.mp4"
            if m['key'] in have or not os.path.exists(f):continue
            bad=V.fault(f,'short')
            if bad:sys.exit('not good enough: '+bad)
            w=NOW if first else next(free);e=dict(at=w.isoformat(timespec='minutes'),key=m['key'],yt=upload(c,m,f,None if first else w,first));P['shorts'].append(e);save()
            open('/tmp/covers.txt','a').write(f"{c} {n} {f[:-4]}.jpg {e['yt']}\n")
            if K.BY[c].get('buffer')=='old':os.makedirs('/tmp/reel',exist_ok=True);i=len(P['shorts']);shutil.copy(f,f'/tmp/reel/{i}.mp4');json.dump(dict(ig=K.BY[c]['ig'],text=m['reel'],at=w.isoformat()),open(f'/tmp/reel/{i}.json','w'));e['reel']='older-buffer';save()
            tell(f"🎬 <b>{name}</b>: Short + Reel {w:%d %b, %I:%M %p}\n{m['title']}\nhttps://youtu.be/{e['yt']}");first=False
        sys.exit()
    if a=='made':
        import sendvideo as S
        tok=g('TELEGRAM_BOT_TOKEN') or g('ALERT_BOT_TOKEN');k=0
        for m,f in I:
            if os.path.exists(f):
                cap=f"🎬 {name} · {'Full video' if m['kind']=='long' else 'Short + Reel' if K.BY[c]['ig'].startswith('@') else 'Short'}\n{m['title']}";mid=send(S,tok,f,cap);k+=1
                if not mid:continue
                q=R+'/state/msg.json';M=json.load(open(q)) if os.path.exists(q) else {};M[m['key']]=dict(id=mid,cap=cap);json.dump(M,open(q,'w'),ensure_ascii=False,indent=0)
        for q in('voice_running','voice_done','rendering'):W[c][q]=[x for x in W[c].get(q,[]) if x!=n]
        W[c]['ready']=sorted(set(W[c].get('ready',[]))|{n});W[c]['failed']=[x for x in W[c].get('failed',[]) if x.get('n')!=n];save()
        if K.auto() and not K.paused(c):
            import check_video as V
            bad=next((r for m,f in I if os.path.exists(f) for r in [V.fault(f,m['kind'])] if r),'') or ('' if os.path.exists(I[0][1]) else 'Full video இல்ல')
            if not bad:
                last=max((p.get('at','') for p in W[c]['posted'].values()),default='');d=K.load();d['verdict'].setdefault(c,{})[str(n)]=dict(say='ok',at=NOW.isoformat(timespec='minutes'),by='auto')
                K.save(d);tell(f"🎬 <b>{name}</b>: Video {n} ரெடி. "+('Full video Private-ஆ போகும், link வரும். Short, Reel தானா போகும்.' if K.private(c) else 'அடுத்த நேரத்துக்கு தானா public ஆகும்.')+f"\n{I[0][0]['title']}\nதிருத்தம் இருந்தா நேரத்தோட எழுதுங்க.");print('in stock, goes out by itself',c,n);sys.exit()
            tell(f"⚠️ <b>{name}</b>: தானா public பண்ணல. காரணம்: {bad}. பாத்துட்டு முடிவு பண்ணுங்க.")
        tell(f"🎬 <b>{name}</b>: Video {n} ரெடி ({k} videos). பாத்துட்டு OK சொல்லுங்க.\nButton அழுத்தினா ஒரு நிமிஷத்துல பதில் வரும். ரொம்ப நேரம் கழிச்சு அழுத்தினா 40 நிமிஷம் வரைக்கும் ஆகலாம், ஒரு தடவை அழுத்தினா போதும்.",[('✅ OK, post பண்ணு',f'ok:{c}:{n}'),('🔁 திரும்ப பண்ணு',f'redo:{c}:{n}')]);print('in stock',c,n,k)
    if a=='post':
        test=sys.argv[5:]==['test'];t,q=slots(c,n);A='' if test else K.at(c,n);now_=A=='now'
        if A:   # the owner chose the time in the app
            t=NOW if now_ else D.datetime.fromisoformat(A).replace(tzinfo=IST);now_=now_ or t<NOW+D.timedelta(minutes=5);q=[t+D.timedelta(hours=1),t+D.timedelta(hours=4),t+D.timedelta(hours=7)] if now_ else [x for x in q if x>t] or [t+D.timedelta(hours=3)]
        o=dict(at=t.isoformat(timespec='minutes'),shorts=[])
        try:
            for m,f in I:
                if not os.path.exists(f):print('not there',f);continue
                if m['kind']=='long':pv=K.private(c) and not test;o['yt']=upload(c,m,f,None if test or pv else t,now_ and not pv);o['key']=m['key'];o.update(private=True) if pv else 0;continue
                p=next((x for y,x in zip(meta.cuts(c,n),I[1:]) if x[0]['key']==m['key']),None);cut=next(y for y in meta.cuts(c,n) if meta.key(y)==m['key']);m=meta.short(c,n,cut,o.get('yt',''));w=q.pop(0) if q else t+D.timedelta(hours=3)
                e=dict(at=w.isoformat(timespec='minutes'),key=m['key'],yt=upload(c,m,f,None if test else w));o['shorts'].append(e)
                if not test:open('/tmp/covers.txt','a').write(f"{c} {n} {f[:-4]}.jpg {e['yt']}\n")   # set once more later (tools/thumb.py): YouTube puts a scene of its own over the first cover
                if not test and K.BY[c].get('buffer')=='old':   # its Instagram sits in the older Buffer: a job of the private repository posts it
                    import shutil
                    d='/tmp/reel';os.makedirs(d,exist_ok=True);i=len(o['shorts']);shutil.copy(f,f'{d}/{i}.mp4');json.dump(dict(ig=K.BY[c]['ig'],text=m['reel'],at=w.isoformat()),open(f'{d}/{i}.json','w'));e['reel']='older-buffer'
                if not test and K.BY[c].get('buffer')=='new' and g('BUFFER_API_KEY'):
                    from pathlib import Path
                    import buffer_post as B
                    try:e['reel']=B.post_reel(K.BY[c]['ig'],Path(f),m['reel'],w)
                    except Exception as x:print('Reel:',why(x));W[c].setdefault('failed',[]).append(dict(n=n,stage='Instagram Reel',why=why(x)))
        except Exception as x:
            x=why(x);print('STOPPED',x);W[c].setdefault('failed',[]).append(dict(n=n,stage='YouTube upload',why=x));save();sys.exit(1)
        if test:tell(f"🧪 <b>{name}</b>: test upload சரியா போச்சு (private, யாருக்கும் தெரியாது).\n"+'\n'.join('https://youtu.be/'+x for x in [o.get('yt')]+[e['yt'] for e in o['shorts']] if x))
        else:
            W[c]['posted'][str(n)]=o;W[c]['ready']=[x for x in W[c]['ready'] if x!=n];save();z=lambda s:f"{D.datetime.fromisoformat(s):%d %b, %I:%M %p}"
            if o.get('private'):tell(f"🔒 <b>{name}</b> video {n}: Private-ல இருக்கு. பாத்துட்டு Public ஆக்குங்க:\nhttps://studio.youtube.com/video/{o['yt']}/edit\nதிருத்தம் இருந்தா இங்க எழுதுங்க."+''.join(f"\nShort + Reel தானா போகும்: {z(e['at'])}" for e in o['shorts']))
            else:tell(f"🕐 <b>{name}</b> video {n}: நேரம் வச்சாச்சு.\nFull video: {z(o['at'])}\nhttps://youtu.be/{o['yt']}"+''.join(f"\nShort{' + Reel' if e.get('reel') else ''}: {z(e['at'])}" for e in o['shorts']))
