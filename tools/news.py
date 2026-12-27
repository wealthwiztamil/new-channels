"""news.py: good news and quick news on Telegram, once each: a channel reached 100, 500, 1,000... subscribers; a video of a watched competitor runs hot. Reads /tmp/facts.json from dash.py."""
import html,json,os
import live
F=live.F;N=json.load(open('/tmp/facts.json'));T=json.load(open(F)) if os.path.exists(F) else {};first='news' not in T;S=[50,100,250,500,1000,2500,5000,10000,25000,50000,100000];at=live.NOW.isoformat(timespec='minutes');k=0
for i,n,s in N['subs']:
    for m in S:
        if s>=m and f'sub:{i}:{m}' not in T:
            T[f'sub:{i}:{m}']=at
            if not first and s<m*1.5:live.tell(f'🎉 <b>{html.escape(n)}</b>: {m:,} subscribers தொட்டாச்சு! வாழ்த்துக்கள்.')
for h,v,t,d in N['hot']:
    if 'hot:'+v not in T and k<3:
        k+=1;T['hot:'+v]=at;live.tell(f'🔥 <b>{html.escape(h)}</b> சேனல்ல இந்த video வேகமா ஓடுது: ஒரு நாளைக்கு {d:,} views\n{html.escape(t)}\nhttps://youtu.be/{v}\n\nஇதே topic-ஐ நம்ம style-ல பண்ணலாமா? App-ல Idea box-ல எழுதுங்க.')
T['news']=at;json.dump(T,open(F,'w'),indent=0);print('news',k)
