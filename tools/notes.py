"""notes.py <channel> <n>..: the one page note of a lesson as notes/<channel>-<nnn>.pdf, made from its script: what to remember, points, formulas, questions with answers"""
import sys,re,os,html,base64,glob
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,R+'/tools')
import lint
NAME=dict(fintech='Money Mastery Tamil',gtc='Galaxy Tech Corner');COL=dict(fintech=('#0b4a35','#f2b632'),gtc=('#2436a8','#ffb02e'));e=html.escape
def read(c,n):
    h,B=lint.parse(f'{R}/scripts/{c}/{n:03d}.txt');K=f'{c}/{n:03d}';F={}
    for l in open(R+'/plan/formula.txt',encoding='utf8'):
        p=[x.strip() for x in l.split('|')]
        if p[0]==K and len(p)>2:F[p[1]]=p[2]
    rows=[];pts=[];fo=[];qs=[];q=None;first=True
    for b in B:
        G=[]
        for x in b['lines']:
            if not x:continue
            v=x.get('vis') or '';s=(x['show'] or '').strip()
            if v.startswith('row:'):rows.append((s.split('|')+[''])[:2]+[re.sub(r'^(ஓகே|Summary)[^.]*\.\s*','',x['say'])]);continue
            if v.startswith('quiz:') and v!='quiz:?':q=[s,v[5:],''];qs.append(q);continue
            if v.startswith('calc:'):
                if q and not q[2]:q[2]=s;continue
                k=v[5:].strip()
                if k in F and F[k] not in [a for a,_ in fo]:fo.append((F[k],s))
                continue
            if q and v=='tick':
                if ':' in s and not q[2]:q[2]=s
                q=None;continue
            if q is None and v.startswith('list') and not first and s:G.append(s)
        if len(G)==1 and pts and pts[-1][0]=='':pts[-1][1].append(G[0])
        elif len(G)==1:pts.append(('',G))
        elif G:pts.append((re.sub(r'^\d+\s*','',(b.get('head') or b.get('name') or b.get('title') or '').split('|')[0].strip(' []')),G))
        first=False
    return h,rows,pts,fo,qs
