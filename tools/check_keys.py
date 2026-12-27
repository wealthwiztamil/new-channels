"""check_keys.py: which GitHub Secrets are in place and whether each YouTube key works. Never prints a secret."""
import json,os,urllib.parse,urllib.request,urllib.error
g=lambda k:os.environ.get(k,'').strip()
i,s=g('YT_CLIENT_ID'),g('YT_CLIENT_SECRET')
print('YT_CLIENT_ID:','missing' if not i else 'ok' if i.endswith('.apps.googleusercontent.com') else 'present, but not a client ID')
print('YT_CLIENT_SECRET:','missing' if not s else 'ok' if s.startswith('GOCSPX-') else 'present, unusual shape')
for c in('FINTECH','VAZHI','WALLET','NATTU','GTC'):
    r=g('YT_REFRESH_'+c)
    if not r:print(f'YT_REFRESH_{c}: missing');continue
    d=urllib.parse.urlencode(dict(client_id=i,client_secret=s,refresh_token=r,grant_type='refresh_token')).encode()
    try:
        q=json.load(urllib.request.urlopen('https://oauth2.googleapis.com/token',d,timeout=30))
        print(f'YT_REFRESH_{c}:','works' if 'youtube.upload' in q.get('scope','') else 'works, but without the upload permission','(expires in 7 days: project is in Testing)' if q.get('refresh_token_expires_in') else '')
    except urllib.error.HTTPError as e:
        try:m=json.load(e).get('error','?')
        except Exception:m='?'
        print(f'YT_REFRESH_{c}: refused ({m})')
for c in('FINTECH','VAZHI','WALLET','NATTU','GTC'):
    t=g('IG_TOKEN_'+c)
    if not t:print(f'IG_TOKEN_{c}: missing');continue
    try:
        q=json.load(urllib.request.urlopen('https://graph.instagram.com/v23.0/me?'+urllib.parse.urlencode(dict(fields='username,account_type',access_token=t)),timeout=30))
        try:p=json.load(urllib.request.urlopen(f"https://graph.instagram.com/v23.0/{q.get('user_id') or q['id']}/content_publishing_limit?"+urllib.parse.urlencode(dict(access_token=t)),timeout=30));may='may publish'
        except urllib.error.HTTPError:may='but no permission to publish'
        print(f"IG_TOKEN_{c}: works, @{q.get('username')} ({q.get('account_type')}), {may}")
    except urllib.error.HTTPError as e:
        try:m=json.load(e)['error'].get('code','?')
        except Exception:m='?'
        print(f'IG_TOKEN_{c}: refused (code {m})')
