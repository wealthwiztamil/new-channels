"""sound.py <channel/number>: the voice lines, soft effects and quiet music as one track, work/<id>/<id>.wav"""
import sys,json,wave,os,numpy as np
from scipy.signal import butter,sosfilt,resample_poly
from scipy.ndimage import maximum_filter1d,uniform_filter1d
import render as V
R=48000;g=np.random.default_rng(7);q=lambda s:np.arange(int(s*R))/R;nz=lambda s:g.normal(size=int(s*R))
def bp(x,lo,hi):return sosfilt(butter(2,[lo,min(hi,R/2.1)],'band',fs=R,output='sos'),x)
env=lambda t,a,b:np.minimum(1,t/a)*np.exp(-np.maximum(0,t-a)*b)
def sweep(s,lo,hi):
    x=nz(s);t=q(s);o=np.zeros_like(x)
    for i in range(14):f=lo*(hi/lo)**(i/13);o+=bp(x,f*.8,f*1.25)*np.exp(-((t/s-i/13*.8-.1)/.16)**2)
    return o/abs(o).max()
def bell(f,s=1.2,b=5):t=q(s);return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*b*m**.6) for m,a in((1,1),(2.01,.5),(2.76,.3),(5.4,.12)))/1.8
S=dict(whoosh=sweep(.6,300,4200)*.32,swish=sweep(.5,500,6000)*.22,tick=bp(nz(.03),1800,6000)*env(q(.03),.001,150)*.7,key=bp(nz(.035),900,3800)*env(q(.035),.001,120)*.9,pop=np.sin(2*np.pi*(480*q(.13)+2400*q(.13)**2))*env(q(.13),.004,32)*.4,ding=np.pad(bell(1568),(0,3000))*.26+np.pad(bell(2349)*.6,(3000,0))*.26,warn=(np.sin(2*np.pi*330*q(.5))+.5*np.sin(2*np.pi*247*q(.5)))*env(q(.5),.006,8)*.22)
MUS=dict(fintech=(92,[[55,59,62,66],[52,55,59,64],[48,55,60,64],[50,57,62,66]]))
def read(f):
    w=wave.open(f);x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float64)/32768
    if w.getnchannels()>1:x=x[::w.getnchannels()]
    r=w.getframerate();u=np.gcd(R,r);return resample_poly(x,R//u,r//u)
def mix(k):
    F=V.Film(k);P=F.p;n=int(P['dur']*R);v=np.zeros(n);fx=np.zeros(n+R*3)
    for l in P['lines']:
        if l['wav']:x=read(l['wav']);j=int(l['t']*R);v[j:j+len(x)]+=x[:n-j]
    for nm,a,G in F.sounds():
        x=S[nm];j=max(0,int(a*R));fx[j:j+len(x)]+=x[:len(fx)-j]*G
    fx=fx[:n];bpm,ch=MUS[P['ch']];b=60/bpm;m=np.zeros(n+R*8);mf=lambda no:440*2**((no-69)/12)
    import functools
    pl=functools.lru_cache(None)(lambda no,s,d:(np.sin(2*np.pi*mf(no)*q(s))+.35*np.sin(4*np.pi*mf(no)*q(s))*np.exp(-q(s)*8))*np.exp(-q(s)*d)*np.minimum(1,q(s)/.006))
    for i in range(int(P['dur']/b*2)+1):
        c=ch[(i//16)%4];a=int(i*b/2*R)
        def note(x,G):m[a:a+len(x)]+=x[:len(m)-a]*G
        note(pl(c[[0,2,1,3,2,1,3,2][i%8]]+12,1.2,4.5),.08)
        if i%8 in(0,3,6):note(pl(c[0]-12,.9,3.5),.15)
        if i%16==0:
            t=q(16*b/2+1.5);e=np.sin(np.pi*np.clip(t/t[-1],0,1))**.8
            for no in c:note(sum(np.sin(2*np.pi*mf(no)*(1+d)*t) for d in(-.002,.002))*e,.022)
    m=m[:n];m*=10**(-32/20)/np.sqrt(np.mean(m**2));w=int(.25*R);act=np.convolve((abs(v)>.012).astype(float),np.ones(w)/w,'same');act=uniform_filter1d(maximum_filter1d(act,int(1.2*R)),int(.3*R));duck=1-.55*np.clip(act*1.6,0,1);fd=np.ones(n);fd[-int(2*R):]=np.linspace(1,0,int(2*R));fd[:R//2]*=np.linspace(0,1,R//2)
    if abs(v).max()>0:v*=10**(-18/20)/np.sqrt(np.mean(v[abs(v)>.01]**2))
    y=v+fx*.45+m*duck*fd;y=np.tanh(y*1.1)/1.1;y=y/max(1,abs(y).max()*1.02);o=f"{P['dir']}/{P['id']}.wav";w=wave.open(o,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((np.stack([y,y],1)*32000).astype(np.int16).tobytes());w.close();print(o,round(n/R,1),'s, voice share',round(float((act>.3).mean()),2))
if __name__=='__main__':mix(sys.argv[1])
