"""live.py: tells the owner on Telegram when a video or Reel is really public, with its links, and when it is not, why. Runs with the app every half hour; state/told.json remembers what was said."""
import datetime as D,html,json,os,urllib.parse,urllib.request
import control as K,pub,reels,english as EN
R=K.R;F=R+'/state/told.json';IST=D.timezone(D.timedelta(hours=5,minutes=30));NOW=D.datetime.now(IST);g=lambda k:os.environ.get(k,'').strip()
def tell(t):urllib.request.urlopen(f"https://api.telegram.org/bot{g('ALERT_BOT_TOKEN')}/sendMessage",urllib.parse.urlencode(dict(chat_id=g('TELEGRAM_CHAT_ID'),text=t[:4000],parse_mode='HTML')).encode(),timeout=60).read()
def main():
    T=json.load(open(F)) if os.path.exists(F) else {};W=json.load(open(R+'/state/work.json'));L=[]
    for c in K.CH:
        for n,p in W.get(c['id'],{}).get('posted',{}).items():
            L+=[(c,n,'Full video',p)]+[(c,n,'Short',x) for x in p.get('shorts',[])]
    due=[x for x in L if x[3].get('yt') and x[3].get('at') and D.datetime.fromisoformat(x[3]['at'])<=NOW and x[3]['yt'] not in T and NOW-D.datetime.fromisoformat(x[3]['at'])<D.timedelta(days=3)]
    if not due:return print('nothing new')
    P={v['id']:v for i in range(0,len(due),50) for v in pub.yt('videos',part='snippet,status',id=','.join(x[3]['yt'] for x in due[i:i+50]))['items'] if v['status']['privacyStatus']=='public'}
    G={r.get('id'):r.get('url') for A in reels.everything().values() for r in A if r.get('id')}
    for c,n,kind,x in due:
        old=NOW-D.datetime.fromisoformat(x['at']);v=P.get(x['yt']);ig=c.get('ig','').startswith('@') and kind=='Short';link=G.get(x.get('reel')) if ig else ''
        if v and ig and x.get('reel') and x['reel']!='older-buffer' and not link and old<D.timedelta(minutes=50):continue   # give Instagram a little more time
        if v:
            i='' if not kind=='Short' else '\n📸 இந்த சேனலுக்கு Instagram இல்ல' if not ig else f'\n📸 Instagram: {link}' if link else '\n📸 Instagram: Reel '+c['ig']+'-க்கு அனுப்பியாச்சு' if x.get('reel')=='older-buffer' else '\n📸 Instagram Reel வரல. காரணம்: '+('Buffer இன்னும் post பண்ணல, Buffer-ல பாருங்க' if x.get('reel') else 'இந்த Reel Buffer-க்கு போகல')
            M=json.load(open(R+'/state/msg.json')) if os.path.exists(R+'/state/msg.json') else {};q=M.get(x.get('key'))
            if q and g('TELEGRAM_BOT_TOKEN'):   # the links go right under the video itself, as with the older channel
                import sendvideo as S
                try:S.caption(g('TELEGRAM_BOT_TOKEN'),q['id'],q['cap']+f"\n✅ YouTube: https://youtu.be/{x['yt']}"+(f"\n✅ Instagram: {link}" if link else i.replace('📸','ℹ️') if i and ig else ''))
                except Exception as e:print('links not put under the video:',type(e).__name__)
            tell(f"✅ <b>{html.escape(c['name'])}</b>: {kind} public ஆயிடுச்சு\n{html.escape(v['snippet']['title'])}\n\n▶️ YouTube: https://youtu.be/{x['yt']}{i}");T[x['yt']]=NOW.isoformat(timespec='minutes')
        elif x.get('private'):continue   # he publishes it himself
        elif old>D.timedelta(minutes=45):
            tell(f"🛑 <b>{html.escape(c['name'])}</b>: {kind} வரல\nநேரம்: {D.datetime.fromisoformat(x['at']):%d %b, %I:%M %p}\nகாரணம்: YouTube-ல இன்னும் private-ஆ இருக்கு, இல்ல நேரம் மாறியிருக்கு.\nசெய்ய வேண்டியது: YouTube Studio-ல Visibility பாருங்க: https://studio.youtube.com/video/{x['yt']}/edit");T[x['yt']]='late '+NOW.isoformat(timespec='minutes')
    json.dump(T,open(F,'w'),indent=0);print('told',len(T))
if __name__=='__main__':main()
