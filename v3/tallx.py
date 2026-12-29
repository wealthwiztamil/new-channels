"""tallx.py: covers of their own for Shorts and Reels, 1080x1920 (owner, 29 Dec 08:47: not the wide picture cut down), and the style "link" for wide thumbnails: one thing, an arrow, the next thing.
Everything to read stands between y=250 and y=1500: below that YouTube and Instagram put their own text.
python3 tallx.py <key> : takes the cover data out of au/<key>.js, draws logo/tall_<key>.jpg; the engine shows it for the first half second."""
import html,json,os,random,re,sys
import thumbx as T
from thumbx import t,uri,ic,H
Q=html.escape
B=lambda x,y,w,h,bg,r=0,rd=18,ex='',inn='':f'<div style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{bg};transform:rotate({r}deg);border-radius:{rd}px;box-shadow:0 16px 34px #0009;overflow:hidden;font-family:AN,AT;{ex}">{inn}</div>'
def s(x,y,z,c,txt,w=700,ex=''):return f'<div style="left:{x}px;top:{y}px;font:{w} {z}px Anek,AT,sans-serif;color:{c};white-space:nowrap;{ex}">{Q(txt)}</div>'
def sheet(x,y,w,rows,r=0,name='Orders'):
    """a real looking sheet: green bar, column letters, row numbers, one cell chosen"""
    n=len(rows[0]);rh=w*.115;c0=w*.09;R=(w-c0)/(n+.6);W=[R*1.6]+[R]*(n-1);z=rh*.46;o=f'<div style="left:0;top:0;width:{w}px;height:{rh*1.05}px;background:#0f9d58"></div>'+s(w*.05,rh*.2,rh*.56,'#fff',name,800)
    o+=f'<div style="left:0;top:{rh*1.05}px;width:{w}px;height:{rh*.7}px;background:#eef1f5"></div>';X=c0
    for i in range(n):o+=s(X+W[i]/2-z*.3,rh*1.14,z*.9,'#6b7280',chr(65+i));X+=W[i]
    for j,q in enumerate(rows):
        Y=rh*1.75+j*rh;o+=f'<div style="left:0;top:{Y}px;width:{w}px;height:{rh}px;border-top:2px solid #d5dae1;background:{"#e7f6ee" if j==0 else "#fff"}"></div>'+s(c0*.35,Y+rh*.24,z*.9,'#6b7280',str(j+1));X=c0
        for i,v in enumerate(q):
            if j==len(rows)-1 and i==n-1:o+=f'<div style="left:{X}px;top:{Y}px;width:{W[i]}px;height:{rh}px;border:5px solid #0f9d58;background:#fff7c9"></div>'
            o+=f'<div style="left:{X}px;top:{Y}px;width:2px;height:{rh}px;background:#d5dae1"></div>'+s(X+z*.35,Y+rh*.22,z,'#111827',v,800 if j==0 or j==len(rows)-1 else 600);X+=W[i]
    return B(x,y,w,rh*(1.75+len(rows)),'#fff',r,14,'',o)
def bill(x,y,w,shop,rows,tot,r=0):
    z=w*.062;h=z*(5.4+len(rows)*1.75+2.6);o=f'<div style="left:0;top:0;width:{w}px;height:{z*3}px;background:#e11d48"></div>'+s(z,z*.75,z*1.35,'#fff',shop,800)+s(z,z*3.5,z*.9,'#6b7280','INVOICE 104')
    for j,(a,b) in enumerate(rows):o+=s(z,z*(5.2+j*1.75),z,'#1f2937',a,600)+s(0,z*(5.2+j*1.75),z,'#1f2937',b,700,f'left:auto;right:{z}px;')
    Y=z*(5.2+len(rows)*1.75);return B(x,y,w,h,'#fffdf7',r,12,'',o+f'<div style="left:{z}px;top:{Y}px;width:{w-2*z}px;height:4px;background:#111"></div>'+s(z,Y+z*.5,z*1.45,'#0a7a3b','TOTAL',800)+s(0,Y+z*.5,z*1.45,'#0a7a3b',tot,800,f'left:auto;right:{z}px;'))
