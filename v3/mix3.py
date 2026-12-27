import sys,json,os,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
k=sys.argv[1];R=48000;d=json.load(open(f'spec3_{k}.json' if k in('post','us','pre') else f'spec_{k}.json'));n=int(d['dur']*R);g=np.random.default_rng(7)
q=lambda s:np.arange(int(s*R))/R
nz=lambda s:g.normal(size=int(s*R))
def bp(x,lo,hi):return sosfilt(butter(2,[lo,min(hi,R/2.1)],'band',fs=R,output='sos'),x)
def lp(x,f):return sosfilt(butter(2,f,'low',fs=R,output='sos'),x)
env=lambda t,a,b:np.minimum(1,t/a)*np.exp(-np.maximum(0,t-a)*b)
sw=lambda t,f0,f1,T:np.sin(2*np.pi*(f0*t+(f1-f0)*t*t/(2*T)))
def sweepn(s,lo,hi,up=1):
    x=nz(s);t=q(s);o=np.zeros_like(x);N=14
    for i in range(N):
        f=lo*(hi/lo)**(i/(N-1));c=i/(N-1) if up else 1-i/(N-1);w=np.exp(-((t/s-c*.8-.1)/.16)**2);o+=bp(x,f*.8,f*1.25)*w
    return o/abs(o).max()
def bell(f,s=1.3,b=4,p=((1,1),(2.01,.5),(2.76,.35),(5.4,.2),(8.9,.08))):
    t=q(s);return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*b*m**.6) for m,a in p)/1.8
def pad(*xs):
    m=max(len(x)+int(o*R) for x,o in xs);y=np.zeros(m)
    for x,o in xs:j=int(o*R);y[j:j+len(x)]+=x
    return y
