"""intro2.py [test|id...]: welcome spoken, then the logo with its own effect and sound -> clip/z_logo_<id>_NNN.webp, a/<key>_l0.wav, done/logo_<id>.mp4"""
import sys,os,base64,subprocess,json,glob,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from playwright.sync_api import sync_playwright
K=['fintech','gtc','wallet','vazhi','nattu','kalam'];test='test' in sys.argv;K=[k for k in K if k in sys.argv] or K
src=open('mix3.py').read();src=src[:src.index("fx=np.zeros(n+R*6)")];a=sys.argv;sys.argv=['','gt1'];E={};exec(src,E);sys.argv=a;S=E['S'];R=48000;bp,lp,bell=E['bp'],E['lp'],E['bell'];g0=np.random.default_rng(3)
q=lambda s:np.arange(int(s*R))/R;nz=lambda s:g0.normal(size=int(s*R))
def put(L,s=3.2):
    y=np.zeros(int(s*R)+R*3)
    for x,t,v in L:j=int(t*R);y[j:j+len(x)]+=x[:len(y)-j]*v
    return y
def reg():   # an old shop till: ratchet, drawer, bell
    return put([(bp(nz(.03),1500,7000)*np.exp(-q(.03)*120),i*.035,.7) for i in range(7)]+[(bp(nz(.16),250,1500)*np.exp(-q(.16)*20),.26,1.1),(bell(2093,1.6,3.2),.30,.75),(bell(2637,1.6,3.2),.33,.6)])
def tech():  # computer waking up
    sq=lambda f,s:np.tanh(3*np.sin(2*np.pi*f*q(s)))*np.exp(-q(s)*9)*np.minimum(1,q(s)/.004)
    t=q(.7);sw=np.sin(2*np.pi*(120*t+900*t**3))*np.minimum(1,t/.1)*np.clip((.7-t)/.1,0,1)
    return put([(sw,0,.28)]+[(lp(sq(f,.4),5000),.42+i*.075,.30) for i,f in enumerate((523,784,1047,1568,2093))]+[(np.sin(2*np.pi*1047*q(1.3))*np.exp(-q(1.3)*3.4)+.6*np.sin(2*np.pi*1568*q(1.3))*np.exp(-q(1.3)*3.4),.80,.30)])
def nyse():  # the opening bell of an exchange
    t=q(1.9);one=sum(a*np.sin(2*np.pi*1180*m*q(.5))*np.exp(-q(.5)*7*m**.5) for m,a in((1,1),(1.5,.55),(2.02,.6),(2.9,.35),(4.1,.2)));return put([(S['stamp'](),.30,1.1)]+[(one,.40+i*.105,.36*(1-.03*i)) for i in range(13)])
def pluck(f,s=2.4,d=.9965):
    n=int(R/f);b=nz(n/R+.001)[:n];o=np.empty(int(s*R));
    for i in range(0,len(o),n):o[i:i+n]=b[:len(o)-i];b=d*.5*(b+np.roll(b,1))
    return o/abs(o).max()
def veena():  # plucked strings, then a temple bell
    st=lambda f,s=2.4:pluck(f,s)+.5*pluck(f*2.003,s);L=[(st(146.8),0,.5),(st(220),.16,.4),(st(293.7),.32,.42),(st(330),.48,.38),(st(440),.64,.42),(st(587.3),.84,.5)];return put(L+[(sum(a*np.sin(2*np.pi*392*m*q(3))*np.exp(-q(3)*1.7*m**.7) for m,a in((1,1),(2.01,.55),(2.98,.4),(4.2,.22),(5.4,.15))),.90,.34)],3.6)
def wrench(): # tick tick tick of a ratchet, then steel on steel
    r=[(bp(nz(.022),2200,8500)*np.exp(-q(.022)*170)+.4*np.sin(2*np.pi*2600*q(.022))*np.exp(-q(.022)*200),.04+i*.043*(1-.012*i),.75) for i in range(16)]
    cl=sum(a*np.sin(2*np.pi*f*q(1.3))*np.exp(-q(1.3)*d) for f,a,d in((523,1,6),(1187,.8,5),(1893,.7,6),(2911,.5,8),(4370,.35,11)));return put(r+[(S['thump'](),.72,1.2),(cl,.72,.42),(bp(nz(.05),800,6000)*np.exp(-q(.05)*70),.72,1)])
