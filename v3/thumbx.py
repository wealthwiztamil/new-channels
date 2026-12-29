"""thumbx.py <spec.json> <key> <out.jpg>: thumbnails drawn as a page (owner, 29 Dec: colourful, content inside, each channel its own style, never one model for all).
Styles: money (news of the market: brush, plates, candles, arrow, cut face), money2 (three cards, face in the middle), neon (phone with a chat), dollar (bright yellow, sticker, receipt), leaf (gold frame, arch, centre), lab (blueprint with question marks), case (whole picture, centre, file stamp).
spec: {key:{style,l:[lines],pill,badge,cut,bg,...}}. Bottom right 190x80 stays free for the length."""
import base64,html,json,math,os,random,sys
H=os.path.dirname(os.path.abspath(__file__))
M=[False]   # True: the arrangement is mirrored, picture left and words right
mx=lambda x,w:1280-x-w if M[0] else x
mr=lambda r:-r if M[0] else r
def uri(f):
    f=f if f.startswith('/') else f'{H}/{f}';m={'png':'image/png','jpg':'image/jpeg','webp':'image/webp','ttf':'font/ttf','woff2':'font/woff2'}[f.rsplit('.',1)[1]];return f'data:{m};base64,'+base64.b64encode(open(f,'rb').read()).decode()
def anton():return next(p for p in(H+'/Anton-Regular.ttf','/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf') if os.path.exists(p))
def ic(n,x,y,s,r=0,o=1):return f'<img src="{uri(f"ic/{n}.webp")}" style="left:{x}px;top:{y}px;width:{s}px;transform:rotate({r}deg);opacity:{o};filter:drop-shadow(0 6px 8px #0009)">'
def t(x,y,w,h,s,fill='#fff',st='#000',sw=14,rot=0,skew=0,al='left',ff='K',sh='0 8px 0 #0008',ls=0,cls=''):
    """one line: as large as the box w x h allows; fill = colour or gradient"""
    x=mx(x,w);rot=mr(rot)
    g=f'background:{fill};-webkit-background-clip:text;color:transparent' if 'gradient' in fill else f'color:{fill}';s=html.escape(s)
    return f'<div class="b {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg) skewX({skew}deg);justify-content:{dict(left="flex-start",center="center",right="flex-end")[al]}"><span class="f" data-w="{w}" data-h="{h}" style="font-family:{ff};letter-spacing:{ls}px"><i style="-webkit-text-stroke:{sw}px {st};color:{st};text-shadow:{sh}">{s}</i><em style="{g}">{s}</em></span></div>'
def box(x,y,w,h,bg,rot=0,r=14,ex=''):x=mx(x,w);rot=mr(rot);return f'<div style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{bg};transform:rotate({rot}deg);border-radius:{r}px;{ex}"></div>'
def rough(x,y,w,h,c,rot=0,seed=1,j=11):
    """a torn brush strip"""
    x=mx(x,w);rot=mr(rot);R=random.Random(seed);P=[(i*w/18,R.uniform(0,j)) for i in range(19)]+[(w+R.uniform(-4,j*1.6),h*k/5) for k in range(1,5)]+[(w-i*w/18,h-R.uniform(0,j)) for i in range(19)]+[(R.uniform(-j*1.6,4),h-h*k/5) for k in range(1,5)]
    return f'<svg style="left:{x}px;top:{y}px;transform:rotate({rot}deg);filter:drop-shadow(0 8px 6px #0009)" width="{w}" height="{h}" overflow="visible"><polygon points="{" ".join(f"{a:.0f},{b:.0f}" for a,b in P)}" fill="{c}"/></svg>'
def cut(n,x,y,h,rim='#fff',glow='#0000',w=6,flip=False,br=1.06):
    d=' '.join(f'drop-shadow({a}px {b}px 0 {rim})' for a,b in((w,0),(-w,0),(0,w),(0,-w))) if w else ''
    n=n if n.startswith('/') or n.endswith('.png') else f'cut/{n}.png'
    return f'<img src="{uri(n)}" style="{"right" if M[0] else "left"}:{x}px;top:{y}px;height:{h}px;{"transform:scaleX(-1);" if flip else ""}filter:brightness({br}) contrast(1.1) saturate(1.2) {d} drop-shadow(0 0 26px {glow})">'
