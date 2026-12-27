"""check_keys.py: which GitHub Secrets are in place and whether each YouTube key works. Never prints a secret."""
import json,os,urllib.parse,urllib.request,urllib.error
g=lambda k:os.environ.get(k,'').strip()
i,s=g('YT_CLIENT_ID'),g('YT_CLIENT_SECRET')
print('YT_CLIENT_ID:','missing' if not i else 'ok' if i.endswith('.apps.googleusercontent.com') else 'present, but not a client ID')
print('YT_CLIENT_SECRET:','missing' if not s else 'ok' if s.startswith('GOCSPX-') else 'present, unusual shape')
for c in('FINTECH','VAZHI','WALLET','NATTU','GTC','MONEY','KALAM','NANBAN'):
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
for c in('FINTECH','VAZHI','WALLET','NATTU','GTC','MONEY','KALAM'):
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
for k in('BUFFER_API_KEY','BUFFER_API_KEY_GTC'):
    t=g(k)
    if not t:print(k+': missing');continue
    def gql(q,**v):
        r=urllib.request.Request('https://api.buffer.com',json.dumps(dict(query=q,variables=v)).encode(),{'Authorization':'Bearer '+t,'Content-Type':'application/json','User-Agent':'new-channels'});d=json.load(urllib.request.urlopen(r,timeout=30))
        if d.get('errors'):raise ValueError(str(d['errors'][0].get('message'))[:120])
        return d['data']
    try:
        n=[f"{c['service']} @{c['name']}" for o in gql('{ account { organizations { id } } }')['account']['organizations'] for c in gql('query($o: OrganizationId!) { channels(input: {organizationId: $o}) { id name service } }',o=o['id'])['channels']]
        print(k+': works,',', '.join(n) or 'no account connected yet')
    except urllib.error.HTTPError as e:print(f'{k}: refused (HTTP {e.code})')
    except ValueError as e:print(f'{k}: refused ({e})')

for k in('ALERT_BOT_TOKEN','TELEGRAM_BOT_TOKEN'):
    t=g(k)
    if not t:print(k+': missing');continue
    try:
        json.load(urllib.request.urlopen(f'https://api.telegram.org/bot{t}/getMe',timeout=30));r='works'
        if g('TELEGRAM_CHAT_ID'):
            try:json.load(urllib.request.urlopen(f'https://api.telegram.org/bot{t}/getChat?'+urllib.parse.urlencode(dict(chat_id=g('TELEGRAM_CHAT_ID'))),timeout=30));r+=', and may write to the owner'
            except urllib.error.HTTPError:r+=', but Start was not pressed in this bot (or the chat ID is wrong)'
        print(f'{k}: {r}')
    except urllib.error.HTTPError as e:print(f'{k}: refused (HTTP {e.code})')
    except Exception:print(f'{k}: not a token')
if g('ALERT_BOT_TOKEN') and g('ALERT_BOT_TOKEN')==g('TELEGRAM_BOT_TOKEN'):print('ALERT_BOT_TOKEN and TELEGRAM_BOT_TOKEN are the same bot')
for k in('TELEGRAM_CHAT_ID','DASH_PASSWORD','YT_API_KEY','OLD_REPO_READ_TOKEN'):print(k+':','present' if g(k) else 'missing')