def phone(x,y,w,inn,r=0,bg='#ece5dd'):return B(x,y,w,w*1.75,'#0c0f16',r,w*.13,'',f'<div style="left:{w*.045}px;top:{w*.045}px;width:{w*.91}px;height:{w*1.66}px;border-radius:{w*.1}px;overflow:hidden;background:{bg}">{inn}</div>')
def bub(x,y,w,z,txt,me):return f'<div style="{"right" if me else "left"}:{x}px;top:{y}px;max-width:{w}px;background:{"#d9fdd3" if me else "#fff"};border-radius:{z*.6}px;padding:{z*.4}px {z*.6}px;font:700 {z}px/1.25 Anek,AT;color:#111;box-shadow:0 4px 8px #0003">{Q(txt)}</div>'
def chat(x,y,w,name,a,b,r=0):
    z=w*.098;return phone(x,y,w,f'<div style="left:0;top:0;width:100%;height:{z*2.6}px;background:#075e54"></div>'+s(z,z*.75,z*1.05,'#fff',name,800)+bub(z*.7,z*3.6,w*.66,z,a,0)+bub(z*.7,z*7,w*.74,z,b,1),r)
def ring(x,y,w,who,r=0):
    z=w*.09;return phone(x,y,w,s(0,z*2,z,'#cbd5e1','Incoming call',600,'width:100%;text-align:center;')+f'<img src="{uri("ic/1f9d1-200d-1f4bc.webp")}" style="left:{w*.25}px;top:{w*.42}px;width:{w*.4}px">'+s(0,w*.95,z*1.2,'#fff',who,800,'width:100%;text-align:center;')+''.join(f'<div style="left:{w*a}px;top:{w*1.25}px;width:{w*.22}px;height:{w*.22}px;border-radius:50%;background:{c}"></div><img src="{uri("ic/1f4de.webp")}" style="left:{w*(a+.045)}px;top:{w*1.295}px;width:{w*.13}px;transform:rotate({q}deg)">' for a,c,q in((.12,'#e11d48',135),(.56,'#16a34a',0))),r,'linear-gradient(180deg,#1e2a55,#0b1024)')
def post(x,y,w,user,cm,r=0):
    z=w*.07;return B(x,y,w,w*1.05,'#fff',r,22,'',f'<div style="left:{z}px;top:{z*.7}px;width:{z*1.8}px;height:{z*1.8}px;border-radius:50%;background:linear-gradient(45deg,#f9a825,#e1306c,#833ab4)"></div>'+s(z*3.3,z*1.05,z,'#111',user,800)+f'<div style="left:0;top:{z*3.2}px;width:{w}px;height:{w*.45}px;background:linear-gradient(135deg,#ffb3c7,#ff7a59)"></div><img src="{uri("ic/1f382.webp")}" style="left:{w*.34}px;top:{z*3.2+w*.06}px;width:{w*.32}px">'+f'<div style="left:{z*.8}px;top:{w*.75}px;width:{w-z*1.6}px;height:{z*2.6}px;border-radius:{z*1.3}px;background:#eef1f5;border:5px solid #e1306c"></div>'+s(z*1.8,w*.75+z*.75,z*1.15,'#111',cm,800))
def site(x,y,w,name,i,r=0):
    """a finished shop website in a browser"""
    z=w*.05;h=w*.72;o=f'<div style="left:0;top:0;width:{w}px;height:{z*1.7}px;background:#e3e8f0"></div>'+''.join(f'<div style="left:{z*(.6+k*.9)}px;top:{z*.55}px;width:{z*.6}px;height:{z*.6}px;border-radius:50%;background:{c}"></div>' for k,c in enumerate(('#ff5f57','#febc2e','#28c840')))+f'<div style="left:{w*.2}px;top:{z*.3}px;width:{w*.72}px;height:{z*1.1}px;border-radius:{z}px;background:#fff"></div>'+s(w*.24,z*.42,z*.72,'#475569','My Shop Website',600)
    o+=f'<div style="left:0;top:{z*1.7}px;width:{w}px;height:{h*.54}px;background:linear-gradient(120deg,#ff2d75,#ff8a3d)"></div>'+s(w*.06,h*.2,w*.092,'#fff',name,800)+s(w*.06,h*.36,w*.048,'#fff','Fresh Cakes Every Day',600)+f'<div style="left:{w*.06}px;top:{h*.48}px;width:{w*.3}px;height:{h*.12}px;border-radius:{h*.06}px;background:#fff"></div>'+s(w*.092,h*.497,w*.047,'#ff2d75','Order Now',800)+f'<img src="{uri(f"ic/{i}.webp")}" style="left:{w*.62}px;top:{h*.16}px;width:{w*.33}px">'
    for k,(a,b) in enumerate((('1f370','₹80'),('1f9c1','₹50'),('1f369','₹40'))):o+=f'<div style="left:{w*(.05+k*.31)}px;top:{h*.71}px;width:{w*.28}px;height:{h*.25}px;border-radius:12px;background:#f1f5f9"></div><img src="{uri(f"ic/{a}.webp")}" style="left:{w*(.065+k*.31)}px;top:{h*.735}px;width:{w*.13}px">'+s(w*(.21+k*.31),h*.79,w*.045,'#0f172a',b,800)
    return B(x,y,w,h,'#fff',r,18,'',o)
