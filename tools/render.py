"""render.py <channel/number> [stills]: draws the whole video from the script, the voice files and the pictures.
voice: work/<id>/voice/<id>_NNN.wav (without them the length is estimated, for trial pictures)
out:   work/<id>/<id>.mp4      stills: one picture per line on work/<id>/sheet_*.jpg"""
import sys,os,re,json,math,subprocess,wave,functools
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
import speak as S
R=os.path.dirname(S.H);W,H,FPS=1920,1080,30
LOOK=json.load(open(R+'/art/looks.json'))
cv2.setNumThreads(1)
# ---------------------------------------------------------------- timing
def plan(k):
    c,n=k.split('/');vid=c+n;d=f'{R}/work/{vid}';L=[];t=.5;sc=-1;i=0;gap=0;new=0
    for q in S.script(f'{R}/scripts/{k}.txt'):
        if q[0]=='scene':sc+=1;name,pic=q[1],q[2];new=1
        elif q[0]=='gap':gap+=1
        else:
            i+=1;f=f'{d}/voice/{vid}_{i:03d}.wav'
            if L:t+=max(1.0*(gap>0),.55 if new else .28)
            if os.path.exists(f):w=wave.open(f);ln=w.getnframes()/w.getframerate()
            else:f=None;ln=S.syl(S.speak(q[1]))/6+.25
            L.append(dict(i=i,t=t,len=ln,wav=f,say=q[1],cap=q[2],vis=q[3],scene=sc,name=name,pic=pic,gap=gap>0,new=new));t+=ln;gap=new=0
    for a,b in zip(L,L[1:]):a['end']=b['t']-.06
    L[-1]['end']=t+2.6;return dict(id=vid,ch=c,dir=d,lines=L,dur=t+2.6)
# ---------------------------------------------------------------- text
@functools.lru_cache(None)
def font(z,w=700):f=ImageFont.truetype(R+'/art/fonts/AnekTamil-Variable.ttf',z,layout_engine=ImageFont.Layout.RAQM);f.set_variation_by_axes([w,100]);return f
def width(s,z,w=700):return font(z,w).getlength(s)
def wrap(s,z,mx,w=700):
    o=[]
    for x in s.split():
        if o and width(o[-1]+' '+x,z,w)<=mx:o[-1]+=' '+x
        else:o.append(x)
    return o
def fit(s,mx,rows,z0,z1=44,w=700):
    for z in range(z0,z1-1,-4):
        l=wrap(s,z,mx,w)
        if len(l)<=rows and all(width(q,z,w)<=mx for q in l):return z,l
    return z1,wrap(s,z1,mx,w)
hexc=lambda s:tuple(int(s[i:i+2],16) for i in(1,3,5))
class Layer:
    """a small picture with transparency, placed on the frame; premultiplied, BGR"""
    def __init__(s,im,x,y):
        a=np.asarray(im).astype(np.float32);al=a[...,3:]/255;s.c=(a[...,2::-1]*al).astype(np.uint8);s.a=cv2.merge([a[...,3].astype(np.uint8)]*3);s.x,s.y=int(x),int(y)
    def put(s,f,op=1.,dx=0,dy=0,wipe=1.):
        x,y=s.x+int(dx),s.y+int(dy);h,w=s.c.shape[:2];w=int(w*wipe);x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
        if x1<=x0 or y1<=y0 or op<=.01:return
        c=s.c[y0-y:y1-y,x0-x:x1-x];a=s.a[y0-y:y1-y,x0-x:x1-x];r=f[y0:y1,x0:x1]
        if op<.995:c=cv2.convertScaleAbs(c,alpha=op);a=cv2.convertScaleAbs(a,alpha=op)
        cv2.add(cv2.multiply(r,255-a,scale=1/255),c,dst=r)