def pic(f,ex='',fl=''):return f'<img src="{uri(f)}" style="left:0;top:0;width:1280px;height:720px;object-fit:cover;filter:{fl or "none"};{ex}">'
def arrow(P,c,w=16,glow='#0000',dash=''):
    (a,b),(x,y)=P[-2],P[-1];g=math.atan2(y-b,x-a);k=w*2.3;T=[(x+k*math.cos(g),y+k*math.sin(g)),(x+k*math.cos(g+2.3),y+k*math.sin(g+2.3)),(x+k*math.cos(g-2.3),y+k*math.sin(g-2.3))]
    s=lambda c,w,q:f'<polyline points="{" ".join(f"{a},{b}" for a,b in P)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="miter" stroke-dasharray="{dash}"/><polygon points="{" ".join(f"{a:.0f},{b:.0f}" for a,b in T)}" fill="{c}" stroke="{c}" stroke-width="{q}"/>'
    return f'<svg width="1280" height="720" style="left:0;top:0;filter:drop-shadow(0 0 14px {glow}) drop-shadow(0 6px 5px #000a)">{s("#fff",w+7,7)}{s(c,w,0)}</svg>'
def candles(x,y,w,up,seed=3,n=16,o=.75,k=22):
    R=random.Random(seed);v=y;o_='';s=w/n
    for i in range(n):
        g=R.random()<(.68 if up else .32);h=R.uniform(14,k*2.4);c='#19e07f' if g else '#ff3b3b';top=v-h if g else v;o_+=f'<rect x="{x+i*s+s*.45:.0f}" y="{top-14:.0f}" width="2.5" height="{h+28:.0f}" fill="{c}"/><rect x="{x+i*s+s*.18:.0f}" y="{top:.0f}" width="{s*.62:.0f}" height="{h:.0f}" fill="{c}"/>';v+=-h*.9 if g else h*.9
    return f'<svg width="1280" height="720" style="left:0;top:0;opacity:{o};filter:drop-shadow(0 0 7px #fff3)">{o_}</svg>'
def rays(cx,cy,a,b,n=28):return f'<div style="inset:0;background:repeating-conic-gradient(from 0deg at {cx}px {cy}px,{a} 0deg {180/n}deg,{b} {180/n}deg {360/n}deg)"></div>'
def pill(x,y,w,h,s,bg,c,rot=0,ex=''):
    k=M[0];M[0]=False;r=_pill(x,y,w,h,s,bg,c,rot,ex);M[0]=k;return r
def _pill(x,y,w,h,s,bg,c,rot,ex):return box(x,y,w,h,bg,rot,h/2.6,ex or 'border:4px solid #fff;box-shadow:0 8px 14px #000a')+t(x+22,y+7,w-44,h-10,s,c,'#0000',0,rot,0,'center',sh='none')
V='linear-gradient(0deg,#0009,#0000 45%)'
def money(q):
    L=q['l'];a,b=q.get('grad',['#0a1c4a','#02040c']);up=q.get('up',False);o=f'<div style="inset:0;background:radial-gradient(circle at 72% 40%,{a},{b})"></div>'
    if q.get('shot'):o+=f'<div style="left:{0 if M[0] else 640}px;top:0;width:640px;height:720px;overflow:hidden;clip-path:polygon({"0 0,82% 0,100% 100%,0 100%" if M[0] else "18% 0,100% 0,100% 100%,0 100%"})"><img src="{uri(q["shot"])}" style="left:0;top:0;width:100%;height:100%;object-fit:cover;object-position:{q.get("pos","60% 50%")};filter:saturate(1.45) contrast(1.1) brightness(1.1)"></div>'
    o+=decor(q,q.get('dc','#ffcf4a'),.38)+candles(60 if M[0] else 560,250 if not up else 430,560,up,q.get('seed',3))+''.join(ic(*z) for z in q.get('icons',[]))+('' if not q.get('cut') else cut(q['cut'],q.get('cx',820),q.get('cy',110),q.get('ch',640),q.get('rim','#fff'),q.get('glow','#ff8a00'),flip=q.get('flip',False),br=q.get('br',1.1)))
    o+=t(36,18,700,150,L[0],'linear-gradient(180deg,#fff27a,#ffc400 60%,#ff9500)','#0b0b14',16,-2,-8)
    o+=rough(16,176,690,186,'linear' and '#e0121b',-2,5)+t(44,188,630,160,L[1],'#fff','#5a0006',10,-2,-8)
    o+=rough(24,376,730,190,'#ffd60a',-1,9,7)+t(50,388,680,166,L[2],'linear-gradient(180deg,#e0121b,#8d0007)','#fff',12,-1,-6,sh='none')
    if q.get('arrow'):o+=arrow(q['arrow'],'#17d36b' if up else '#ff2323',16,'#17d36b' if up else '#ff2323')
    if q.get('badge'):x,y,w,h,s1,s2=q['badge'];o+=box(x,y,w,h,'linear-gradient(180deg,#fff,#ffe27a)',4,16,'border:5px solid #ffb700;box-shadow:0 0 30px #ffb700')+box(x,y,w,h*.36,'#e0121b',4,12)+t(x+14,y+2,w-28,h*.33,s1,'#fff','#0000',0,4,0,'center',sh='none')+t(x+16,y+h*.4,w-32,h*.52,s2,'#b30009','#0000',0,4,0,'center',sh='none')
    return o+pill(34,600,q.get('pw',640),84,q['pill'],'linear-gradient(90deg,#0d2d6b,#0a1431)','#fff',-1)
