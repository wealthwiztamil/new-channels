"""thumb.py <channel> <n>: sets the thumbnail of a posted video again (after the channel's phone is verified)."""
import json,os,sys,urllib.request,urllib.error
import control as K,upload as U
c,n=sys.argv[1],int(sys.argv[2]);v=sys.argv[4] if len(sys.argv)>4 else json.load(open(K.R+'/state/work.json'))[c]['posted'][str(n)]['yt'];os.environ['YT_REFRESH']=os.environ['K_'+c]
f=sys.argv[3];r=urllib.request.Request('https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId='+v,open(f,'rb').read(),{'Content-Type':'image/jpeg','Authorization':'Bearer '+U.token()})
try:urllib.request.urlopen(r,timeout=120).read();print('thumbnail set')
except urllib.error.HTTPError as e:
    try:m=json.load(e)['error'];print('refused',e.code,m.get('message','')[:200])
    except Exception:print('refused',e.code)
    sys.exit(1)