def canvas(w,h):return Image.new('RGBA',(int(w),int(h)),(0,0,0,0))
def words(s,z,fill,hot,shadow=True,w=700):
    """one row of text; numbers and marks in the highlight colour"""
    P=20;asc=int(z*1.45);im=canvas(width(s,z,w)+2*P+8,asc+2*P);x=P;f=font(z,w);ar='→' in s
    if shadow:
        a=Image.new('L',im.size,0);ImageDraw.Draw(a).text((P+2,P+4),s.replace('→',' '),font=f,fill=210);a=cv2.GaussianBlur(np.asarray(a),(0,0),6);sh=np.zeros((*a.shape,4),np.uint8);sh[...,3]=np.minimum(255,a.astype(int)*1.3).astype(np.uint8);im=Image.fromarray(sh)
    d=ImageDraw.Draw(im)
    for j,q in enumerate(re.split(r'(\s+)',s)):
        if q=='→':
            m=x+f.getlength(q)/2;yy=P+z*.72;r_=z*.30;lw=max(4,int(z*.1));d.line([(m-r_,yy),(m+r_,yy)],fill=hot,width=lw);d.line([(m+r_*.25,yy-r_*.7),(m+r_,yy),(m+r_*.25,yy+r_*.7)],fill=hot,width=lw,joint='curve');x+=f.getlength(q);continue
        hot_=bool(re.search(r'[0-9₹%!?]',q));d.text((x,P),q,font=f,fill=hot if hot_ else fill);x+=f.getlength(q)
    return im
def rbox(w,h,r,fill,line=None,lw=0):
    q=3;im=canvas(w*q,h*q);ImageDraw.Draw(im).rounded_rectangle((0,0,w*q-1,h*q-1),r*q,fill=fill,outline=line,width=lw*q);return im.resize((int(w),int(h)),Image.LANCZOS)
def mark(kind,z,col):
    q=4;Z=z*q;im=canvas(Z,Z);d=ImageDraw.Draw(im);d.ellipse((0,0,Z-1,Z-1),fill=col);wt=(255,255,255,255);l=int(Z*.11)
    def ln(p):
        d.line([(x*Z,y*Z) for x,y in p],fill=wt,width=l,joint='curve')
        for x,y in p:d.ellipse((x*Z-l/2,y*Z-l/2,x*Z+l/2,y*Z+l/2),fill=wt)
    if kind=='tick':ln([(.27,.53),(.44,.69),(.74,.34)])
    elif kind=='down':ln([(.5,.26),(.5,.72)]);ln([(.31,.54),(.5,.73),(.69,.54)])
    elif kind=='warn':ln([(.5,.24),(.5,.56)]);r=l*.68;d.ellipse((.5*Z-r,.75*Z-r,.5*Z+r,.75*Z+r),fill=wt)
    elif kind=='eq':ln([(.29,.41),(.71,.41)]);ln([(.29,.61),(.71,.61)])
    else:
        f=font(int(Z*(.62 if len(kind)<2 else .5)),800);d.text((Z/2,Z*.555),kind,font=f,fill=wt,anchor='mm')
    return im.resize((z,z),Image.LANCZOS)
clean=lambda s:s.replace('≠',' is not ').replace('✓','').replace('✗','').replace('  ',' ').strip()
E_=lambda x:0 if x<=0 else 1 if x>=1 else 1-(1-x)**3
class Item:
    def __init__(s,im,x,y,a,kind='up',snd=None):s.l=Layer(im,x,y);s.a=a;s.k=kind;s.snd=snd
    def draw(s,f,t,out=1.):
        p=E_((t-s.a)/.42)
        if p<=0:return
        if s.k=='wipe':s.l.put(f,out,wipe=min(1,max(.02,(t-s.a)/.9)))
        elif s.k=='left':s.l.put(f,p*out,dx=-46*(1-p))
        else:s.l.put(f,p*out,dy=34*(1-p))