def money2(q):
    L=q['l'];o=rays(640,430,'#0b8f4d','#077a40')+'<div style="inset:0;background:radial-gradient(circle at 50% 60%,#eaff6b66,#0000 45%),radial-gradient(circle at 50% 50%,#0000 45%,#00331cdd)"></div>'+decor(q,'#eaff6b',.3)
    for x,r,c,z in zip((40,905),(-7,7),('#1455d9','#8b1fd1'),q['cards'][::2]):o+=box(x,262,330,250,f'linear-gradient(160deg,{c},#0a0a2a)',r,24,'border:8px solid #fff;box-shadow:0 14px 24px #0009')+t(x+30,282,270,78,'NISM','#ffd60a','#0000',0,r,0,'center',sh='none')+t(x+30,362,270,130,z,'#fff','#0000',0,r,0,'center',sh='none')
    o+=cut(q['cut'],q.get('cx',360),q.get('cy',178),q.get('ch',545),'#fff','#eaff6b',7,br=1.15)
    o+=box(478,560,324,150,'linear-gradient(160deg,#e0121b,#5a0006)',0,22,'border:7px solid #fff')+t(500,566,280,52,'NISM','#ffd60a','#0000',0,0,0,'center',sh='none')+t(500,616,280,86,q['cards'][1],'#fff','#0000',0,0,0,'center',sh='none')
    o+=t(40,8,600,150,L[0],'#fff','#00230f',18,-2,-6)+rough(650,14,600,160,'#ffd60a',2,4,8)+t(676,22,548,142,L[1],'linear-gradient(180deg,#e0121b,#8d0007)','#fff',12,2,-6,'center',sh='none')
    return o+pill(24,612,420,82,q['pill'],'#04240f','#ffd60a',0)
def neon(q):
    L=q['l'];o='<div style="inset:0;background:'+q.get('grad','linear-gradient(120deg,#2a00a8,#6a00d9 45%,#ff1f8f)')+'"></div><div style="inset:0;background-image:linear-gradient(#ffffff14 2px,#0000 2px),linear-gradient(90deg,#ffffff14 2px,#0000 2px);background-size:64px 64px"></div><div style="inset:0;background:radial-gradient(circle at 50% 62%,#00e5ff88,#0000 42%)"></div>'+decor(q,q.get('dc','#8ff6ff'),.4)
    B=q.get('chat') or ['',''];ph='<div style="left:70px;top:212px;width:330px;height:560px;border-radius:44px;background:#0b0f1a;border:9px solid #dff9ff;box-shadow:0 0 46px #00e5ff;transform:rotate(-6deg);overflow:hidden"><div style="left:0;top:0;width:100%;height:70px;background:#0b7d5c"></div><div style="left:22px;top:18px;width:36px;height:36px;border-radius:50%;background:#fff"></div>'
    ph+=t(76,14,180,42,B[0],'#fff','#0000',0,sh='none')
    for i,s in enumerate(B[1:]):me=i%2;ph+=box(20 if not me else 74,98+i*112,238,90,'#fff' if not me else '#c9ffb0',0,20)+t((20 if not me else 74)+16,98+i*112+14,206,62,s,'#101418','#0000',0,sh='none',al='center')
    if q.get('shot'):ph=f'<div style="left:44px;top:300px;width:{q.get("sw",640)}px;height:300px;border-radius:34px;overflow:hidden;border:9px solid #00f0ff;box-shadow:0 0 46px #00e5ff;transform:rotate(-3deg)"><img src="{uri(q["shot"])}" style="left:0;top:0;width:100%;height:100%;object-fit:cover;filter:saturate(1.4) brightness(1.15)">'
    o+=ph+'</div>'+('' if not q.get('cut') else cut(q['cut'],q.get('cx',470),q.get('cy',214),q.get('ch',520),'#fff','#00e5ff',7,br=1.2))
    o+=t(30,10,q.get('w0',760),130,L[0],'#fff','#12004d',18,-2,-6)+box(560,120,690,150,'#0b0f1a',-2,26,'border:7px solid #00f0ff;box-shadow:0 0 40px #00f0ff,inset 0 0 30px #00f0ff66')+t(590,130,630,130,L[1],'linear-gradient(180deg,#f5ff5a,#5dff8a)','#0000',0,-2,-6,'center',sh='none')
    o+=''.join(ic(*z) for z in q.get('icons',[]))
    if q.get('side'):o+=rough(926,330,330,120,'#ff2d55',4,8)+t(948,342,286,96,q['side'],'#fff','#0000',0,4,0,'center',sh='none')
    return o+pill(400,622,650,78,q['pill'],'#ffe600','#1a0050',0,'border:5px solid #1a0050;box-shadow:0 8px 14px #0008')
