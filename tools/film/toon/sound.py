# sound.py f name [voice.wav]: own effects + own music + (no voice yet) funny cartoon babble -> send/name.mp4
import sys,json,subprocess,os,wave
import numpy as np
from scipy.signal import lfilter,butter,fftconvolve
R=44100;f,name=sys.argv[1:3];I=json.load(open(f'out/{f}.json'));D=sum(I['D']);n=int((D+.2)*R);mix=np.zeros(n);mus=np.zeros(n);voc=np.zeros(n);g=np.random.default_rng(7)
T=lambda d:np.arange(int(d*R))/R
def put(a,t,x,v=1):
    i=int(t*R);x=x[:max(0,n-i)];a[i:i+len(x)]+=x*v
def noise(d,lo,hi):b,a=butter(2,[lo/(R/2),min(.99,hi/(R/2))],'band');x=lfilter(b,a,g.standard_normal(int(d*R)));return x/np.abs(x).max()
def sweep(a,b,d,p=1):t=T(d);return np.sin(6.2832*np.cumsum(a+(b-a)*(t/d)**p)/R)
e=lambda d,k:np.exp(-T(d)*k)
def fade(x,a=.01,b=.05):x=x.copy();i,j=int(a*R),int(b*R);x[:i]*=np.linspace(0,1,i);x[-j:]*=np.linspace(1,0,j);return x
def bell(h,d=1.2,k=5):t=T(d);return (np.sin(6.2832*h*t)+.5*np.sin(6.2832*h*2.76*t)*np.exp(-t*9))*np.exp(-t*k)
def pluck(h,d=.9):t=T(d);return sum(np.sin(6.2832*h*k*t)*np.exp(-t*(3.5+k*2.2))/k for k in range(1,7))*.6
def FX(w):
    if w=='boing':t=T(.55);return np.sin(6.2832*np.cumsum(190+170*t/.55+60*np.sin(6.28*17*t)*np.exp(-t*5))/R)*np.exp(-t*5)*.45
    if w=='whoosh':return noise(.6,300,2600)*np.sin(np.linspace(0,3.14,int(.6*R)))**2*.35
    if w=='thud':return sweep(120,42,.4,.5)*e(.4,9)*.9+noise(.4,80,700)*e(.4,22)*.4
    if w=='clank':return (bell(620,.5,14)+bell(930,.5,16))*.16+sweep(100,50,.5)*e(.5,14)*.35
    if w=='splat':return noise(.5,150,1500)*e(.5,10)*.6+sweep(260,60,.5)*e(.5,12)*.6
    if w=='laugh':return np.zeros(10)
    if w=='splash':return fade(noise(1.1,500,7000)*e(1.1,4.5)*.55)+np.pad(sweep(170,60,.3)*e(.3,12)*.7,(0,int(1.1*R)-int(.3*R)))
    if w=='crack':x=np.zeros(int(.7*R));[put2(x,t0,noise(.12,300,5000)*e(.12,50)*.9) for t0 in(0,.06,.15,.27)];return x
    if w=='creak':t=T(3.5);return np.sign(np.sin(6.2832*np.cumsum(38+22*np.sin(t*4.2))/R))*(.5+.5*np.sin(t*4.2))*.05
    if w=='clock':
        x=np.zeros(int(1.5*R));[put2(x,i*.125,noise(.05,1500,6000)*e(.05,90)*(.35 if i%2 else .5)) for i in range(12)];return x
    if w=='hush':return noise(1.5,200,900)*np.sin(np.linspace(0,3.14,int(1.5*R)))*.06
    if w=='crowd':return fade(noise(4,250,1400)*(.7+.3*np.sin(T(4)*9))*.07,.5,.8)
    if w=='birds':
        x=np.zeros(int(4*R));[put2(x,t0,fade(sweep(a,a+700,.09)*.09,.01,.03)) for t0,a in[(.2,2600),(.34,2900),(.48,2600),(1.5,3300),(1.62,3000),(2.7,2500),(2.84,2900),(2.98,3100),(3.5,3300)]];return x
    if w=='train':t=T(3);v=np.exp(-((t-1.35)/.55)**2);return (noise(3,120,2600)*.55+np.sin(6.2832*np.cumsum(np.where(t<1.35,210,165))/R)*.12)*v+noise(3,60,250)*v*.5
    if w=='rain':return fade(noise(7.5,900,8000)*.16,.3,1.5)
    if w=='thunder':return fade(noise(2.6,35,260)*e(2.6,1.7)*.95,.02,.5)
    if w=='coin':x=np.zeros(int(1*R));[put2(x,i*.07,bell(h,.5,9)*.12) for i,h in enumerate((1568,2093,2637,2093,3136))];return x
    if w=='pop':return sweep(300,900,.09)*e(.09,18)*.6
    if w=='quack':
        x=np.zeros(int(.5*R));[put2(x,t0,fade(vowel(260,.13,(900,1700,2600))*.5)) for t0 in(0,.19)];return x
    if w=='moo':return fade(vowel(np.linspace(150,105,int(1.1*R)),1.1,(330,700,2100))*.5,.15,.3)
    if w=='grow':return fade(sweep(220,990,.7)*np.hanning(int(.7*R))*.3)
    if w=='knock':x=np.zeros(int(1.2*R));[put2(x,t0,sweep(210,120,.09)*e(.09,35)*.8+noise(.09,300,1800)*e(.09,60)*.3) for t0 in(0,.2,.4,.85)];return x
    if w=='sad':x=np.zeros(int(1.6*R));[put2(x,i*.3,vowel(h*(1+.03*np.sin(T(.42)*38)),.42,(500,1100,2300))*.2) for i,h in enumerate((311,294,277,233))];return x
    return np.zeros(10)
