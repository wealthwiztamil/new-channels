"""upload.py <channel> <file.mp4> <title>: uploads one video, always PRIVATE, and prints the channel it landed on.
Needs YT_CLIENT_ID, YT_CLIENT_SECRET and YT_REFRESH (that channel's key). No key is ever printed."""
import json,os,sys,urllib.error,urllib.parse,urllib.request
NAME=dict(fintech='Money Mastery Tamil',gtc='Galaxy Tech Corner',wallet='Wallet & Wall Street',vazhi='வழித்தோன்றல்',nattu='Nattu Boltu',kalam='காலத்தைத் தாண்டி')
def token():
    d=urllib.parse.urlencode(dict(client_id=os.environ['YT_CLIENT_ID'].strip(),client_secret=os.environ['YT_CLIENT_SECRET'].strip(),refresh_token=os.environ['YT_REFRESH'].strip(),grant_type='refresh_token')).encode()
    return json.load(urllib.request.urlopen('https://oauth2.googleapis.com/token',d,timeout=30))['access_token']
def upload(path,title,desc='',tags=(),lang='ta'):
    t=token();size=os.path.getsize(path)
    b=dict(snippet=dict(title=title[:100],description=desc[:4900],tags=list(tags),categoryId='27',defaultLanguage=lang),status=dict(privacyStatus='private',selfDeclaredMadeForKids=False,containsSyntheticMedia=True))
    r=urllib.request.Request('https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status',json.dumps(b).encode(),{'Authorization':'Bearer '+t,'Content-Type':'application/json; charset=UTF-8','X-Upload-Content-Length':str(size),'X-Upload-Content-Type':'video/mp4'})
    u=urllib.request.urlopen(r,timeout=60).headers['Location']
    return json.load(urllib.request.urlopen(urllib.request.Request(u,open(path,'rb').read(),{'Content-Type':'video/mp4','Authorization':'Bearer '+t},method='PUT'),timeout=600))
if __name__=='__main__':
    c,f,title=sys.argv[1:4]
    try:v=upload(f,title,lang='en' if c=='wallet' else 'ta')
    except urllib.error.HTTPError as e:
        try:m=json.load(e)['error'];m=m if isinstance(m,str) else m.get('message','')+' '+','.join(x.get('reason','') for x in m.get('errors',[]))
        except Exception:m='?'
        sys.exit(f'{c}: refused, HTTP {e.code} {m[:200]}')
    s=v['snippet'];print(f"RESULT {c}: expected '{NAME[c]}', landed on '{s.get('channelTitle')}' ({s.get('channelId')}), {v['status']['privacyStatus']}, {v['status'].get('uploadStatus')}, id {v['id']}")