def dollar(q):
    L=q['l'];o=rays(860,380,*q.get('rays',['#ffd91a','#ffcc00']),20)+'<div style="inset:0;background:radial-gradient(circle at 68% 55%,#fff9,#0000 40%)"></div>'+decor(q,'#fff',.55)
    if q.get('shot'):o+=f'<div style="left:{40 if M[0] else 640}px;top:{170 if M[0] else 250}px;width:600px;height:400px;border-radius:24px;overflow:hidden;border:12px solid #fff;box-shadow:0 14px 0 #0003;transform:rotate(3deg)"><img src="{uri(q["shot"])}" style="left:0;top:0;width:100%;height:100%;object-fit:cover;filter:saturate(1.3) brightness(1.15)"></div>'
    o+=('' if not q.get('cut') else cut(q['cut'],q.get('cx',690),q.get('cy',60),q.get('ch',670),'#fff','#0000',10,br=q.get('br',1.5)))+t(40,26,640,130,L[0],'#111','#fff',14,sh='none')+box(30,170,690,220,'#0a7a3b',-2,18,'box-shadow:0 14px 0 #064a24')+t(60,184,630,190,L[1],'#fff','#0000',0,-2,0,'center',sh='0 6px 0 #0006')+t(44,404,560,120,L[2],'#d90416','#fff',14,sh='none')
    G=q.get('gauge')
    if G:
        a=math.pi*(1-(G[0]-300)/550);cx,cy=1120,196;o+=box(970,46,300,226,'#fff',4,24,'border:7px solid #111;box-shadow:0 12px 0 #0004')+'<svg width="1280" height="720" style="left:0;top:0"><g transform="rotate(4 1120 155)">'+''.join(f'<path d="M{cx+105*math.cos(math.pi*(1-i/5)):.0f} {cy-105*math.sin(math.pi*(1-i/5)):.0f} A105 105 0 0 1 {cx+105*math.cos(math.pi*(1-(i+.93)/5)):.0f} {cy-105*math.sin(math.pi*(1-(i+.93)/5)):.0f}" stroke="{c}" stroke-width="30" fill="none"/>' for i,c in enumerate(('#e0121b','#ff7a00','#ffc400','#8bd100','#0aa64a')))+f'<line x1="{cx}" y1="{cy}" x2="{cx+82*math.cos(a):.0f}" y2="{cy-82*math.sin(a):.0f}" stroke="#111" stroke-width="11" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="15" fill="#111"/></g></svg>'+t(1010,222,220,36,G[1],'#111','#0000',0,4,0,'center',sh='none')
    if q.get('arrow'):o+=arrow(q['arrow'],'#d90416',15)
    return o+pill(36,590,600,92,q['pill'],'#111','#ffd91a',0,'box-shadow:0 8px 0 #0004')
def leaf(q):
    L=q['l'];o='<div style="inset:0;background:radial-gradient(circle at 50% 45%,#8d1a12,#3a0508)"></div>';K=''
    for i in range(24):K+=f'<g transform="rotate({i*15} 640 350)"><path d="M640 60 Q690 150 640 230 Q590 150 640 60Z" fill="none" stroke="#ffcf5a" stroke-width="3"/><circle cx="640" cy="36" r="8" fill="#ffcf5a"/></g>'
    o+=f'<svg width="1280" height="720" style="left:0;top:0;opacity:.34">{K}</svg>'
    if q.get('side')=='full':o=pic(q['bg'],'','saturate(1.5) brightness(1.25)')+'<div style="inset:0;background:radial-gradient(circle at 50% 50%,#2a040633,#2a0406b8 90%)"></div>'
    else:o+=f'<div style="left:{q.get("ax",440)}px;top:196px;width:400px;height:470px;border-radius:200px 200px 20px 20px;overflow:hidden;border:10px solid #ffcf5a;box-shadow:0 0 50px #ffb20088"><img src="{uri(q["bg"])}" style="left:0;top:0;width:100%;height:100%;object-fit:cover;object-position:{q.get("pos","70% 50%")};filter:saturate(1.35) brightness(1.1)"></div>'
    o+=decor(q,'#ffd873',.32)
    fr=lambda i,w:f'<div style="inset:{i}px;border:{w}px solid #ffcf5a;border-radius:18px"></div>';o+=fr(14,7)+fr(30,2)
    g='linear-gradient(180deg,#fff6c9,#ffd05a 50%,#f09a1a)'
    if q.get('side')=='full' and q.get('v',0)%3==1:o+=t(80,60,1120,150,L[0],g,'#2a0406',16,0,0,'center','S')+t(80,400,1120,180,L[1],'#fff','#2a0406',16,0,0,'center','S')
    elif q.get('side')=='full':o+=t(120,150,1040,190,L[0],g,'#2a0406',16,0,0,'center','S')+t(120,350,1040,200,L[1],'#fff','#2a0406',16,0,0,'center','S')
    else:o+=t(50,50,1180,140,L[0],g,'#2a0406',16,0,0,'center','S')+(t(56,300,370,230,L[1],'#fff','#2a0406',14,0,0,'center','S')+t(856,300,370,230,L[2],'#ffe27a','#2a0406',14,0,0,'center','S') if L[1] else '')
    y=q.get('py',604);return o+box(q.get('px',440),y,400,82,'linear-gradient(180deg,#ffe58a,#e8a21c)',0,12,'border:4px solid #3a0508;box-shadow:0 8px 16px #000a')+t(q.get('px',440)+20,y+8,360,62,q['pill'],'#4a0509','#0000',0,0,0,'center','S',sh='none')+'<div style="left:44px;top:40px;width:74px;height:74px"></div>'