def page(c,n):
    h,rows,pts,fo,qs=read(c,n);a,b=COL[c];lg=f'{R}/dash/logos/{c}.jpg';lg='data:image/jpeg;base64,'+base64.b64encode(open(lg,'rb').read()).decode() if os.path.exists(lg) else ''
    T=re.split(r'\s*\|\s*',h['title'])[0];o=[]
    if rows:o.append('<section class=w><h2>ஞாபகம் வச்சுக்க</h2><table>'+''.join(f'<tr><th>{e(x[0])}<td class=k>{e(x[1])}<td>{e(x[2])}' for x in rows)+'</table></section>')
    if pts:o.append('<section><h2>முக்கியமான Points</h2>'+''.join(f'<div class=g>{f"<b>{e(t)}</b>" if t else ""}<ul>'+''.join(f'<li>{e(s)}' for s in G)+'</ul></div>' for t,G in pts)+'</section>')
    if fo:o.append('<section><h2>Formula</h2>'+''.join(f'<div class=f><b>{e(x)}</b><span>{e(y)}</span></div>' for x,y in fo)+'</section>')
    if qs:o.append('<section><h2>Questions</h2><ol>'+''.join(f'<li>{e(x[0])}' for x in qs)+'</ol><p class=an><b>Answers:</b> '+' &nbsp; '.join(f'{i+1}) {e(x[1])}' for i,x in enumerate(qs))+'</p></section>')
    foot='Education only. Investment advice இல்ல.' if c=='fintech' else 'https://galaxytechcorner.com'
    return f'''<!doctype html><meta charset=utf-8><style>@font-face{{font-family:A;src:url(data:font/ttf;base64,{FONT}) ;font-weight:100 800}}
*{{box-sizing:border-box}}body{{margin:0;width:794px;height:1123px;font:14.5px/1.42 A,sans-serif;color:#18202e;display:flex;flex-direction:column;overflow:hidden}}
header{{background:{a};color:#fff;padding:22px 40px;display:flex;gap:18px;align-items:center}}header img{{width:70px;height:70px;border-radius:50%;border:3px solid {b}}}header h1{{font-size:25px;line-height:1.25;margin:0}}header p{{margin:2px 0 0;color:{b};font-weight:700}}
main{{flex:1;padding:16px 40px 0;overflow:hidden}}main .c{{column-count:2;column-gap:30px}}main{{font-size:14.5px}}h2{{font-size:1.18em;color:{a};margin:0 0 6px;padding-left:10px;border-left:5px solid {b}}}section{{margin:0 0 14px}}h2,li,.f,tr{{break-inside:avoid}}h2{{break-after:avoid}}
table{{width:100%;border-collapse:collapse}}th,td{{border:1px solid #d5dae3;padding:6px 10px;text-align:left;vertical-align:top}}th{{color:{a};width:19%}}.k{{font-weight:700;width:25%}}
ul{{margin:0;padding:0 0 0 1.2em}}.g{{margin:0 0 .5em;padding:0 0 .4em;border-bottom:1px dashed #d5dae3}}.g>b{{color:{a}}}ol{{margin:0;padding-left:22px}}li{{margin:2px 0}}.f{{background:#f3f6fb;border-radius:8px;padding:6px 12px;margin:0 0 6px}}.f b,.f span{{display:block}}.f span{{color:#4a5568}}.an{{background:#fff7dd;border-radius:8px;padding:6px 12px;margin:8px 0 0}}
footer{{padding:10px 40px 16px;display:flex;justify-content:space-between;color:#4a5568;font-size:13px}}</style>
<header><img src="{lg}"><div><h1>{e(T)}</h1><p>{NAME[c]} · 1 Page Notes</p></div></header><main><div>{o[0] if rows else ''}</div><div class=c>{''.join(o[1:] if rows else o)}</div></main><footer><span>{foot}</span><span>YouTube: {NAME[c]}</span></footer>'''
if __name__=='__main__':
    c=sys.argv[1]
    if c not in NAME:sys.exit('no notes for this channel')
    fp=next(p for p in(R+'/../v3/AnekTamil-Variable.ttf','/home/claude/v3/AnekTamil-Variable.ttf') if os.path.exists(p));FONT=base64.b64encode(open(fp,'rb').read()).decode()
    from playwright.sync_api import sync_playwright
    os.makedirs(R+'/notes',exist_ok=True)
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport=dict(width=794,height=1123))
        for n in map(int,sys.argv[2:]):
            g.set_content(page(c,n));g.evaluate('document.fonts.ready')
            # one page: when it is too long, the last points of the longest groups go, the letters stay large
            g.evaluate('''()=>{const m=document.querySelector('main'),bad=()=>m.scrollHeight>m.clientHeight+1||m.scrollWidth>m.clientWidth+1;for(let z=20;z>=14.5;z-=.5){m.style.fontSize=z+'px';if(!bad())break}}''')
            cut=g.evaluate('''()=>{const m=document.querySelector('main');let n=0;const over=()=>m.scrollHeight>m.clientHeight+1||m.scrollWidth>m.clientWidth+1;while(over()&&n<60){const u=[...document.querySelectorAll('ul')].sort((a,b)=>b.children.length-a.children.length)[0],f=[...document.querySelectorAll('.f')];if(u&&u.children.length>2)u.lastElementChild.remove();else if(f.length>4)f.pop().remove();else if(u){[...document.querySelectorAll('.g')].pop().remove()}else break;n++}return [n,over()]}''')
            f=f'{R}/notes/{c}-{n:03d}.pdf';g.pdf(path=f,width='794px',height='1123px',print_background=True);print(f,os.path.getsize(f)//1024,'KB, left out',cut)
        b.close()
