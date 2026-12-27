"""view.py <folder> [stock folder]: small copies of the videos that wait, so that the owner can watch them inside his app. Each file is encrypted with the app's key
(DASH_PASSWORD) and nothing else is ever put here. Kept: every waiting video of the new channels and the next 21 of the older one (only read there)."""
import base64,glob,hashlib,json,os,re,subprocess,sys,tempfile,urllib.request
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));D=sys.argv[1];g=lambda k:os.environ.get(k,'').strip()
key=hashlib.pbkdf2_hmac('sha256',g('DASH_PASSWORD').encode(),base64.b64decode(open(R+'/state/salt').read()),600000,32);T=tempfile.mkdtemp()
def put(f,n):
    o=T+'/s.mp4';subprocess.run(['ffmpeg','-y','-v','error','-i',f,'-vf',"scale='if(gt(iw,ih),854,480)':-2",'-r','25','-c:v','libx264','-preset','veryfast','-crf','31','-pix_fmt','yuv420p','-c:a','aac','-b:a','64k','-movflags','+faststart',o],check=True)
    iv=os.urandom(12);open(f'{D}/{n}.enc','wb').write(iv+AESGCM(key).encrypt(iv,open(o,'rb').read(),n.encode()));print(n,os.path.getsize(o)//1000,'kB')
def api(u,raw=False):
    class N(urllib.request.HTTPRedirectHandler):   # the file lies elsewhere; our key must not travel there
        def redirect_request(s,q,f,c,m,h,n):return urllib.request.Request(n)
    r=urllib.request.build_opener(N).open(urllib.request.Request(u if u[0]=='h' else 'https://api.github.com/repos/wealthwiztamil/tamil-shorts/'+u,headers={'Authorization':'Bearer '+g('OLD_REPO_READ_TOKEN'),'Accept':'application/octet-stream' if raw else 'application/vnd.github+json','User-Agent':'view'}),timeout=300);return r.read() if raw else json.load(r)
W=json.load(open(R+'/state/work.json'));want=set()
for c,w in W.items():
    for n in w.get('ready',[]):want|={x for x in [os.path.basename(f)[:-4] for f in glob.glob(f'{D}/{c}_*.enc')+(glob.glob(f'{sys.argv[2]}/{c}_*.mp4') if sys.argv[2:] else [])] if int(re.findall(r'\d+',x)[0])==n}
try:
    s=json.loads(base64.b64decode(api('contents/data/year/state.json')['content']));L=sorted(int(x) for x in s['ready'])[:21];A={a['name']:a['url'] for a in api('releases/tags/queue')['assets']}
    for n in L:
        k=f'old_{n}';want.add(k)
        if not os.path.exists(f'{D}/{k}.enc') and f'e{n:04d}.mp4' in A:open(T+'/i.mp4','wb').write(api(A[f'e{n:04d}.mp4'],True));put(T+'/i.mp4',k)
except Exception as e:print('older channel not read:',type(e).__name__,getattr(e,'code',''));want|={os.path.basename(f)[:-4] for f in glob.glob(D+'/old_*.enc')}
if sys.argv[2:]:
    for f in glob.glob(sys.argv[2]+'/*.mp4'):
        k=os.path.basename(f)[:-4]
        if k in want:put(f,k)
for f in glob.glob(D+'/*.enc'):
    if os.path.basename(f)[:-4] not in want:os.remove(f)
print(len(want),'to watch')
