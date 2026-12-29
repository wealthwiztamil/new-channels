"""picture.py <out.jpg> <what to draw>: one 16:9 picture from FLUX.2 on Cloudflare Workers AI (free daily allowance). No words in the picture: v3/thumb.py writes them, so the Tamil is always right.
Secrets: CF_ACCOUNT_ID, CF_API_TOKEN (permission Workers AI only)."""
import base64,json,os,sys,urllib.request,urllib.error,uuid
def draw(out,what,model='@cf/black-forest-labs/flux-2-klein-9b'):
    a,t=os.environ.get('CF_ACCOUNT_ID','').strip(),os.environ.get('CF_API_TOKEN','').strip()
    if not(a and t):sys.exit('CF_ACCOUNT_ID or CF_API_TOKEN is not in Secrets')
    b=uuid.uuid4().hex;F=dict(prompt=what+' Main subject on the right side, plain dark space on the left. Photorealistic, dramatic light, strong emotion. No text, no letters, no logos.',width='1280',height='720')
    d=''.join(f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n' for k,v in F.items())+f'--{b}--\r\n'
    try:r=json.load(urllib.request.urlopen(urllib.request.Request(f'https://api.cloudflare.com/client/v4/accounts/{a}/ai/run/{model}',d.encode(),{'Authorization':'Bearer '+t,'Content-Type':'multipart/form-data; boundary='+b}),timeout=180))
    except urllib.error.HTTPError as e:sys.exit(f'Cloudflare refused: {e.code} '+e.read().decode()[:300].replace(a,'...'))
    open(out,'wb').write(base64.b64decode(r['result']['image']));print('drawn',out,os.path.getsize(out))
if __name__=='__main__':
    if sys.argv[1]!='list':draw(sys.argv[1],sys.argv[2]);sys.exit()
    R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for l in open(R+'/plan/thumbpics.txt',encoding='utf8'):
        if '|' not in l or l[0]=='#':continue
        k,w=[x.strip() for x in l.split('|',1)];o=f'{R}/art/thumb/{k}.jpg'
        if os.path.exists(o):continue
        try:draw(o,w+'.')
        except SystemExit as e:print(k,e)
