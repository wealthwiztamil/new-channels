"""live.py: tells the owner on Telegram when a video or Reel is really public, with its links, and when it is not, why. Runs with the app every half hour; state/told.json remembers what was said."""
import datetime as D,html,json,os,urllib.parse,urllib.request
import control as K,pub,reels,english as EN
R=K.R;F=R+'/state/told.json';IST=D.timezone(D.timedelta(hours=5,minutes=30));NOW=D.datetime.now(IST);g=lambda k:os.environ.get(k,'').strip()
def tell(t):urllib.request.urlopen(f"https://api.telegram.org/bot{g('ALERT_BOT_TOKEN')}/sendMessage",urllib.parse.urlencode(dict(chat_id=g('TELEGRAM_CHAT_ID'),text=t[:4000],parse_mode='HTML')).encode(),timeout=60).read()
def ask_reels():
    """the older Buffer (Money Mastery, Zero Light) is read by a job of the private repository; its answer is there at the next look"""
    try:urllib.request.urlopen(urllib.request.Request('https://api.github.com/repos/wealthwiztamil/tamil-shorts/actions/workflows/kaggle-job.yml/dispatches',json.dumps(dict(ref='new-channels-voice',inputs=dict(job='reels'))).encode(),{'Authorization':'Bearer '+g('OLD_REPO_READ_TOKEN'),'Accept':'application/vnd.github+json','User-Agent':'live'}),timeout=60).read();print('Reel links asked')
    except Exception as e:print('Reel links not asked:',type(e).__name__)
at=lambda x:D.datetime.fromisoformat(x['at']);when=lambda x:f"{at(x):%d %b, %I:%M %p}-க்கு வரும்"
def main():
    T=json.load(open(F)) if os.path.exists(F) else {};W=json.load(open(R+'/state/work.json'));L=[]
    for c in K.CH:
        for n,p in W.get(c['id'],{}).get('posted',{}).items():
            L+=[(c,n,'Full video',p,p)]+[(c,n,'Short',x,p) for x in p.get('shorts',[])]
    due=[x for x in L if x[3].get('yt') and x[3].get('at') and at(x[3])<=NOW and x[3]['yt'] not in T and NOW-at(x[3])<D.timedelta(days=3)]
    if not due:return print('nothing new')
    ids=list({y for x in due for y in [x[4].get('yt'),x[3]['yt']] if y});P={v['id']:v for i in range(0,len(ids),50) for v in pub.yt('videos',part='snippet,status',id=','.join(ids[i:i+50]))['items'] if v['status']['privacyStatus']=='public'}
    A=reels.everything();G={r.get('id'):r.get('url') for a in A.values() for r in a if r.get('id')};N={(k,r['t'].strip()):r.get('url') for k,a in A.items() for r in a if r.get('t')};asked=False
    for c,n,kind,x,p in due:
        old=NOW-at(x);v=P.get(x['yt']);ig=c.get('ig','').startswith('@')
        name=lambda e,t='':G.get(e.get('reel')) or N.get((c['ig'].lstrip('@').lower(),t.replace('#Shorts','').strip())) if ig else ''
        link=name(x,v['snippet']['title'] if v else '') if kind=='Short' else ''
        if v and kind=='Short' and ig and x.get('reel') and not link and old<D.timedelta(minutes=80):   # give Instagram a little more time
            if x['reel']=='older-buffer' and not asked:ask_reels();asked=True
            continue
        if v:
            F_='https://youtu.be/'+p['yt'];full=F_ if p['yt'] in P or kind=='Full video' else f"Private-ல இருக்கு. Public ஆக்க: https://studio.youtube.com/video/{p['yt']}/edit" if p.get('private') else when(p) if at(p)>NOW else F_
            S=[x] if kind=='Short' else p.get('shorts',[])
            sh=[f"https://youtube.com/shorts/{e['yt']}" if e is x or at(e)<=NOW else when(e) for e in S];R_=[]
            for e in S if ig else []:R_+=[link if e is x and link else when(e) if at(e)>NOW else (name(e) or 'https://www.instagram.com/'+c['ig'].lstrip('@')+'/') if e.get('reel') else 'Reel போகல']
            row='\n\n▶️ Full video:\n'+full+''.join('\n\n📱 Shorts:\n'+y for y in sh)+(''.join('\n\n📸 Instagram:\n'+y for y in R_) if ig else '\n\n📸 Instagram: இந்த சேனலுக்கு இன்னும் இணைக்கல')
            M=json.load(open(R+'/state/msg.json')) if os.path.exists(R+'/state/msg.json') else {};q=M.get(x.get('key'))
            if q and g('TELEGRAM_BOT_TOKEN'):   # the links go right under the video itself, as with the older channel
                import sendvideo as S_
                try:S_.caption(g('TELEGRAM_BOT_TOKEN'),q['id'],q['cap']+row)
                except Exception as e:print('links not put under the video:',type(e).__name__)
            tell(f"✅ <b>{html.escape(c['name'])}</b>: {kind+(' + Reel' if link else '')} public ஆயிடுச்சு\n{html.escape(v['snippet']['title'])}{row}");T[x['yt']]=NOW.isoformat(timespec='minutes')
        elif x.get('private'):continue   # he publishes it himself
        elif old>D.timedelta(minutes=45):
            tell(f"🛑 <b>{html.escape(c['name'])}</b>: {kind} வரல\nநேரம்: {at(x):%d %b, %I:%M %p}\nகாரணம்: YouTube-ல இன்னும் private-ஆ இருக்கு, இல்ல நேரம் மாறியிருக்கு.\nசெய்ய வேண்டியது: YouTube Studio-ல Visibility பாருங்க: https://studio.youtube.com/video/{x['yt']}/edit");T[x['yt']]='late '+NOW.isoformat(timespec='minutes')
    json.dump(T,open(F,'w'),indent=0);print('told',len(T))
if __name__=='__main__':main()