def lab(q):
    L=q['l'];c=q.get('c',['#0b4fb3','#062a66']);o=f'<div style="inset:0;background:radial-gradient(circle at 50% 55%,{c[0]},{c[1]})"></div><div style="inset:0;background-image:linear-gradient(#ffffff22 1px,#0000 1px),linear-gradient(90deg,#ffffff22 1px,#0000 1px),linear-gradient(#ffffff33 2px,#0000 2px),linear-gradient(90deg,#ffffff33 2px,#0000 2px);background-size:32px 32px,32px 32px,160px 160px,160px 160px"></div>'+decor(q,'#fff',.22)
    o+='<div style="left:0;top:0;width:1280px;height:150px;background:#ffd60a"></div><div style="left:0;top:150px;width:1280px;height:26px;background:repeating-linear-gradient(-45deg,#111 0 26px,#ffd60a 26px 52px)"></div>'+t(30,8,1220,132,L[0],'#111','#0000',0,0,0,'center','B',sh='none')
    if q.get('shot'):o+=f'<div style="left:330px;top:206px;width:900px;height:480px;border-radius:26px;overflow:hidden;border:10px solid #fff;box-shadow:0 0 40px #9fe8ff;transform:rotate(2deg)"><img src="{uri(q["shot"])}" style="left:0;top:0;width:100%;height:100%;object-fit:cover;filter:saturate(1.4) brightness(1.12)"></div>'
    for z in q.get('cuts',[]):o+=cut(z[0],z[1],z[2],z[3],'#fff','#9fe8ff',7,br=z[4] if len(z)>4 else 1.15)
    for x,y,a,b,s in q.get('marks',[]):o+=f'<svg width="1280" height="720" style="left:0;top:0"><line x1="{x}" y1="{y}" x2="{a}" y2="{b}" stroke="#ffd60a" stroke-width="7"/><circle cx="{a}" cy="{b}" r="15" fill="#ff2d2d" stroke="#fff" stroke-width="6"/></svg>'+box(x-120,y-42,240,84,'#fff',0,18,'border:6px solid #ffd60a;box-shadow:0 8px 14px #0008')+t(x-102,y-32,204,62,s,'#d0111b','#0000',0,0,0,'center','B',sh='none')
    if q.get('eq'):o+=arrow(q['eq'],'#ff5a00',26)
    return o+(rough(q.get('rx',30),q.get('ry',540),q.get('rw',760),150,'#ff5a00',-2,6,9)+t(q.get('rx',30)+28,q.get('ry',540)+10,q.get('rw',760)-56,128,L[1],'#fff','#5a1e00',12,-2,-5,'center','B'))
