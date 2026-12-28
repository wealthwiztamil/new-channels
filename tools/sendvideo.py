"""sendvideo.py <channel> <number> <file.mp4> [full|short]: the finished video to the older bot (videos only), and an OK / redo question to the alerts bot.
A bot may send 50 MB, so a longer video goes as a smaller copy."""
import json,os,subprocess,sys,tempfile,urllib.parse,urllib.request,uuid
import control as K,lint
API=os.environ.get('TG_API') or 'https://api.telegram.org';g=lambda k:os.environ.get(k,'').strip()
def small(f):
    if os.path.getsize(f)<48e6:return f
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True,check=True).stdout);o=os.path.join(tempfile.mkdtemp(),'small.mp4');r=int(min(900,44e6*8/d/1000-96));assert r>90,'too long for Telegram'
    subprocess.run(['ffmpeg','-y','-v','error','-i',f,'-vf','scale=-2:720' if r>450 else 'scale=-2:480','-c:v','libx264','-preset','veryfast','-b:v',f'{r}k','-maxrate',f'{int(r*1.3)}k','-bufsize',f'{r*2}k','-c:a','aac','-b:a','96k','-movflags','+faststart',o],check=True);return o
def send(token,f,cap):
    b=uuid.uuid4().hex;x={};th=b''
    try:   # size, length and a picture, so that Telegram shows more than an empty box
        w,h,s=subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height:format=duration','-of','csv=p=0',f],capture_output=True,text=True,check=True).stdout.replace('\n',',').split(',')[:3];x=dict(width=w,height=h,duration=int(float(s)))
        t=tempfile.mkdtemp()+'/t.jpg';subprocess.run(['ffmpeg','-y','-v','error','-ss',str(min(2,float(s)/3)),'-i',f,'-frames:v','1','-vf','scale=320:320:force_original_aspect_ratio=decrease',t],check=True);th=open(t,'rb').read()
    except Exception as e:print('no small picture',type(e).__name__)
    P=''.join(f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n' for k,v in dict(chat_id=g('TELEGRAM_CHAT_ID'),caption=cap[:1000],supports_streaming='true',**x).items())
    d=P.encode()+(f'--{b}\r\nContent-Disposition: form-data; name="thumbnail"; filename="t.jpg"\r\nContent-Type: image/jpeg\r\n\r\n'.encode()+th+b'\r\n' if th else b'')+f'--{b}\r\nContent-Disposition: form-data; name="video"; filename="video.mp4"\r\nContent-Type: video/mp4\r\n\r\n'.encode()+open(f,'rb').read()+f'\r\n--{b}--\r\n'.encode()
    return json.loads(urllib.request.urlopen(urllib.request.Request(f'{API}/bot{token}/sendVideo',d,{'Content-Type':'multipart/form-data; boundary='+b}),timeout=600).read())['result']['message_id']
def caption(token,mid,cap):
    urllib.request.urlopen(f'{API}/bot{token}/editMessageCaption',urllib.parse.urlencode(dict(chat_id=g('TELEGRAM_CHAT_ID'),message_id=mid,caption=cap[:1000])).encode(),timeout=60).read()
if __name__=='__main__':
    c,n,f=sys.argv[1:4];kind='Short' if sys.argv[4:]==['short'] else 'Full video';h,_=lint.parse(f'{K.R}/scripts/{c}/{int(n):03d}.txt');name=K.BY[c]['name']
    send(g('TELEGRAM_BOT_TOKEN'),small(f),f"{name} | {kind}\n{h.get('title','')}")
    q=dict(chat_id=g('TELEGRAM_CHAT_ID'),text=f"🎬 {name}: {kind} {int(n)} ரெடி. Videos bot-ல பாருங்க.\n{h.get('title','')}",reply_markup=json.dumps(dict(inline_keyboard=[[dict(text='✅ OK, post பண்ணு',callback_data=f'ok:{c}:{int(n)}'),dict(text='🔁 திரும்ப பண்ணு',callback_data=f'redo:{c}:{int(n)}')]])))
    urllib.request.urlopen(f"{API}/bot{g('ALERT_BOT_TOKEN')}/sendMessage",urllib.parse.urlencode(q).encode(),timeout=60).read();print('sent')