S={}
S['whoosh']=lambda:sweepn(.55,300,5200)*.5;S['swish']=lambda:sweepn(.6,500,7000)*.5
S['pop']=lambda:np.sin(2*np.pi*(520*q(.13)+2600*q(.13)**2))*env(q(.13),.004,32)*.55
S['tick']=lambda:bp(nz(.03),2500,7000)*env(q(.03),.001,160)*.8
S['ding']=lambda:pad((bell(1568),0),(bell(2349,1.1)*.7,.07))*.42
S['chime']=lambda:pad(*[(bell(f,1.6,3)*.7,i*.085) for i,f in enumerate((1047,1319,1568,2093,2637))])*.34
S['count']=lambda:pad(*[(bp(nz(.02),3000,9000)*env(q(.02),.001,200)*(.4+.02*i),i*.048) for i in range(26)],(bell(1976,.9,6)*.4,1.28))*.5
S['tickroll']=lambda:pad(*[(bp(nz(.02),1800,6000)*env(q(.02),.001,200)*.8,i*.09) for i in range(34)])*.5
S['rise']=lambda:(sw(q(.8),240,980,.8)+.4*sw(q(.8),480,1960,.8))*np.minimum(1,q(.8)/.1)*np.clip((.8-q(.8))/.15,0,1)*.2
S['down']=lambda:(sw(q(.75),700,170,.75)+.4*sw(q(.75),1050,255,.75))*np.minimum(1,q(.75)/.05)*np.clip((.75-q(.75))/.2,0,1)*.24
S['thump']=lambda:np.sin(2*np.pi*(150*q(.35)*np.exp(-q(.35)*3)+45*q(.35)))*np.exp(-q(.35)*11)*.9
S['boom']=lambda:np.sin(2*np.pi*(38*q(1.6)+9*(1-np.exp(-q(1.6)*9))))*np.exp(-q(1.6)*2.6)*.95+lp(nz(1.6),220)*np.exp(-q(1.6)*5)*.6
S['stamp']=lambda:pad((S['thump'](),0),(bp(nz(.09),700,3500)*np.exp(-q(.09)*45)*.5,0))
S['buzz']=lambda:np.sign(np.sin(2*np.pi*155*q(.34)))*((q(.34)%.17)<.12)*np.clip((.34-q(.34))/.05,0,1)*.11
S['crash']=lambda:pad((bp(nz(.9),400,7000)*np.exp(-q(.9)*6)*.55,0),(S['thump'](),0),*[(bell(f,.5,12)*.22,.03*i) for i,f in enumerate((3100,4200,2700,5200))])
S['drone']=lambda:sum(np.sin(2*np.pi*f*q(4)+p) for f,p in((41.2,0),(61.7,1),(82.9,2)))*np.sin(np.pi*q(4)/4)**2*.2+lp(nz(4),160)*np.sin(np.pi*q(4)/4)**2*.4
S['ice']=lambda:pad(*[(bell(2200+g.random()*3800,.8,9)*.25,g.random()*.5) for _ in range(14)])*.5
S['laser']=lambda:sw(q(.6),2600,420,.6)*np.exp(-q(.6)*5)*.25
S['blast']=lambda:pad((np.sin(2*np.pi*(48*q(1.3)+11*(1-np.exp(-q(1.3)*14))))*np.exp(-q(1.3)*3.6),0),(lp(nz(1.3),1300)*np.exp(-q(1.3)*4.5)*1.1,0),(bp(nz(.12),1500,8000)*np.exp(-q(.12)*30)*.6,0))*.85
S['fire']=lambda:(np.sin(2*np.pi*(62*q(.2)+3*(1-np.exp(-q(.2)*30))))+lp(nz(.2),900)*.9)*env(q(.2),.004,19)*.62
def burn():x=lp(nz(2.4),900)*.5;c=(g.random(len(x))>.9994)*3.;return (x*(.6+.4*np.sin(q(2.4)*13))+bp(c,1200,6000)*3)*np.sin(np.pi*q(2.4)/2.4)*.4
S['stretch']=lambda:sum(np.sin(2*np.pi*np.cumsum((150+330*(q(2.6)/2.6)**2)*m+14*np.sin(q(2.6)*21))/R)/m for m in(1,2,3))*np.sin(np.pi*q(2.6)/2.6)*.13
S['suck']=lambda:sweepn(1.2,250,2600)*np.minimum(1,q(1.2)/.4)*.4
S['squeeze']=lambda:(sw(q(1.1),160,520,1.1)*.13+bp(nz(1.1),300,1100)*.25)*np.minimum(1,q(1.1)/.7)*np.clip((1.1-q(1.1))/.06,0,1)
S['zap']=lambda:bp(np.sign(np.sin(2*np.pi*117*q(.22)+4*nz(.22))),1200,9000)*np.exp(-q(.22)*9)*.5
S['puff']=lambda:sweepn(1.0,300,2200,0)*.42
S['ring']=lambda:pad(*[((np.sin(2*np.pi*(440+(i%2)*40)*q(.05))+np.sin(2*np.pi*(880+(i%2)*60)*q(.05)))*.2,i*.05) for i in range(18)])
S['drip']=lambda:pad(*[(np.sin(2*np.pi*(f*q(.12)+3200*q(.12)**2))*np.exp(-q(.12)*34)*.4,i*.19) for i,f in enumerate((520,680,460,760,600))])
S['wind']=lambda:bp(nz(2.6),350,1500)*np.sin(np.pi*q(2.6)/2.6)**2*.4
def motor(f0,f1,s,rise=.7):
    t=q(s);f=f0+(f1-f0)*np.clip(t/(s*rise),0,1)**1.5*(1+.03*np.sin(t*7));p=np.cumsum(f)/R%1;x=np.exp(-p*7)*np.sin(2*np.pi*p*3.1)+.6*np.exp(-p*13)*np.sin(2*np.pi*p*9.3);x=np.tanh(2*x)+lp(nz(s),700)*np.exp(-p*5)*.7
    return lp(x,2100)*np.minimum(1,t/.12)*np.clip((s-t)/.5,0,1)*.36
def voices(f0,f1,s,m,vib=6,sh=(1.,1.26,1.5,1.12)):
    t=q(s);o=np.zeros_like(t)
    for i in range(m):
        r=sh[i%len(sh)]*(1+g.normal()*.03);f=(f0+(f1-f0)*np.sin(np.pi*np.clip(t/s*1.1,0,1)))*r*(1+.03*np.sin(2*np.pi*vib*t+i));p=2*np.pi*np.cumsum(f)/R;x=sum(np.sin(p*h)/h**1.1 for h in range(1,7));o+=(bp(x,650,1300)+.6*bp(x,2200,3400))*np.minimum(1,np.maximum(0,t-g.random()*.12)/.06)
    return o/abs(o).max()*np.clip((s-t)/.35,0,1)