def card(x,y,w,i,lab,r=0,c='#fff'):
    z=w*.13;return B(x,y,w,w*.95,c,r,30,'',f'<img src="{uri(f"ic/{i}.webp")}" style="left:{w*.22}px;top:{w*.08}px;width:{w*.56}px">'+s(0,w*.7,min(z,w*1.5/max(6,len(lab))),'#111827',lab,800,'width:100%;text-align:center;'))
def arr(x0,y0,x1,y1,c='#ffe600',w=34,bend=60):
    """a fat arrow with a dark rim, a little bent"""
    import math;mx,my=(x0+x1)/2,(y0+y1)/2;d=math.hypot(x1-x0,y1-y0) or 1;cx,cy=mx-(y1-y0)/d*bend,my+(x1-x0)/d*bend;a=math.atan2(y1-cy,x1-cx);k=w*1.9
    P=' '.join(f'{x1+k*math.cos(a+q)*(1 if q==0 else .95):.0f},{y1+k*math.sin(a+q)*(1 if q==0 else .95):.0f}' for q in(0,2.3,-2.3));g=lambda c,e:f'<path d="M{x0} {y0}Q{cx} {cy} {x1} {y1}" fill="none" stroke="{c}" stroke-width="{w+e}" stroke-linecap="round"/><polygon points="{P}" fill="{c}" stroke="{c}" stroke-width="{e}" stroke-linejoin="round"/>'
    return f'<svg width="1280" height="1920" style="left:0;top:0;overflow:visible">{g("#0b0b14",20)}{g(c,1)}</svg>'
def thing(q,x,y,w,r):
    k=q[0]
    if k=='sheet':return sheet(x,y,w,q[1],r,q[2] if len(q)>2 else 'Orders')
    if k=='bill':return bill(x,y,w,q[1],q[2],q[3],r)
    if k=='chat':return chat(x,y,w,q[1],q[2],q[3],r)
    if k=='ring':return ring(x,y,w,q[1],r)
    if k=='site':return site(x,y,w,q[1],q[2],r)
    if k=='post':return post(x,y,w,q[1],q[2],r)
    return card(x,y,w,q[1],q[2],r)
SZ=dict(sheet=(560,.80),bill=(430,1.05),chat=(330,1.75),ring=(330,1.75),post=(430,1.05),card=(350,.95),site=(560,.72))
def back(q,W,Hh):
    a,b,c=q['g'];d=T.decor(dict(v=q['v']),'#fff',.22).replace('left:0;top:0;',f'left:0;top:0;transform-origin:0 0;transform:scale({max(W/1280,Hh/720):.2f});')
    return f'<div style="left:0;top:0;width:{W}px;height:{Hh}px;background:linear-gradient({[160,200,20][q["v"]%3]}deg,{a},{b} 55%,{c})"></div>{d}'
Y,K='linear-gradient(180deg,#fffbd0,#ffe600 55%,#ffb300)','#0b0b14'
def link(q):
    """wide: words above, thing -> thing below"""
    L=q['l'];A,Z=q['pair'];wa,wz=SZ[A[0]],SZ[Z[0]];o=back(q,1280,720)+t(40,2,1200,120,L[0],'#fff',K,14,0,0,'center')+t(40,134,1200,158,L[-1],Y,'#7a0016',16,0,-3,'center')
    f=lambda z:min(z[0],400/z[1]);a,b=f(wa),f(wz);a=min(a,470);return o+thing(A,70,308,a,-3)+thing(Z,1280-b-(210 if Z[0] in('chat','ring') else 70 if Z[0] in('bill','site') else 200),308,b,3)+arr(70+a+20,500,1280-b-(210 if Z[0] in('chat','ring') else 70 if Z[0] in('bill','site') else 200)-90,500,w=30,bend=-50)