def case(q):
    L=q['l'];o=pic(q['bg'],q.get('ex',''),'saturate(.75) contrast(1.2) brightness(.95)')+'<div style="inset:0;background:radial-gradient(circle at 50% 48%,#0000 25%,#01060ce0 85%),linear-gradient(180deg,#00161fcc,#0000 40%,#000d)"></div>'
    o+=decor(q,'#bfe9ff',.16)
    if q.get('ring'):x,y,r=q['ring'];o+=f'<svg width="1280" height="720" style="left:0;top:0;filter:drop-shadow(0 0 10px #f00)"><ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.62}" fill="none" stroke="#ff1f1f" stroke-width="11" transform="rotate(-6 {x} {y})"/></svg>'
    y0,y1_=[(24,420),(24,200),(300,470)][q.get('v',0)%3] if 'y1' not in q else (24,q['y1']);o+=t(60,y0,1160,q.get('h0',170),L[0],'linear-gradient(180deg,#fff,#a9e7ff)','#00121a',14,0,0,'center','S',ls=2)+t(60,y1_,1160,q.get('h1',165 if y1_!=420 else 210),L[1],'linear-gradient(180deg,#ff5a4a,#c4000d)','#fff',10,0,0,'center','S',sh='0 10px 24px #000')
    if q.get('stamp'):o+=f'<div style="left:44px;top:250px;width:270px;height:120px;border:8px solid #ffe600;border-radius:12px;transform:rotate(-10deg);background:#000a"></div>'+t(62,258,234,100,q['stamp'],'#ffe600','#0000',0,-10,0,'center',sh='none')
    return o+t(200,640,880,62,q['pill'],'#d8f6ff','#00121a',6,0,0,'center',sh='none',ls=5)
FACES=dict(coiny=('coiny',400),mukta=('mukta',800),cata=('cata',800),hind=('hind',700),arima=('arima',700))
def face():return ''.join(f"@font-face{{font-family:{k}{'T' if p=='tamil' else 'L'};src:url({uri(f'fonts/{b}-{p}-{w}.woff2')})}}" for k,(b,w) in FACES.items() for p in('tamil','latin'))
FSET=dict(center=['AN,AT','BL,BT','AN,mukta','AN,cata'],money=['AN,AT','AN,mukta','BL,BT','AN,cata'],money2=['AN,AT','BL,BT'],neon=['AN,AT','cataL,cataT','BL,BT','AN,coiny'],dollar=['AN,AT','BL,BT','muktaL,muktaT'],leaf=['SL,ST','arimaL,arimaT','cataL,cataT'],lab=['BL,BT','coinyL,coinyT','AN,AT','muktaL,muktaT'],case=['SL,ST','AN,AT','cataL,cataT','AN,mukta'])
def faces(q):
    """[font of the big words, of the frame words, of the round words] for this thumbnail; changes with q['v'] (owner, 29 Dec: the fonts must keep changing)"""
    v=q.get('v',0);m=FSET[q['style']];f=m[v%len(m)].replace(',mukta',',muktaT').replace(',cata',',cataT').replace(',coiny',',coinyT').replace('TT','T').replace('muktaTL','muktaL');return dict(K=f if q['style'] not in('leaf','lab') else 'AN,AT',S=f if q['style'] in('leaf','case') else 'SL,ST',B=f if q['style']=='lab' else 'BL,BT')
def decor(q,c='#fff',a=.5):
    """something behind the words, another one each time"""
    v=q.get('v',0);k=q.get('decor') or ['dots','streaks','spark','burst','hex','splash','petals','bokeh'][v%8];R=random.Random(v*7+3);o=''
    if k=='none':return ''
    if k=='dots':o=''.join(f'<circle cx="{x*34+(y%2)*17}" cy="{y*30}" r="{max(0,11-((x*34-1280)**2+(y*30-0)**2)**.5/78):.1f}"/>' for x in range(39) for y in range(25))
    elif k=='streaks':o=''.join(f'<rect x="{R.randint(-200,1200)}" y="{R.randint(0,700)}" width="{R.randint(160,620)}" height="{R.choice([4,8,16])}" rx="5" opacity="{R.uniform(.2,.7):.2f}" transform="rotate(-24 640 360)"/>' for _ in range(34))
    elif k=='spark':
        for _ in range(26):x,y,r=R.randint(0,1280),R.randint(0,720),R.randint(8,40);o+=f'<path d="M{x} {y-r} Q{x} {y} {x+r} {y} Q{x} {y} {x} {y+r} Q{x} {y} {x-r} {y} Q{x} {y} {x} {y-r}Z" opacity="{R.uniform(.35,1):.2f}"/>'
    elif k=='burst':o='<path d="'+' '.join(f'{"M" if i==0 else "L"}{880+(540 if i%2 else 330)*math.cos(i*math.pi/18):.0f} {360+(540 if i%2 else 330)*math.sin(i*math.pi/18):.0f}' for i in range(36))+'Z" opacity=".55"/>'
    elif k=='hex':
        for i in range(15):
            for j in range(8):
                x,y=i*92+(j%2)*46,j*80
                if R.random()<.55:o+=f'<polygon points="{" ".join(f"{x+44*math.sin(z*math.pi/3):.0f},{y+44*math.cos(z*math.pi/3):.0f}" for z in range(6))}" fill="{c if R.random()<.3 else "none"}" stroke="{c}" stroke-width="3" opacity="{R.uniform(.2,.7):.2f}"/>'
    elif k=='splash':
        for _ in range(60):x=R.gauss(980,260);y=R.gauss(330,190);o+=f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{abs(R.gauss(0,26))+3:.0f}" ry="{abs(R.gauss(0,18))+3:.0f}" transform="rotate({R.randint(0,180)} {x:.0f} {y:.0f})" opacity="{R.uniform(.3,.9):.2f}"/>'
    elif k=='petals':
        for _ in range(40):x,y,z=R.randint(0,1280),R.randint(0,720),R.uniform(.5,1.5);o+=f'<path d="M0 26 C-30 6 -18 -28 0 -18 C18 -28 30 6 0 26Z" transform="translate({x} {y}) rotate({R.randint(0,360)}) scale({z:.2f} {z*R.uniform(.4,1):.2f})" opacity="{R.uniform(.5,1):.2f}"/>'
    else:o=''.join(f'<circle cx="{R.randint(0,1280)}" cy="{R.randint(0,720)}" r="{R.randint(16,86)}" opacity="{R.uniform(.15,.6):.2f}"/>' for _ in range(30))
    return f'<svg width="1280" height="720" style="left:0;top:0;opacity:{a}" fill="{c}">{o}</svg>'
