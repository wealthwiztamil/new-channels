"""notespage.py: the public page with the one page notes, only of videos that are public already. It asks people to subscribe; the download never depends on it (YouTube forbids a gift for a subscription)."""
import html,json,os,re,shutil
import lint
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));NAME=dict(fintech='Money Mastery Tamil',gtc='Galaxy Tech Corner')
def build(O):
    W=json.load(open(R+'/state/work.json'));C={c['id']:c for c in json.load(open(R+'/plan/channels.json'))};o=[];os.makedirs(O+'/notes',exist_ok=True);e=html.escape
    for c in NAME:
        P=W.get(c,{}).get('posted',{});L=[]
        for n in sorted(map(int,P),reverse=True):
            p=P[str(n)];k=f'{c}-{n:03d}';f=f'{R}/notes/{k}.pdf'
            if not os.path.exists(f) or not isinstance(p,dict) or not p.get('yt'):continue
            shutil.copy(f,f'{O}/notes/{k}.pdf');t=re.split(r'\s*\|\s*',lint.parse(f'{R}/scripts/{c}/{n:03d}.txt')[0]['title'])[0]
            L.append(f'<li id="{k}"><h3>{e(t)}</h3><a class=d href="{k}.pdf" download>PDF Download</a><a href="https://youtu.be/{e(p["yt"])}">Video பாக்க</a></li>')
        ig=C[c].get('ig','');o.append(f'<section class={c}><header><img src="../logos/{c}.jpg" alt=""><div><h2>{NAME[c]}</h2><a class=s href="https://www.youtube.com/channel/{C[c]["yt"]}?sub_confirmation=1">Subscribe</a>'+(f'<a class=s2 href="https://www.instagram.com/{e(ig[1:])}/">Instagram</a>' if ig[:1]=='@' else '')+'</div></header><ul>'+(''.join(L) or '<li>Notes சீக்கிரம் வரும்.</li>')+'</ul></section>')
    open(O+'/notes/index.html','w',encoding='utf8').write('''<!doctype html><html lang=ta><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>1 Page Notes</title><style>
*{box-sizing:border-box}body{margin:0;font:17px/1.5 "Anek Tamil","Noto Sans Tamil",system-ui,sans-serif;background:#f4f6fa;color:#18202e}main{max-width:720px;margin:auto;padding:20px 16px 60px}h1{font-size:26px;margin:8px 0}section{--a:#0b4a35;background:#fff;border-radius:16px;margin:20px 0;overflow:hidden;box-shadow:0 2px 12px rgba(20,30,60,.08)}section.gtc{--a:#2436a8}
header{background:var(--a);color:#fff;display:flex;gap:14px;align-items:center;padding:16px}header img{width:60px;height:60px;border-radius:50%}h2{margin:0 0 8px;font-size:20px}h3{margin:0 0 10px;font-size:17px;line-height:1.4}ul{list-style:none;margin:0;padding:4px 16px}li{padding:16px 0;border-bottom:1px solid #e4e8f0}li:last-child{border:0}li:target{background:#fff7dd;margin:0 -16px;padding:16px}
a{display:inline-block;color:var(--a);font-weight:600;padding:10px 4px}a.d,a.s{background:var(--a);color:#fff;border-radius:10px;padding:10px 16px;text-decoration:none;margin-right:12px}a.s{background:#e21b1b}a.s2{color:#fff}</style><main><h1>1 Page Notes</h1><p>Video-ல பாத்ததை ஒரே page-ல ஞாபகம் வச்சுக்கோங்க. பிடிச்சிருந்தா channel-ஐ subscribe பண்ணிக்கோங்க.</p>'''+''.join(o)+'''<p>Education மட்டும். Investment advice இல்ல.</p></main></html>''')
