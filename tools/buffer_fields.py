"""buffer_fields.py: which numbers Buffer's API offers (names of fields only)."""
import json,os,urllib.request
q='{ __schema { types { name fields { name type { name ofType { name } } } } queryType { fields { name } } } }'
d=json.load(urllib.request.urlopen(urllib.request.Request('https://api.buffer.com',json.dumps(dict(query=q)).encode(),{'Authorization':'Bearer '+os.environ['BUFFER_API_KEY'].strip(),'Content-Type':'application/json','User-Agent':'new-channels'}),timeout=60))
s=(d.get('data') or {}).get('__schema');print('FIELDS none:',str(d)[:200]) if not s else None
if s:
    print('FIELDS queries',[f['name'] for f in s['queryType']['fields']])
    for t in s['types']:
        if t['name'] in('Channel','Post','InstagramMetadata') or any(k in t['name'].lower() for k in('metric','follower','insight','analytic','statist')):print('FIELDS',t['name'],[f['name'] for f in t['fields'] or []])