CSS=lambda:face()+"@font-face{font-family:AT;src:url("+uri('AnekTamil-Variable.ttf')+");font-weight:100 800;font-stretch:75% 125%}@font-face{font-family:AN;src:url("+uri(anton())+")}@font-face{font-family:ST;src:url("+uri('fonts/serif-tamil-800.woff2')+")}@font-face{font-family:SL;src:url("+uri('fonts/serif-latin-800.woff2')+")}@font-face{font-family:BT;src:url("+uri('fonts/baloo-tamil-800.woff2')+")}@font-face{font-family:BL;src:url("+uri('fonts/baloo-latin-800.woff2')+")}*{margin:0;box-sizing:border-box}body{width:1280px;height:720px;overflow:hidden;position:relative;background:#000}body div,body svg,body>img,div>img{position:absolute}.b{display:flex;align-items:center}.f{position:relative;white-space:nowrap;font-weight:800;line-height:1.08;font-size:20px}.f i,.f em{font-style:normal;display:block;paint-order:stroke;padding:.04em .06em}.f em{position:absolute;left:0;top:0}"
JS="""for(const f of document.querySelectorAll('.f')){const m=FF[f.style.fontFamily.replace(/"/g,'')];f.style.fontFamily=m;}
document.fonts.ready.then(async()=>{for(const x of['AT','AN','ST','SL','BT','BL','coinyT','coinyL','muktaT','muktaL','cataT','cataL','arimaT','arimaL'])await document.fonts.load('800 40px '+x,'அA');for(const f of document.querySelectorAll('.f')){f.style.fontSize='100px';const r=Math.min(f.dataset.w/f.offsetWidth,f.dataset.h/f.offsetHeight*1.12);f.style.fontSize=Math.floor(100*r*.985)+'px'}document.title='ok'})"""
def center(q):
    """the whole picture in the channel's colour, the words in the middle on plates, small signs of the subject at both sides"""
    L=q['l'];a,b,c,d=q.get('col',['#e0121b','#ffd60a','#ffffff','#1a0004']);o=pic(q['shot'],'','saturate(1.5) contrast(1.1) brightness(1.05)')+f'<div style="inset:0;background:radial-gradient(circle at 50% 50%,{d}55,{d}e8 85%)"></div>'+decor(q,b,.4)
    if q.get('candles'):o+=candles(20,300,400,False,5,12,.9)+candles(860,430,400,True,8,12,.9)
    for i,n in enumerate(q.get('icons',[])[:4]):o+=ic(n,[36,1110,60,1090][i],[190,180,430,400][i],130,[-14,12,10,-10][i])
    o+=t(140,26,1000,130,L[0],f'linear-gradient(180deg,#fff,{b})','#0b0b14',16,0,0,'center')+rough(190,176,900,196,a,-2,7,12)+t(230,188,820,172,L[1],c,'#14000a',12,-2,-5,'center')
    if len(L)>2:o+=rough(260,392,760,176,b,2,4,10)+t(296,402,688,152,L[2],'#16101a','#fff',10,2,-5,'center',sh='none')
    return o+pill(330,600,620,86,q['pill'],'#0b0b14',b,0,f'border:5px solid {b};box-shadow:0 8px 14px #000a')
def page(q):
    M[0]=bool(q.get('mirror'));r=_page(q);M[0]=False;return r