S['scream']=lambda:voices(430,820,1.5,3)*.17
S['cheer']=lambda:(voices(260,340,1.7,7,4)*.15+pad(*[(bp(nz(.03),900,4200)*np.exp(-q(.03)*120)*.55,g.random()*1.5) for _ in range(90)],(np.zeros(int(1.7*R)),0))[:int(1.7*R)]*.4)*np.clip((1.7-q(1.7))/.5,0,1)
S['boing']=lambda:np.sin(2*np.pi*np.cumsum(190+150*np.exp(-q(.5)*5)*np.sin(2*np.pi*13*q(.5))+90*q(.5))/R)*np.exp(-q(.5)*6)*.42
S['jet']=lambda:(sweepn(3.4,180,1500)*.5+lp(nz(3.4),420)*.5)*np.sin(np.pi*q(3.4)/3.4)**1.3*.75
S['poof']=lambda:lp(nz(.5),1800)*np.exp(-q(.5)*9)*.55
S['run']=lambda:pad(*[(lp(nz(.06),500)*np.exp(-q(.06)*55)*1.3,i*.155) for i in range(12)])*.6
S['coins']=lambda:pad(*[(bell(2500+g.random()*2300,.35,13)*.3,i*.075) for i in range(22)])*.5
S['coinloss']=lambda:pad(*[(bell(3600-i*210,.35,13)*.35,i*.11) for i in range(9)])*.5
S['creak']=lambda:bp(np.sign(np.sin(2*np.pi*np.cumsum(70+40*np.sin(q(1.1)*5))/R)),500,1900)*np.sin(np.pi*q(1.1)/1.1)*.16
S['tension']=lambda:sum(np.sin(2*np.pi*f*q(3)) for f in(110,117,165))*np.minimum(1,q(3)/1.5)*np.clip((3-q(3))/.5,0,1)*(.7+.3*np.sin(q(3)*22))*.075
S['shutter']=lambda:pad(*[(bp(nz(.05),700,4200)*np.exp(-q(.05)*70)*.55,i*.085) for i in range(10)],(S['thump'](),.86))
S['alarm']=lambda:pad(*[(bell(2300+(i%2)*260,.12,30)*.5,i*.055) for i in range(22)])*.5
S['bell']=lambda:pad(*[(bell(880,1.4,3)*.6,i*.32) for i in range(3)])*.5
S['jingle']=lambda:pad(*[(bell(f,.8,7)*.3,i*.17) for i,f in enumerate((2637,2637,2637,2637,2637,2637,3136,2093,2349,2637))])*.4
if k=='enr' or k.startswith('nattu'):S['revs']=lambda:motor(14,48,3.6,.55)
if k=='eng':
    T=d['T'];S['revs']=lambda:motor(14,48,3.6,.55);S['engine']=lambda:motor(17,24,d['len']['h2'],1);S['revhigh']=lambda:motor(34,50,d['len']['i2'],.4)
fx=np.zeros(n+R*6)
for nm,a,G in d['fx']:
    if nm=='fire' and k=='hole':x=burn()
    else:x=S[nm]()
    G*={'swish':.55,'whoosh':.7,'tick':.6}.get(nm,1);j=int(a*R);fx[j:j+len(x)]+=x[:len(fx)-j]*G
