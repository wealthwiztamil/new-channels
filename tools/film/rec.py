"""rec.py: a film out of real screens. Rec collects pictures of the page after every key; film() moves the camera over them, sets words below and writes the mp4."""
import cv2,numpy as np,subprocess,os,json,asyncio
F=30;W,H=1920,1080
class Rec:
    def __init__(s,name,src):s.name=name;s.src=src;s.L=[];s.cap='';s.foc=None;s.ev=[];s.t=0;os.makedirs(f'shot/{name}',exist_ok=True)
    def add(s,img,n,snd=None):
        """img: jpg/png bytes; n: how many film frames it stays"""
        p=f'shot/{s.name}/{len(s.L):05d}.jpg';open(p,'wb').write(img)
        if snd:s.ev.append((s.t/F,snd))
        s.L.append((p,n,s.foc,s.cap));s.t+=n
    def press(s,*keys,say='press பண்ணுங்க',n=54):
        """the same screen stays, big keys in the middle: come in, go down, come up"""
        p=s.L[-1][0];k=(keys,say);s.ev.append((s.t/F+n*.5/F,'press'));s.L.append((p,n,s.foc,s.cap,k));s.t+=n
    def card(s,html,n=90):p=s.L[-1][0];s.L.append((p,n,s.foc,s.cap,(None,html)));s.ev.append((s.t/F,'pop'));s.t+=n
    def hold(s,n):p=s.L[-1][0];s.L.append((p,n,s.foc,s.cap));s.t+=n
def words(C,chip,col):
    from playwright.sync_api import sync_playwright
    FF=''.join(f"@font-face{{font-family:M;font-weight:{w};src:url(file:///home/claude/v3/fonts/mukta-{l}-{w}.woff2);{u}}}" for w in(700,800) for l,u in(('tamil','unicode-range:U+0B80-0BFF,U+200C-200D'),('latin','')))
    o={}
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);g=b.new_page(viewport=dict(width=W,height=110))
        open('/tmp/cap.html','w').write('<meta charset=utf-8>');g.goto('file:///tmp/cap.html')
        for c in dict.fromkeys(C):
            if not c:continue
            import re
            h=re.sub(r'\*(.+?)\*',rf'<b style="color:{col}">\1</b>',c)
            g.set_content(f"<style>{FF}body{{margin:0;background:transparent;font:800 58px M,sans-serif;color:#fff;text-align:center;line-height:110px;white-space:nowrap;text-shadow:0 3px 10px #000a}}</style>{h}");g.evaluate('document.fonts.ready');g.wait_for_timeout(120)
            o[c]=cv2.imdecode(np.frombuffer(g.screenshot(omit_background=True),np.uint8),-1).astype(np.float32)
        g.set_viewport_size(dict(width=900,height=70));g.set_content(f"<style>{FF}body{{margin:0;font:800 34px M;color:#111;line-height:62px}}span{{background:{col};border-radius:12px;padding:6px 22px}}</style><span>{chip}</span>");g.wait_for_timeout(150)
        o['#']=cv2.imdecode(np.frombuffer(g.screenshot(omit_background=True),np.uint8),-1).astype(np.float32);b.close()
    return o
def keys(K,col):
    """pictures of every press: up and down"""
    from playwright.sync_api import sync_playwright
    FF=''.join(f"@font-face{{font-family:M;font-weight:{w};src:url(file:///home/claude/v3/fonts/mukta-{l}-{w}.woff2);{u}}}" for w in(700,800) for l,u in(('tamil','unicode-range:U+0B80-0BFF,U+200C-200D'),('latin','')))
    o={}
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);g=b.new_page(viewport=dict(width=1400,height=520));g.goto('file:///tmp/cap.html')
        for k in K:
            ks,say=k;P=[]
            for d in((0,1) if ks else (0,)):
                if ks:
                    dy=16 if d else 0
                    q=('<i>→</i>' if ks[0]=='Insert' else '<i>+</i>').join(f'<span class="k" style="transform:translateY({dy}px);box-shadow:0 {24-dy}px 0 {"#b9c0cc" if not d else col},0 {40-dy}px 40px #0009;{"background:"+col if d else ""}">{t}</span>' for t in ks);h=f'<div class=r>{q}</div><div class=s>{say}</div>'
                else:h=f'<div class=cd>{say}</div>'
                g.set_content(f"<style>{FF}*{{box-sizing:border-box}}body{{margin:0;height:520px;background:transparent;font:800 60px M;display:flex;flex-direction:column;align-items:center;justify-content:center}}.r{{display:flex;align-items:center;gap:26px}}.k{{min-width:170px;height:170px;padding:0 44px;border-radius:30px;background:linear-gradient(#fff,#e9edf4);color:#15181f;font-size:84px;display:grid;place-items:center;border:3px solid #fff}}i{{font-style:normal;color:#fff;font-size:90px;text-shadow:0 4px 12px #000}}.s{{margin-top:56px;color:#fff;font-size:62px;line-height:84px;text-shadow:0 4px 14px #000}}.s b,.cd b{{color:{col}}}.cd{{background:#10141cf2;border:4px solid {col};color:#fff;border-radius:34px;padding:34px 60px;font-size:54px;line-height:88px;text-align:center}}kbd{{font:800 46px M;background:#fff;color:#111;border-radius:14px;padding:2px 20px;box-shadow:0 7px 0 #aab}}</style>{h}");g.evaluate('document.fonts.ready');g.wait_for_timeout(150)
                P.append(cv2.imdecode(np.frombuffer(g.screenshot(omit_background=True),np.uint8),-1).astype(np.float32))
            o[k]=P
        b.close()
    return o