# ---------------------------------------------------------------- what stands on the screen for a line
class Card:
    def __init__(s,ln,lk,keep=()):
        s.items=[];s.calc=None;L=ln['len'];v=ln['vis'];c=clean(ln['cap']);lk_=lk;x0,MX=lk['x'],lk['width'];W1='#ffffff';hot,ac=lk['hot'],lk['accent'];add=lambda *a,**k:s.items.append(Item(*a,**k))
        m=re.match(r'calc:(.+)',v)
        if m and re.search(r'[*/+\-−]',m[1]):s.calc=Calc(ln,m[1],c,lk);return
        def head(t,y,a,z0=116,rows=4,w=800,mx=MX,x=x0):
            z,r=fit(t,mx,rows,z0,48,w)
            for j,q in enumerate(r):add(words(q,z,W1,hot,w=w),x-20,y-20+j*z*1.16,a+j*.12)
            return len(r)*z*1.16
        def size(t,z0,rows,mx=MX,w=800):z,r=fit(t,mx,rows,z0,48,w);return len(r)*z*1.16
        def rowsof(T,badges,cur=None,starts=None):
            n=len(T);z0=74 if n<4 else 62;h=[max(104 if n<5 else 88,size(t,z0,2,MX-150,700)+30) for t in T];tot=sum(h)+18*(n-1);y=(H-tot)/2+10
            for j,t in enumerate(T):
                a=starts[j] if starts else j*max(.25,L*.8/n);on=cur is None or j==cur;z,r=fit(t,MX-150,2,z0,44,700)
                b=rbox(MX+30,h[j],22,(*hexc(lk['panel']),232 if on else 150),(*hexc(ac),255) if on and cur is not None else None,4);add(b,x0-20,y,a,'left','tick' if a>=0 else None);bz=int(min(76,h[j]-22));add(mark(badges[j],bz,ac if on else lk['dim']),x0,y+(h[j]-bz)/2,a,'left')
                for q,g in enumerate(r):add(words(g,z,W1 if on else '#c9d3df',hot,False),x0+98-20,y-20+(h[j]-len(r)*z*1.08)/2-z*.02+q*z*1.08,a,'left')
                y+=h[j]+18
        q=re.match(r'list:(\d+)',v)
        if q and len(keep)>1:
            j=keep.index(ln['i']);T=ln['stack'][:j+1];rowsof([clean(t) for t in T],[str(a+ln['first']) for a in range(j+1)],j,[-9]*j+[0]);return
        if q:
            z=150;h=size(c,96,4);y=(H-h-z-30)/2;add(mark(q[1],z,ac),x0,y,0,'up','pop');head(c,y+z+34,.12,96);return
        Q=[t.strip() for t in re.split(r',\s+|\.\s+',c)]
        if len(Q)>1 and all(t.count('→')==1 for t in Q):rowsof(Q,['tick']*len(Q));return
        if v=='flow' or '→' in c:
            T=[t.strip() for t in c.split('→') if t.strip()]
            if len(T)>1:
                n=len(T);z0=78 if n<4 else 64;h=[size(t,z0,2,MX-60,700)+34 for t in T];ar=58;tot=sum(h)+(ar+16)*(n-1);y=(H-tot)/2
                for j,t in enumerate(T):
                    a=j*L*.78/n;z,r=fit(t,MX-60,2,z0,44,700);last=j==n-1;add(rbox(MX,h[j],24,(*hexc(ac if last else lk['panel']),240)),x0-6,y,a,'left','tick')
                    for g,u in enumerate(r):add(words(u,z,W1,'#ffffff' if last else hot,False),x0+26-20,y-20+(h[j]-len(r)*z*1.08)/2+g*z*1.08,a,'left')
                    y+=h[j]+8
                    if not last:add(mark('down',ar,lk['dim']),x0+30,y,a+L*.4/n,'up');y+=ar+8
                return
        if v.startswith('quiz'):
            o=re.split(r'(?:^|,?\s+)(?=[A-D]\s[A-Z0-9₹])',c);T=[t.strip() for t in o if re.match(r'[A-D]\s',t.strip())];qq=o[0].strip() if not re.match(r'[A-D]\s',o[0].strip()) else ''
            h=size(qq or c,88,3);y=(H-h-len(T)*112-(24 if T else 130))/2;y+=head(qq or c,y,0,88,3)+24
            for j,t in enumerate(T):
                a=L*(.45+.45*j/len(T));add(rbox(MX,96,20,(*hexc(lk['panel']),235)),x0-6,y,a,'left','tick');add(mark(t[0],70,ac),x0+8,y+13,a,'left');add(words(t[2:].strip(),62,W1,hot,False),x0+98-20,y-20+8,a,'left');y+=112
            if not T:add(mark('?',110,ac),x0,y,.3,'up','pop')
            return
        if v=='list':
            T=[t.strip() for t in re.split(r',\s+',c)]
            if 1<len(T)<=5:rowsof(T,[str(j+1) for j in range(len(T))] if 0 else ['tick']*len(T));return
        if v in('compare',) or v.startswith('compare'):
            T=[t.strip() for t in(c.split(' = ') if ' = ' in c else re.split(r',\s+',c))]
            if len(T)==2:
                h=[size(t,92,2,MX-60)+44 for t in T];y=(H-sum(h)-110)/2
                for j,t in enumerate(T):
                    a=0 if j==0 else L*.5;z,r=fit(t,MX-60,2,92,48,800);add(rbox(MX,h[j],26,(*hexc(lk['panel'] if j==0 else ac),238)),x0-6,y,a,'left','tick')
                    for g,u in enumerate(r):add(words(u,z,W1,hot if j==0 else '#ffffff',False,800),x0+26-20,y-20+(h[j]-len(r)*z*1.08)/2+g*z*1.08,a,'left')
                    y+=h[j]
                    if j==0:add(mark('eq' if ' = ' in c else 'vs',78,lk['dim']),x0+30,y+16,L*.4,'up');y+=110
                return
        if v in('tick','warn'):
            z=128;h=size(c,96,4);y=(H-h-z-30)/2;add(mark(v,z,lk['good'] if v=='tick' else lk['bad']),x0,y,0,'up','ding' if v=='tick' else 'warn');head(c,y+z+34,.1,96);return
        big=v=='big';T=[t.strip() for t in re.split(r'(?<=[.!?])\s+|,\s+(?=[A-Z₹0-9])',c) if t.strip()] if not re.search(r'\d,\d',c) or ', ' in c else [c]
        if len(T)>3 or any(len(t)<3 for t in T):T=[c]
        z0=132 if big else 100;zz=min(fit(t,MX,3 if len(T)<2 else 2,z0,48,800)[0] for t in T);h=sum(len(wrap(t,zz,MX,800))*zz*1.16+18 for t in T);y=(H-h)/2+30;add(rbox(96,10,5,(*hexc(ac),255)),x0,y-34,0,'left','swish' if big else None)
        for j,t in enumerate(T):
            a=.05+j*L*.7/len(T)
            for g,u in enumerate(wrap(t,zz,MX,800)):add(words(u,zz,W1,hot,w=800),x0-20,y-20,a+g*.12);y+=zz*1.16
            y+=18
    def draw(s,f,t,out):
        for i in s.items:i.draw(f,t,out)