T.link=link;T.FSET['link']=['AN,AT','BL,BT','AN,mukta','AN,cata']
def chpill(q,y):return f'<div style="left:0;top:{y}px;width:1080px;display:flex;justify-content:center"><span style="background:{q["p"]};color:#10101c;font:800 50px/1 Anek,AT;padding:22px 44px;border-radius:60px;box-shadow:0 8px 18px #0008">{Q(q["cat"])}</span></div>'
BOT=[0]
def words(q,y,h1=190,h2=250,w=1000):
    L=q['l'];x=(1080-w)/2;W=L[-1].split();BOT[0]=y+h1+h2+20
    if len(L[-1])>13 and len(W)>1:
        BOT[0]=y+h1+h2*1.7+30;m=min(range(1,len(W)),key=lambda i:abs(len(' '.join(W[:i]))-len(' '.join(W[i:]))));return t(x,y,w,h1,L[0],'#fff',K,18,0,0,'center')+t(x,y+h1,w,h2*.86,' '.join(W[:m]),q['hot'],q['rim'],18,-2,0,'center')+t(x,y+h1+h2*.84,w,h2*.86,' '.join(W[m:]),q['hot'],q['rim'],18,-2,0,'center')
    return t(x,y,w,h1,L[0] if len(L)>1 else '','#fff',K,18,0,0,'center')+t(x,y+h1,w,h2,L[-1],q['hot'],q['rim'],20,-2,0,'center')
shotV=lambda f,y,h,ex='':f'<img src="{uri(f)}" style="left:0;top:{y}px;width:1080px;height:{h}px;object-fit:cover;filter:saturate(1.35) contrast(1.08);{ex}">'
def v_link(q):
    A,Z=q['pair'];o=back(q,1080,1920)+chpill(q,230)+words(q,330);y=BOT[0]+20;tallz=Z[0] in('chat','ring');a=min(SZ[A[0]][0]*1.5,(400 if y>900 else 460)/SZ[A[0]][1],700);b=min(480 if tallz else 620,(1640-y-(0 if tallz else a*SZ[A[0]][1]*.75))/SZ[Z[0]][1])
    if tallz:a=min(a,1080-b-130);yz=y+10
    else:a=min(a,540);b=min(470,(1660-y-a*SZ[A[0]][1]*.86)/SZ[Z[0]][1]);yz=y+a*SZ[A[0]][1]*.86
    y1=yz+b*SZ[Z[0]][1]*(.72 if tallz else .5);return o+thing(A,50,y,a,-3)+thing(Z,1080-b-50,yz,b,3)+arr(50+a*.45,y+a*SZ[A[0]][1]+40,1080-b-140,y1,bend=70)
def v_full(q):return shotV(q['shot'],0,1920)+'<div style="inset:0;background:linear-gradient(180deg,#000b,#0003 26%,#0000 48%,#000d 78%)"></div>'+chpill(q,250)+words(q,1010)
def v_split(q):
    a,b,c=q['g'];return shotV(q['shot'],780,1140)+f'<svg width="1080" height="1920" style="left:0;top:0"><polygon points="0,0 1080,0 1080,860 0,1010" fill="{a}"/><polygon points="0,1010 1080,860 1080,890 0,1040" fill="#ffe600"/></svg>'+chpill(q,250)+words(q,370,200,260)
def v_round(q):
    w=words(q,330,180,230);return back(q,1080,1920)+f'<div style="left:130px;top:{BOT[0]+10}px;width:820px;height:820px;border-radius:50%;overflow:hidden;border:18px solid {q["p"]};box-shadow:0 0 70px #000a"><img src="{uri(q["shot"])}" style="left:0;top:0;width:100%;height:100%;object-fit:cover;filter:saturate(1.35)"></div>'+chpill(q,230)+w
def v_news(q):
    a,b,c=q['g'];return shotV(q['shot'],0,1030)+f'<div style="left:0;top:960px;width:1080px;height:960px;background:linear-gradient(160deg,{a},{c})"></div>'+T.decor(dict(v=q['v']),'#fff',.14).replace('left:0;top:0;','left:0;top:960px;')+T.rough(-20,905,1120,120,'#ffe600',-2,q['v'],14)+t(60,915,960,96,q['cat'],'#16101a','#fff',0,-2,0,'center',sh='none')+words(q,1040,190,250)