def _page(q):return f'<!doctype html><meta charset=utf8><style>{CSS()}</style><body>{globals()[q["style"]](q)}<script>const FF={json.dumps(faces(q))};{JS}</script>'
def draw(S,out):
    """S: {key: spec}; out(key) -> file"""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport=dict(width=1280,height=720))
        for k,q in S.items():g.set_content(page(q));g.wait_for_function("document.title=='ok'",timeout=60000);g.wait_for_timeout(150);g.screenshot(path=out(k),type='jpeg',quality=93);print('drawn',k)
        b.close()
def _auto(c,n,L,pill,shot,cutout=None):
    """a design for a number without a spec of its own: the channel's style, colours and arrangement change with the number"""
    L=[x for x in L if x];k=n%3;w=lambda x:[' '.join(x.split()[:max(1,len(x.split())//2)]),' '.join(x.split()[max(1,len(x.split())//2):])]
    pc=dict(cut=cutout) if cutout else dict(shot=shot)
    if c=='fintech':
        return dict(style='money',l=[pill,L[0],L[-1]],pill='தமிழ்ல முழு விளக்கம்',grad=[['#0a1c4a','#02040c'],['#4a0a2e','#0a0208'],['#06402a','#010a06']][k],up=k!=1,cx=690,cy=120,ch=600,seed=n,**pc)
    if c=='gtc':return dict(style='neon',l=[L[0],L[-1]],pill=pill,grad=['linear-gradient(120deg,#2a00a8,#6a00d9 45%,#ff1f8f)','linear-gradient(120deg,#003b8f,#0073ff 50%,#00d9a6)','linear-gradient(120deg,#5a0060,#d6008f 50%,#ff8a00)'][k],cx=700,cy=270,ch=440,shot=shot,**(dict(cut=cutout) if cutout else dict(sw=1180)))
    if c=='wallet':a=L if len(L)>2 else [L[0],L[-1],pill];return dict(style='dollar',l=a[:3],pill='WATCH BEFORE YOU SIGN' if len(L)<3 else pill,rays=[['#ffd91a','#ffcc00'],['#7de8c3','#5fd9b0'],['#ffb09c','#ff9a82']][k],cx=640,cy=70,ch=650,br=1.2,**pc)
    if c=='vazhi':return dict(style='leaf',side='full',l=[L[0],L[-1]],pill=pill,bg=shot,py=580)
    if c=='nattu':return dict(style='lab',l=[L[0],L[-1]],c=[['#0b4fb3','#062a66'],['#0f8f4a','#04401f'],['#7a1fb8','#33065a']][k],rx=30,ry=550,rw=700,**(dict(cuts=[[cutout,430,200,480]]) if cutout else dict(shot=shot)))
    return dict(style='case',l=[L[0],L[-1]],pill=pill,bg=shot,ex='transform:scaleX(-1)' if k==1 else '')
ICO=dict(fintech=['1f4b0','1f4c8','1fa99','1f4b5'],gtc=['1f916','26a1','1f4ac','1f4f1'],wallet=['1f4b5','1f4b3','1f4b0','1f4c9'],nattu=['2699-fe0f','1f527','1f4a1','1f52c'])
COL=dict(fintech=['#e0121b','#ffd60a','#fff','#140018'],gtc=['#6a00d9','#00f0ff','#fff','#08003a'],wallet=['#0a7a3b','#ffd91a','#fff','#001c0c'],nattu=['#ff5a00','#ffd60a','#fff','#031a3a'])
def auto(c,n,L,pill_,shot,cutout=None):
    """number by number another arrangement (left, mirrored, centre), other colours, another font, another background design"""
    q=_auto(c,n,L,pill_,shot,cutout);L=[x for x in L if x];w=n%3;have=lambda k:os.path.exists(f'{H}/ic/{k}.webp')
    if w==2 and c in COL:q=dict(style='center',l=[pill_,L[0],L[-1]],pill=dict(fintech='தமிழ்ல முழு விளக்கம்',gtc='STEP BY STEP',wallet='THE REAL NUMBERS',nattu='உள்ள என்ன நடக்குது?')[c],shot=shot,col=COL[c],icons=[k for k in ICO[c] if have(k)],candles=c=='fintech')
    elif w==2 and c=='vazhi':q=dict(style='leaf',l=[L[0],L[-1],''],pill=pill_,bg=shot)
    elif w==1 and c in('fintech','wallet'):q['mirror']=True
    if c=='vazhi' and w==2:z=L[-1].split();m=(len(z)+1)//2;q['l']=[L[0],' '.join(z[:m]),' '.join(z[m:])] if len(z)>1 else [' '.join(L),'','']
    q['v']=n+['fintech','gtc','wallet','vazhi','nattu','kalam'].index(c)*3;return q
if __name__=='__main__':S=json.load(open(sys.argv[1]));draw({sys.argv[2]:S[sys.argv[2]]},lambda k:sys.argv[3])