def deep():  # whale far below, then a sub drop
    t=q(1.9);f=150+170*np.sin(np.pi*np.clip(t/1.5,0,1))**2+9*np.sin(t*31)*np.clip(t-.6,0,1);w=np.sin(2*np.pi*np.cumsum(f)/R)+.45*np.sin(4*np.pi*np.cumsum(f)/R)+.2*np.sin(6*np.pi*np.cumsum(f)/R);w*=np.sin(np.pi*np.clip(t/1.9,0,1))**1.2
    y=put([(w,.0,.33),(S['boom'](),.98,1.2),(S['drone'](),0,1.1)],3.6);e=y.copy()
    for d,v in((.23,.42),(.51,.28),(.86,.18)):n=int(d*R);e[n:]+=y[:-n]*v
    return e
SND=dict(fintech=reg,gtc=tech,wallet=nyse,vazhi=veena,nattu=wrench,kalam=deep);AT=dict(fintech=.18,gtc=0,wallet=.0,vazhi=0,nattu=0,kalam=0)
W2='/home/claude/new-channels/work/samples2/'
def voice(k):
    f=dict(fintech='/home/claude/new-channels/work/fintech001/voice/fintech001_004.wav',gtc=W2+'gt_w.wav',wallet='a/usn_a0.wav',vazhi=W2+'vz_w2.wav' if os.path.exists(W2+'vz_w2.wav') else W2+'vz_w.wav',nattu=W2+'nb_w.wav' if os.path.exists(W2+'nb_w.wav') else 'a/egn_a2.wav',kalam=W2+'zl_w.wav')[k]
    x,r=sf.read(f);x=x if x.ndim==1 else x[:,0]
    if f.endswith('egn_a2.wav'):x=x[int(3.12*r):]
    u=np.gcd(R,r);return resample_poly(x,R//u,r//u)
NAME=dict(fintech=.53,gtc=.50,wallet=.56)   # "This is Jeeva, welcome to" ends about here; the logo comes with the name
MIXKEY=dict(fintech=['mx1'],gtc=['gx1'],wallet=['wx1'],vazhi=['vr1'],nattu=['nr1'],kalam=['zx1']);INF={}
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport=dict(width=640,height=360));g.on('pageerror',lambda e:print('E',e));g.goto('http://localhost:8765/intro2.html')
    for k in K:
        v=voice(k);v0=.35;vl=len(v)/R;L=v0+vl+.05;N=int(round((L+(2.3 if k in('kalam','vazhi') else 2.05))*30));INF[k]=N
        fr=[int(.25*30),int((L+.3)*30),int((L+.75)*30),int((L+1.1)*30),N-1] if test else range(N)
        for i,f in enumerate(fr):open(f'st3/lt_{k}_{i}.jpg' if test else f'clip/z_logo_{k}_{f:03d}.webp','wb').write(base64.b64decode(g.evaluate('a=>go(...a)',[k,f,L]).split(',')[1]))
        print(k,'voice',round(vl,2),'logo at',round(L,2),'length',round(N/30,2),flush=True)
        if test:continue
        for f in glob.glob(f'clip/z_logo_{k}_*.webp'):
            if int(f[-8:-5])>=N:os.remove(f)
        n=int(N/30*R);x=np.zeros(n+R*6);s=SND[k]();s=s/abs(s).max()*.62;duck=np.ones(len(x));j=int(v0*R);duck[max(0,j-2000):j+len(v)]=.5;j2=int((L+AT[k]-(.0 if k!='fintech' else .1))*R);x[j2:j2+len(s)]+=s[:len(x)-j2];wh=S['whoosh']();j3=max(0,int((L-.3)*R));x[j3:j3+len(wh)]+=wh*(.7 if k=='gtc' else 0)
        x=np.convolve(duck,np.ones(3000)/3000,'same')*x;x[j:j+len(v)]+=v/abs(v).max()*.8;x=x[:n];x[-int(.3*R):]*=np.linspace(1,0,int(.3*R));x*=.92/max(.92,abs(x).max());sf.write(f'logo/{k}.wav',x,R,subtype='PCM_16')
        for m in MIXKEY[k]:sf.write(f'a/{m}_l0.wav',resample_poly(x,1,2),24000,subtype='PCM_16')
        subprocess.run(f'ffmpeg -v error -y -framerate 30 -f image2 -c:v mjpeg -i clip/z_logo_{k}_%03d.webp -i logo/{k}.wav -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -shortest done/logo_{k}.mp4',shell=True,check=True)
    b.close()
if not test:
    f='clip/logo_len.json';J=json.load(open(f)) if os.path.exists(f) else {};J.update(INF);json.dump(J,open(f,'w'))