def over(f,im,x,y,a=1):
    h,w=im.shape[:2];A=im[...,3:]/255*a;f[y:y+h,x:x+w]=(f[y:y+h,x:x+w]*(1-A)+im[...,:3]*A).astype(np.uint8)
def film(r,out,chip,col,bg=((60,20,30),(14,10,16))):
    T=words([l[3] for l in r.L],chip,col);Q=keys(list(dict.fromkeys(l[4] for l in r.L if len(l)>4)),col);ww,wh=1600,900;X,Y=160,62
    g=np.linspace(0,1,H)[:,None,None];B=(np.array(bg[0])*(1-g)+np.array(bg[1])*g)*np.ones((H,W,3));yy,xx=np.mgrid[0:H,0:W]
    k=np.array([int(col[i:i+2],16) for i in(5,3,1)]);B+=k*(np.exp(-(((xx-1500)/700.)**2+((yy-150)/500.)**2))*.33)[...,None];B=B.clip(0,255).astype(np.uint8)
    sh=np.zeros((H,W),np.float32);cv2.rectangle(sh,(X,Y+18),(X+ww,Y+wh+18),.75,-1);sh=cv2.GaussianBlur(sh,(0,0),26)[...,None];B=(B*(1-sh)).astype(np.uint8)
    m=np.zeros((wh,ww),np.uint8);R=22;cv2.rectangle(m,(R,0),(ww-R,wh),255,-1);cv2.rectangle(m,(0,R),(ww,wh-R),255,-1)
    for a,b in((R,R),(ww-R,R),(R,wh-R),(ww-R,wh-R)):cv2.circle(m,(a,b),R,255,-1)
    M=(cv2.GaussianBlur(m,(3,3),0)/255.)[...,None]
    P=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    cam=None;last='';ct=0;old=None
    for l in r.L:
        p,n,foc,c=l[:4];kk=l[4] if len(l)>4 else None
        S=cv2.imread(p)if p!=old else S;old=p;sw,sh_=S.shape[1],S.shape[0]
        for i in range(n):
            tx,ty,tz=foc if foc else(.5,.5,1.);t=np.array([tx,ty,tz]);cam=t if cam is None else cam+(t-cam)*.075
            z=cam[2];cw,ch=sw/z,sh_/z;x=min(max(cam[0]*sw-cw/2,0),sw-cw);y=min(max(cam[1]*sh_-ch/2,0),sh_-ch)
            v=cv2.warpAffine(S,np.float32([[ww/cw,0,-x*ww/cw],[0,wh/ch,-y*wh/ch]]),(ww,wh),flags=cv2.INTER_AREA if z<1.3 else cv2.INTER_LINEAR)
            f=B.copy();f[Y:Y+wh,X:X+ww]=(f[Y:Y+wh,X:X+ww]*(1-M)+v*M).astype(np.uint8)
            if kk:
                a=min(1,(i+1)/7,(n-i)/6);f[Y:Y+wh,X:X+ww]=(f[Y:Y+wh,X:X+ww]*(1-.5*a*M)).astype(np.uint8)
                im=Q[kk][1 if kk[0] and n*.5<=i<n*.5+9 else 0];e=1-(1-a)**3;over(f,im,(W-1400)//2,Y+190+int(60*(1-e)),a)
            if c!=last:last=c;ct=0
            ct+=1
            if c:a=min(1,ct/7);over(f,T[c],0,966,a)
            over(f,T['#'],X+14,2);P.stdin.write(f.tobytes())
    P.stdin.close();P.wait();json.dump(r.ev,open(out+'.json','w'))