# ---------------------------------------------------------------- the calculator on the wooden table
KEY=json.load(open(R+'/art/calc/keys.json'));K_={}
def kimg(n):
    if n not in K_:K_[n]=cv2.imread(f'{R}/art/calc/'+('base.jpg' if n==0 else f'k{n:02d}.jpg'))
    return K_[n]
def ind(v):
    s=f'{round(v,2):.2f}'.rstrip('0').rstrip('.');a,_,b=s.partition('.');neg=a.startswith('-');a=a.lstrip('-')
    if len(a)>3:h,a3=a[:-3],a[-3:];h=re.sub(r'(?<=\d)(?=(\d\d)+$)',',',h);a=h+','+a3
    return('-' if neg else '')+a+('.'+b if b else '')
class Calc:
    def __init__(s,ln,ex,cap,lk):
        s.lk=lk;s.us=lk.get('us');L=ln['len'];ex=ex.replace('−','-').split('=')[0];tok=re.findall(r'\d[\d.]*|[*/+\-()%]',ex);D={'*':'×','/':'÷','+':'+','-':'−','%':'%'};s.k=[]
        flat='(' not in tok and '%' not in tok
        for q in tok:
            if q in D:s.k.append(D[q])
            elif q[0].isdigit():
                i=0
                while i<len(q):
                    if q[i:i+2]=='00' and '.' not in q[:i]:s.k.append('00');i+=2
                    else:s.k.append(q[i]);i+=1
        s.k.append('=');dt=min(.22,max(.07,L*.62/len(s.k)));a0=min(.5,L*.08);n=len(s.k);s.at=[a0+j*dt for j in range(n)];s.at[-1]=max(s.at[-1],min(L*.8,s.at[-1]+.4));s.hold=min(.14,dt*.75);s.disp=[];cur='';acc=None;op=None
        try:val=eval(ex)
        except Exception:val=0
        # running value: products and divisions first is not needed, the scripts use simple chains; the last value is always the exact one
        def ap(a,o,b):return a+b if o=='+' else a-b if o=='−' else a*b if o=='×' else a/b if b else 0
        for j,q in enumerate(s.k):
            if q.isdigit() or q=='.':cur+=q;a,_,b=cur.partition('.');sh=s.f(float(a or 0))+('.'+b if '.' in cur else '')
            elif q=='=':sh=s.f(val);op=None
            else:
                if cur:acc=float(cur) if acc is None else ap(acc,op,float(cur));cur=''
                op=q;sh=s.f(acc if acc is not None else 0)
            s.disp.append((sh,'' if q=='=' else op or ''))
        c=cap;T=[]
        for part in re.split(r'→|,\s+',c):
            q=re.split(r'\s(?==\s)',part.strip());T+=[x.strip() for x in q if x.strip()]
        if not any('=' in x for x in T):T.append('= '+s.f(val))
        s.pad=[];n=len(T);xl,yt=KEY['padL'];mx=W-xl-130;rh=min(170,700/n);y=yt+90+(720-rh*n)/2
        for j,x in enumerate(T):
            z=min(int(rh*.62),96)
            while width(x,z,700)>mx and z>40:z-=4
            last=j==n-1;im=canvas(width(x,z,700)+60,z*1.6);ImageDraw.Draw(im).text((20,z*.1),x,font=font(z,700),fill='#c3261c' if last else '#1b2f6b');a=s.at[-1]+.12 if last else L*.05+(s.at[-1]-.2)*j/max(1,n-1)*.9
            s.pad.append((Item(im,xl+50,y+j*rh,a,'wipe'),last,width(x,z,700),z))
        s.L=L
    def f(s,v):
        if s.us:q=f'{round(v,2):,.2f}';return q.rstrip('0').rstrip('.')
        return ind(v)
    def draw(s,f,t,T):
        f[:]=kimg(0);d=[j for j,a in enumerate(s.at) if t>=a];j=d[-1] if d else None
        if j is not None and t<s.at[j]+s.hold:n,x,y=KEY['keys'][s.k[j]];p=kimg(n);h,w=p.shape[:2];f[y-h//2:y-h//2+h,x-w//2:x-w//2+w]=p
        sh,op=s.disp[j] if j is not None else('0','')
        s.lcd(sh,op).put(f)
        for it,last,w,z in s.pad:
            it.draw(f,t)
            if last and t>it.a+.8:
                u=E_((t-it.a-.8)/.5);cv2.ellipse(f,(int(it.l.x+20+w/2),int(it.l.y+z*.72)),(int(w/2+44),int(z*.78)),-1.5,-140,-140+375*u,(28,34,205),8,cv2.LINE_AA)
        z=1+.03*T;return z
    @functools.lru_cache(400)
    def lcd(s,sh,op):
        lx,ly=KEY['lcdL'];rx=KEY['lcdR'][0];im=canvas(rx-lx,150);d=ImageDraw.Draw(im);z=104
        while width(sh,z,600)>rx-lx-60:z-=4
        d.text((rx-lx-20,92),sh,font=font(z,600),fill='#17210f',anchor='rm')
        if op:d.text((14,28),op,font=font(46,700),fill='#17210f',anchor='lm')
        return Layer(im,lx,ly-70)
# ---------------------------------------------------------------- picture and camera
YY,XX=np.mgrid[0:H,0:W].astype(np.float32)
@functools.lru_cache(None)
def walk(seed=11,n=400):
    g=np.random.default_rng(seed);v=50.;o=[]
    for i in range(n):
        a=v;st=g.normal(0,2.6,8)+(50-v)*.012+np.sin(i/9)*.35;p=v+np.cumsum(st)*.62;p=np.clip(p,8,92);v=float(p[-1]);o.append((a,p))
    return o
def chart(t,w=1200,h=675):
    """an invented price chart that keeps moving, one candle every 1.6 s"""
    f=np.full((h,w,3),(40,22,12),np.uint8);C=walk();k=34+int(t/1.6);u=(t/1.6)%1;n=34;cw=(w-90)/n;vis=C[k-n+1:k+1];lo=min(min(a,p.min()) for a,p in vis)-4;hi=max(max(a,p.max()) for a,p in vis)+4;Y=lambda v:int(90+(hi-v)/(hi-lo)*(h-140))
    for i in range(6):cv2.line(f,(0,100+i*105),(w,100+i*105),(74,46,30),2)
    M=[]
    for i,(a,p) in enumerate(vis):
        q=p if i<n-1 else p[:max(1,int(u*8)+1)];c=q[-1] if i<n-1 or len(q)<2 else q[-2]+(q[-1]-q[-2])*((u*8)%1);x=int(20+i*cw-(u*cw if k>n else 0));col=(146,204,38) if c>=a else (78,88,240);xm=int(x+cw*.36);cv2.line(f,(xm,Y(max(a,q.max()))),(xm,Y(min(a,q.min()))),col,3,cv2.LINE_AA);y0,y1=sorted((Y(a),Y(c)));cv2.rectangle(f,(x,y0),(int(x+cw*.72),max(y1,y0+3)),col,-1);M.append(c)
    P=[[int(20+i*cw+cw*.36),Y(np.mean(M[max(0,i-6):i+1]))] for i in range(n)];cv2.polylines(f,[np.array(P)],False,(70,200,255),3,cv2.LINE_AA);y=Y(M[-1]);cv2.line(f,(0,y),(w,y),(190,190,190),1,cv2.LINE_AA);cv2.putText(f,'SAMPLE CHART',(24,52),cv2.FONT_HERSHEY_DUPLEX,1.1,(235,215,190),2,cv2.LINE_AA);return f
class Photo:
    live=None
    def at(s,t):
        if not s.live:return s.im
        q=np.float32(s.live);x0,y0=np.floor(q.min(0)).astype(int)-2;x1,y1=np.ceil(q.max(0)).astype(int)+2;x0,y0=max(0,x0),max(0,y0);c=chart(t);h,w=c.shape[:2];M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),q-np.float32([x0,y0]))
        a=cv2.warpPerspective(c,M,(x1-x0,y1-y0),flags=cv2.INTER_AREA);m=cv2.warpPerspective(np.full((h,w,3),255,np.uint8),M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR);o=s.im.copy();r=o[y0:y1,x0:x1];cv2.add(cv2.multiply(r,255-m,scale=1/255),a,dst=r);return o
    def __init__(s,p):
        s.im=cv2.imread(p+'.jpg')
        if s.im is None:raise SystemExit('no picture '+p)
        s.im=cv2.resize(s.im,(W,H),interpolation=cv2.INTER_AREA) if s.im.shape[1]!=W else s.im;q=cv2.imread(p+'_d.png',0)
        if q is None:s.q=np.full((H,W),.4,np.float32)
        else:q=q.astype(np.float32)/255;q=np.clip(q/(np.percentile(q,99.5)+1e-3),0,1);q=cv2.GaussianBlur(cv2.dilate(q,np.ones((5,5))),(0,0),7);s.q=cv2.resize(q,(W,H))
    def view(s,z,cx,cy,sx,sy=0,t=0):
        """zoom z round (cx,cy); sx, sy: sideways shift that near things feel more"""
        x=cv2.scaleAdd(s.q,sx,XX*(1/z)+(cx-cx/z)-sx*.4) if sx else XX*(1/z)+(cx-cx/z);y=YY*(1/z)+(cy-cy/z)
        if sy:y=cv2.scaleAdd(s.q,sy,y)
        return cv2.remap(s.at(t),x.astype(np.float32),y.astype(np.float32),cv2.INTER_LINEAR if z<1.12 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
SHOT=[(1.05,1.12,-1,960),(1.19,1.11,1,1000),(1.06,1.16,.6,1100),(1.22,1.14,-1,1060),(1.05,1.12,1,800)]
class Film:
    def __init__(s,k):
        s.p=plan(k);s.lk=LOOK[s.p['ch']];L=s.p['lines'];s.art=f"{R}/art/{s.p['ch']}/";s.ph={}
        for l in L:l['photo']=s.pick(l)
        # numbered lines that follow each other share one growing list
        g=[]
        for a,l in enumerate(L):
            m=re.match(r'list:(\d+)',l['vis']);n=int(m[1]) if m else None
            if n and g and g[-1][1]==n-1 and g[-1][0]==a-1:g.append((a,n))
            else:s.group(L,g);g=[(a,n)] if n else []
        s.group(L,g);s.cards={};s.shots=[];a=0
        while a<len(L):   # a new camera shot at least every ~11 seconds, always at the start of a line
            b=a
            while b+1<len(L) and L[b+1]['photo']==L[a]['photo'] and L[b+1]['t']+L[b+1]['len']-L[a]['t']<11 and not L[b+1]['new']:b+=1
            j=len(s.shots);s.shots.append((L[a]['t']-.25 if a else 0,L[b]['end']+.3,L[a]['photo'],SHOT[j%len(SHOT)]));a=b+1
        g=np.clip((lkx:=np.arange(W,dtype=np.float32)/W),0,1);u=np.clip((g-.40)/.32,0,1);u=u*u*(3-2*u);d=.20+.80*u;v=1-.22*np.clip(np.abs(np.arange(H)/H-.5)*2-.55,0,1)/.45
        t=np.array(hexc(s.lk['tint'])[::-1],np.float32)/255;s.grad=np.clip((d[None,:,None]*v[:,None,None])*255,0,255).astype(np.uint8).repeat(3,2);s.tint=((1-d)[None,:,None]*t*255*np.ones((H,1,1))).astype(np.uint8)
        im=canvas(420,70);D=ImageDraw.Draw(im);D.text((400,34),s.lk['name'],font=font(34,700),fill=(255,255,255,225),anchor='rm');s.tag=Layer(im,W-450,26)
    def group(s,L,g):
        if len(g)>1:
            I=[L[a]['i'] for a,_ in g];C=[L[a]['cap'] for a,_ in g]
            for a,n in g:L[a].update(keep=I,stack=C,first=g[0][1])
    def pick(s,l):
        for k,v in s.lk['say'].items():
            if re.search(k,l['cap']):return v
        for k,v in s.lk['pics'].items():
            if re.search(k,l['pic'],re.I) or re.search(k,l['name'],re.I):return v
        return s.lk['default']
    def photo(s,n):
        if n not in s.ph:
            if len(s.ph)>3:s.ph.pop(next(iter(s.ph)))
            s.ph[n]=Photo(s.art+n);s.ph[n].live=s.lk.get('screens',{}).get(n)
        return s.ph[n]
    def card(s,l):
        if l['i'] not in s.cards:
            if len(s.cards)>3:s.cards.pop(next(iter(s.cards)))
            s.cards[l['i']]=Card(l,{**s.lk,'width':s.lk.get('widths',{}).get(l['photo'],s.lk['width'])},l.get('keep',()))
        return s.cards[l['i']]
    def scene(s,j,t):
        a,b,n,(z0,z1,d,cx)=s.shots[j];u=(t-a)/max(6,b-a);u=min(1.05,u);return s.photo(n).view(z0+(z1-z0)*u,cx,560,d*30*(2*u-1),5*math.sin(t*.7),t)
    def frame(s,t):
        L=s.p['lines'];n=max([0]+[i for i,l in enumerate(L) if t>=l['t']-.12]);l=L[n];lt=t-l['t']+.05;c=s.card(l)
        if c.calc:
            f=np.empty((H,W,3),np.uint8);c.calc.draw(f,lt,lt/max(4,l['len']));z=1+.02*min(1,lt/max(4,l['len']));f=cv2.warpAffine(f,np.float32([[z,0,W*(1-z)/2],[0,z,H*(1-z)/2]]),(W,H),flags=cv2.INTER_LINEAR)
        else:
            j=max([0]+[i for i,q in enumerate(s.shots) if t>=q[0]]);f=s.scene(j,t);q=(t-s.shots[j][0])/.3
            if j and q<1 and not s.card(L[max(0,n-1)]).calc:f=cv2.addWeighted(f,q,s.scene(j-1,t),1-q,0)
            f=cv2.add(cv2.multiply(f,s.grad,scale=1/255),s.tint);out=min(1,max(0,(l['end']+.12-t)/.16)) if n<len(L)-1 and not (L[n+1].get('keep') and L[n+1]['keep']==l.get('keep')) else 1
            c.draw(f,lt,out);s.tag.put(f)
        x=int(W*t/s.p['dur']);f[H-8:,:]=cv2.convertScaleAbs(f[H-8:,:],alpha=.35);f[H-8:,:x]=hexc(s.lk['accent'])[::-1]
        if t<.3:f=cv2.convertScaleAbs(f,alpha=t/.3)
        if t>s.p['dur']-.7:f=cv2.convertScaleAbs(f,alpha=max(0,(s.p['dur']-t)/.7))
        return f
    def sounds(s):
        o=[];L=s.p['lines']
        for i,l in enumerate(L):
            c=s.card(l)
            if l['new'] and i:o.append(('whoosh',l['t']-.35,.5))
            if c.calc:o+=[('key',l['t']+a-.05,.7) for a in c.calc.at]+[('ding',l['t']+c.calc.pad[-1][0].a+.75,.7)]
            else:o+=[(x.snd,l['t']+x.a-.03,.6) for x in c.items if x.snd and x.a>=0]
        return o
def encode(k,a,b,out):
    F=Film(k);p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-threads','2',out+'.tmp.mp4'],stdin=subprocess.PIPE)
    for i in range(a,b):p.stdin.write(F.frame(i/FPS)[...,::-1].tobytes())
    p.stdin.close();assert p.wait()==0;os.replace(out+'.tmp.mp4',out)
if __name__=='__main__':
    k=sys.argv[1];F=Film(k);P=F.p;os.makedirs(P['dir'],exist_ok=True)
    if len(sys.argv)>2 and sys.argv[2]=='stills':
        only=[int(x) for x in sys.argv[3:]];L=[l for l in P['lines'] if not only or l['i'] in only];T=[]
        for l in L:T.append(cv2.resize(F.frame(l['t']+l['len']*.97),(640,360),interpolation=cv2.INTER_AREA))
        for a in range(0,len(T),24):
            q=T[a:a+24];q+=[np.zeros_like(T[0])]*(-len(q)%3);cv2.imwrite(f"{P['dir']}/sheet_{a//24}.jpg",np.vstack([np.hstack(q[i:i+3]) for i in range(0,len(q),3)]),[1,88])
        print(len(T),'lines',round(P['dur']/60,2),'min',len(F.shots),'shots')
    else:
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];encode(k,a,b,o)