fx=fx[:n]
v=np.zeros(n)
for i in d['ids']:
    if not os.path.exists(f'a/{k}_{i}.wav'):continue
    x,r=sf.read(f'a/{k}_{i}.wav');x=x if x.ndim==1 else x[:,0]
    if r!=R:u=np.gcd(R,r);x=resample_poly(x,R//u,r//u)
    j=int(d['T'][i]*R);v[j:j+len(x)]+=x[:n-j]
m=np.zeros(n+R*8);mf=lambda no:440*2**((no-69)/12)
def note(j,x,G):
    j=int(j*R)
    if j<n:m[j:j+len(x)]+=x[:len(m)-j]*G
pl=lambda no,s=.9,b=5:(np.sin(2*np.pi*mf(no)*q(s))+.4*np.sin(4*np.pi*mf(no)*q(s))*np.exp(-q(s)*9))*np.exp(-q(s)*b)*np.minimum(1,q(s)/.004)
kick=np.sin(2*np.pi*(50*q(.22)+5*(1-np.exp(-q(.22)*30))))*np.exp(-q(.22)*14);hat=bp(nz(.05),6000,14000)*np.exp(-q(.05)*70);sn=(bp(nz(.16),900,6000)*.6+np.sin(2*np.pi*190*q(.16)))*np.exp(-q(.16)*22)
MK=dict(fintech='les',gtc='una',wallet='usn',vazhi='vaz',nattu='enr',kalam='bho').get(k.split('_')[0],k)
if MK in('hole','bho'):
    ch=[[33,45,52,60],[29,41,48,57],[31,43,50,59],[28,40,47,55]];L=7
    for i in range(int(d['dur']/L)+1):
        t=q(L+3);e=np.sin(np.pi*np.clip(t/(L+3),0,1))**1.2
        for no in ch[i%4]:note(i*L,sum(np.sin(2*np.pi*mf(no)*(1+c)*t+no) for c in(-.002,0,.0023))*e,.05*(1.4 if no<40 else .8))
        for j in range(7):note(i*L+j+.5,pl(ch[i%4][2+j%2]+12*(1+j%2),2.4,1.7),.035)
else:
    bpm,pr={'les':(96,[[55,59,62,66],[52,55,59,64],[48,55,60,64],[50,57,62,66]]),'enr':(112,[[52,59,64,67],[48,55,60,64],[55,59,62,67],[50,57,62,66]]),'vaz':(76,[[50,57,60,65],[46,53,58,62],[53,60,65,69],[48,55,60,64]]),'una':(104,[[53,60,64,69],[50,57,62,65],[55,59,62,67],[48,55,60,64]]),'bhg':(96,[[45,52,57,60],[41,48,53,57],[43,50,55,59],[40,47,52,55]]),'prn':(110,[[57,60,64,69],[53,57,60,65],[55,59,62,67],[52,55,59,64]]),'pon':(104,[[50,57,62,65],[53,57,60,65],[48,55,60,64],[55,59,62,67]]),'prm':(110,[[57,60,64,69],[53,57,60,65],[55,59,62,67],[52,55,59,64]]),'pom':(104,[[50,57,62,65],[53,57,60,65],[48,55,60,64],[55,59,62,67]]),'egn':(118,[[52,59,64,67],[48,55,60,64],[55,59,62,67],[50,57,62,66]]),'usn':(92,[[50,57,60,65],[55,59,62,65],[48,55,59,64],[57,60,64,67]]),'pre':(112,[[55,59,62,67],[57,60,64,69],[52,55,59,64],[50,57,60,66]]),'post':(108,[[57,60,64,69],[53,57,60,65],[48,55,60,64],[55,59,62,67]]),'us':(92,[[50,57,60,65],[55,59,62,65],[48,55,59,64],[57,60,64,67]]),'eng':(118,[[52,59,64,67],[48,55,60,64],[55,59,62,67],[50,57,62,66]])}.get(MK,(100,[[57,60,64,69],[53,57,60,65],[48,55,60,64],[55,59,62,67]]));b=60/bpm
    for i in range(int(d['dur']/b*2)+1):
        c=pr[(i//16)%4];a=i*b/2+(b*.08 if MK=='us' and i%2 else 0)
        if MK=='us':
            if i%16==0:
                for no in c:note(a,pl(no+0,3.2,1.1),.09)
            if i%16 in(6,11):note(a,pl(c[3]+12,1,4),.06)
        else:note(a,pl(c[[0,2,1,3,2,1,3,2][i%8]]+12,.8,6),.085)
        if i%8 in(0,3,6):note(a,pl(c[0]-12,.7,4),.16)
        if i%8 in((0,5) if MK=='us' else(0,4)):note(a,kick,.3)
        if i%8==4 and MK not in('post','pre','les','prm','pom','prn','pon'):note(a,sn,.1)
        note(a,hat,.05 if i%2 else .03)
m=m[:n];m*=10**(-31/20)/np.sqrt(np.mean(m**2))
vr=np.sqrt(np.mean(v[abs(v)>.01]**2)) if (abs(v)>.01).any() else 1;v*=10**(-19/20)/vr
w=int(.25*R);act=np.convolve((abs(v)>.012).astype(float),np.ones(w)/w,'same');from scipy.ndimage import maximum_filter1d,uniform_filter1d;act=uniform_filter1d(maximum_filter1d(act,int(1.5*R)),int(.3*R));duck=1-.62*np.clip(act*1.6,0,1);fd=np.ones(n);fd[-int(1.3*R):]=np.linspace(1,0,int(1.3*R));fd[:R//4]*=np.linspace(0,1,R//4)
y=v+fx*.46*(.62+.38*(1-np.clip(act*1.6,0,1)))+m*duck*fd
y=np.tanh(y*1.15)/1.15;sf.write(f'mix_{k}.wav',np.stack([y,y],1)/max(1,abs(y).max()*1.02),R)
db=lambda x:round(20*np.log10(np.sqrt(np.mean(x**2))+1e-9),1);print(k,round(n/R,1),'voice',db(v[abs(v)>.01]) if (abs(v)>.01).any() else 'none','fx',db(fx*.46),'music',db(m*duck),'talk share',round((act>.3).mean(),2))