def v_photo(q):
    w=words(q,330,185,240);return back(q,1080,1920)+f'<div style="left:110px;top:{BOT[0]+50}px;width:860px;height:760px;background:#fff;transform:rotate({[-4,3,-2][q["v"]%3]}deg);box-shadow:0 24px 50px #000b"><img src="{uri(q["shot"])}" style="left:26px;top:26px;width:808px;height:640px;object-fit:cover;filter:saturate(1.3)"></div>'+T.rough(430,BOT[0]+12,240,80,'#ffe600cc',-5,3,8)+chpill(q,230)+w
STY=[v_full,v_split,v_round,v_news,v_photo]
G=dict(fintech=[['#0a1c6a','#1546c9','#05103a'],['#7a0024','#d61f3d','#2b0010'],['#04532f','#0e9f5a','#012214']],gtc=[['#2a00a8','#7b1fe0','#ff1f8f'],['#003b8f','#0073ff','#00c99a'],['#5a0060','#d6008f','#ff8a00']],wallet=[['#045c39','#12a366','#02301e'],['#0d2a6b','#2f6be0','#071535'],['#7a2b00','#e8661b','#2b0e00']],vazhi=[['#5a1206','#a8351a','#2a0702'],['#0f3d1e','#2a7a3d','#06200e'],['#4a2a02','#a86a12','#1f1000']],nattu=[['#0b4fb3','#1f86ff','#062a66'],['#0f8f4a','#28c76f','#04401f'],['#a83a00','#ff7a1a','#4a1500']],kalam=[['#02222e','#0a5a72','#010a10'],['#1d0b3a','#4a2a8f','#090214'],['#3a0505','#8f1414','#120101']])
HOT=dict(fintech=(Y,'#3a0010'),gtc=(Y,'#2a0060'),wallet=(Y,'#02301e'),vazhi=('linear-gradient(180deg,#fff6c8,#ffd257 55%,#e09a10)','#3a0c02'),nattu=(Y,'#06224f'),kalam=('linear-gradient(180deg,#ff7a6a,#e01010)','#ffffff'))
def page(q):
    return T._page(dict(q,style=q['style'])).replace('width:1280px;height:720px;overflow',f'width:{q["W"]}px;height:{q["Hh"]}px;overflow',1)
def draw(q,out):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport=dict(width=q['W'],height=q['Hh']));g.set_content(page(q));g.wait_for_function("document.title=='ok'",timeout=60000);g.wait_for_timeout(200);g.screenshot(path=out,type='jpeg',quality=92);b.close()
for z in STY+[v_link]:setattr(T,z.__name__,z);T.FSET[z.__name__]=['AN,AT','BL,BT','AN,mukta','AN,cata','SL,ST']
def wide(c,n,L,root):
    """the thumbnail 'link' of a number that has a pair in plan/links.json (tools/autothumb.py asks here first)"""
    f=root+'/plan/links.json';pr=(json.load(open(f,encoding='utf8')) if os.path.exists(f) else {}).get(f'{c}_{n}')
    return dict(style='link',l=L,pair=pr,g=G[c][n%3],v=n+list(G).index(c)*3) if pr else None
def cover(key,root):
    ch=key.split('_')[0];m=re.search(r'cover:(\{.*?\})\}\);',open(f'{H}/au/{key}.js',encoding='utf8').read());o=json.loads(m[1]);n=int(re.sub(r'\D','',key)[:3] or 0);h=sum(map(ord,key))
    f=root+'/plan/links.json';P=json.load(open(f,encoding='utf8')) if os.path.exists(f) else {};pr=P.get(f'{ch}_{n}');v=n*2+h%3+list(G).index(ch)*3
    shot=next((x for x in(f'{root}/art/thumb/{ch}_{n}.jpg',f'{H}/bgs/{o.get("pic")}.jpg') if o.get('pic') is not None and os.path.exists(x)),None)
    st='v_link' if pr and (h%2 or not shot) else STY[v%5].__name__ if shot else None
    if not st:return print('cover: the old way, no picture')
    hot,rim=HOT[ch];q=dict(style=st,W=1080,Hh=1920,l=o['l'],cat=o['cat'],p=o['p'],g=G[ch][(n+h)%3],v=v,shot=shot,pair=pr,hot=hot,rim=rim);draw(q,f'{H}/logo/tall_{key}.jpg');j=f'{H}/au/{key}.js';x=open(j,encoding='utf8').read();open(j,'w',encoding='utf8').write(x.replace('cover:{','cover:{"img":"logo/tall_'+key+'.jpg",',1));print('cover',key,st)
if __name__=='__main__':
    try:cover(sys.argv[1],sys.argv[2])
    except Exception as e:print('cover: the old way,',repr(e)[:200])