def put2(x,t,y):i=int(t*R);y=y[:len(x)-i];x[i:i+len(y)]+=y
def vowel(h,d,F):
    m=int(d*R);h=np.broadcast_to(h,(m,));ph=np.cumsum(h)/R;s=2*(ph%1)-1;o=np.zeros(m)
    for c,w,v in zip(F,(90,120,170),(1,.6,.35)):r=np.exp(-3.1416*w/R);a=[1,-2*r*np.cos(6.2832*c/R),r*r];o+=v*lfilter([1-r],a,s)
    return o/np.abs(o).max()
for t,w,v in I['ev']:
    if w!='theme':put(mix,t,FX(w),v)
# music: own little tune on a plucked string, soft drum, a flute when the thought comes
root={'1':0,'2':-2,'3':3}[f];nt=lambda k:261.63*2**((k+root)/12);sc=[0,2,4,7,9,12,14,16];tune=[0,2,4,2,5,4,2,1,0,2,4,5,7,5,4,2];bt=.3;last=I['start'][-1];i=0;t=0.
while t<D-.5:
    if t<last-.3:
        k=tune[i%16]
        if i%8!=7:put(mus,t,pluck(nt(sc[k])),.13)
        if i%4==0:put(mus,t,pluck(nt([0,0,5,7][(i//8)%4]-12),1.2),.2)
        if i%2==0:put(mus,t,sweep(150,70,.15)*e(.15,20),.22)
        else:put(mus,t,noise(.06,3000,9000)*e(.06,60),.05)
        t+=bt
    else:
        ln=D-last;se=[0,4,7,9,12,9,7,4,2,0][:max(1,int(ln/.75))]
        for j,k in enumerate(se):
            q=T(1.1);h=nt(k)*(1+.006*np.sin(q*32)*np.minimum(1,q*3));put(mus,last+j*.75,fade((np.sin(6.2832*np.cumsum(h)/R)+.25*np.sin(12.566*np.cumsum(h)/R))*.1,.1,.4))
            if j%2==0:put(mus,last+j*.75,pluck(nt([0,5,7,0,0][j//2%5]-12),1.6),.2)
        break
    i+=1
if len(sys.argv)>3:
    w=wave.open(sys.argv[3]);v=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768;voc[:min(n,len(v))]=v[:n]
else: # babble that follows the mouths
    op=np.array([o[0] for o in I['op']]);who=[o[1] for o in I['op']];V=[(730,1090,2440),(530,1840,2480),(300,870,2240),(570,840,2410),(390,1990,2550)];j=0
    while j<len(op):
        if op[j]>.02:
            k=j
            while k<len(op) and op[k]>.02 and who[k]==who[j]:k+=1
            d=max(.07,(k-j)/24);boy=who[j]=='C';a=op[j:k].max();h=(330 if boy else 150)*2**(g.uniform(-3,4)/12);F=np.array(V[g.integers(5)])*(1.28 if boy else 1)
            m=int(d*R);x=vowel(np.linspace(h*1.05,h*.93,m),d,F)*np.hanning(m)**.5;put(voc,j/24,x,.26*a);put(voc,j/24,noise(.03,1500,6000)*e(.03,80),.05);j=k
        else:j+=1
env=np.convolve(np.abs(voc),np.ones(8000)/8000,'same');duck=1-.55*np.minimum(1,env*14);o=voc+mix*.8*(1-.25*np.minimum(1,env*14))+mus*duck*1.1
ir=g.standard_normal(int(.35*R))*e(.35,14);o+=.012*fftconvolve(voc+mix*.5,ir)[:n];o=np.tanh(o*1.25)*.92
w=wave.open(f'out/{f}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((o*32767).astype(np.int16).tobytes());w.close();os.makedirs('send',exist_ok=True)
subprocess.run(['ffmpeg','-y','-v','error','-i',f'out/{f}.mp4','-i',f'out/{f}.wav','-c:v','libx264','-crf','23','-preset','veryfast','-pix_fmt','yuv420p','-af','loudnorm=I=-15:TP=-1.5','-ar','44100','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',f'send/{name}.mp4'],check=True);print(name,round(D,1),os.path.getsize(f'send/{name}.mp4')//1000)
