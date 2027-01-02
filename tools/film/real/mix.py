"""mix.py <film.mp4> <out.mp4> <voice folder or -> [prefix]: voice lines + own effects + own music for the bridge film (times from dur.json)"""
import sys,json,os,glob,subprocess,wave;import numpy as np
from scipy.signal import lfilter,butter,fftconvolve,resample_poly
HERE=os.path.dirname(os.path.abspath(__file__));D=json.load(open(HERE+'/dur.json'));ST=[sum(D[:i]) for i in range(len(D)+1)];R=44100;n=int((ST[-1]+.1)*R)
film,out,vo=sys.argv[1:4];pre=sys.argv[4] if len(sys.argv)>4 else '';src=open(HERE+'/../toon/sound.py').read();a=src.index('T=lambda d');z=src.index("for t,w,v in I['ev']");f,name='1','';g=np.random.default_rng(7);mix=np.zeros(n);mus=np.zeros(n);voc=np.zeros(n);exec(src[a:z])
def put(a,t,x,v=1):
    i=int(t*R);x=x[:max(0,n-i)];a[i:i+len(x)]+=x*v
at=lambda b,k:ST[b]+D[b]*k;hum=lambda d,h,v=.3:fade((np.sign(np.sin(6.2832*h*T(d)))*.15+noise(d,60,500)*.6+noise(d,800,2500)*.12)*v*(.85+.15*np.sin(T(d)*40)),.25,.35)
put(mix,0,fade(np.concatenate([FX('birds')]*2)),1);put(mix,at(1,0),hum(D[1]*.45,55),.6)
for i in range(9):put(mix,at(1,.02)+i*.28,FX('clank'),.25)
put(mix,at(1,.44),FX('creak'),2.2);put(mix,at(1,.47),FX('splat'),1);put(mix,at(1,.6),FX('splat'),.8);put(mix,at(1,.72),FX('splash'),.5);put(mix,at(2,.05),FX('whoosh'),.8);put(mix,at(2,.3),sweep(90,45,1.6)*np.hanning(int(1.6*R))*.5,.8);put(mix,at(2,.62),bell(523,1.6,3)*.2,1)
put(mix,at(3,.05),hum(D[3]*.86,72,.45),1);put(mix,at(3,.05),fade(noise(D[3]*.86,120,900)*.25,.4,.4),1);put(mix,at(3,.9),FX('thud'),1)
for i in range(5):put(mix,at(4,.04+i*.08),FX('clank'),.35)
put(mix,at(4,.5),fade(noise(D[4]*.45,200,1600)*(.7+.3*np.sin(T(D[4]*.45)*22))*.35,.2,.4),1)
for t in(.45,1.3,2.1):put(mix,ST[5]+t,FX('thud'),.7)
for i in range(5):put(mix,at(5,.52+i*.085),sweep(700,160,.35)*e(.35,7)*.22,1)
put(mix,ST[6],hum(D[6],48,.3),.8)
for k in(.12,.4,.7):put(mix,at(6,k),FX('clank'),.5)
put(mix,at(7,0),FX('thud'),.8)
for i in range(16):put(mix,at(7,.56+i*.02),FX('pop'),.28)
put(mix,ST[8],hum(D[8],42,.5),1);put(mix,ST[9],hum(D[9]*.52,62,.35),.8);put(mix,at(9,.52),FX('creak'),1.6);put(mix,at(9,.91),FX('thud'),1.3);put(mix,at(9,.91),FX('clank'),.6)
put(mix,ST[10],hum(D[10]*.34,66,.4),.9)
for i in range(11):put(mix,at(10,.36+.64*i/11),FX('thud'),.75);put(mix,at(10,.36+.64*i/11),FX('clank'),.35)
put(mix,ST[11],FX('whoosh'),.9);tr=lambda d:fade((noise(d,120,2600)*.4+noise(d,50,220)*.5)*(.75+.25*np.sin(T(d)*12)),.8,.8)
put(mix,ST[12],tr(D[12]),.9);put(mix,ST[12],FX('birds'),.8);put(mix,ST[13],tr(D[13]),.4)
# music: soft pulse that grows step by step, flute at the end
nt=lambda k:220*2**(k/12);ch=[(0,7,12,16),(-4,3,8,12),(-7,0,5,9),(-5,2,7,11)];bt=.5;t=0.;i=0
while t<ST[13]-.4:
    c=ch[(i//8)%4];lvl=.55+.45*min(1,t/ST[10])
    if i%2==0:put(mus,t,pluck(nt(c[(i//2)%4])*(1 if i%4 else .5),1.3),.15*lvl)
    put(mus,t,pluck(nt(c[(i*3)%4]+12),.8),.055*lvl)
    if t>ST[3]:put(mus,t,sweep(140,62,.16)*e(.16,20),.16*lvl*(1 if i%2==0 else .4))
    if t>ST[8]:put(mus,t+bt/2,noise(.05,4000,10000)*e(.05,70),.05)
    if i%8==0:put(mus,t,fade(sum(np.sin(6.2832*nt(x)*T(4)) for x in c[:3])*.022,1,1.4),1)
    t+=bt;i+=1
for j,k in enumerate((12,16,19,21,19,16,14,12)):
    q=T(1.1);h=nt(k)*(1+.005*np.sin(q*32)*np.minimum(1,q*3));put(mus,ST[13]+j*.78,fade((np.sin(6.2832*np.cumsum(h)/R)+.25*np.sin(12.566*np.cumsum(h)/R))*.07,.1,.4))
    if j%2==0:put(mus,ST[13]+j*.78,pluck(nt((0,5,-4,0)[j//2]),1.6),.18)
if vo!='-':
    for i in range(len(D)):
        w=wave.open(f'{vo}/{pre}b{i+1:02d}.wav');x=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768;sr=w.getframerate();x=resample_poly(x,R//300,sr//300);x=x/np.sqrt(np.mean(x[np.abs(x)>.02]**2))*.12;put(voc,ST[i]+.12,x)
env=np.convolve(np.abs(voc),np.ones(9000)/9000,'same');k=np.minimum(1,env*16);o=voc+mix*.42*(1-.5*k)+mus*(1-.45*k);o=np.tanh(o*1.2)*.93
w=wave.open('/tmp/mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((o*32767).astype(np.int16).tobytes());w.close()
subprocess.run(['ffmpeg','-y','-v','error','-i',film,'-i','/tmp/mix.wav','-c:v','libx264','-crf','22','-preset','fast','-pix_fmt','yuv420p','-af','loudnorm=I=-14:TP=-1.5','-ar','44100','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',out],check=True);print(out,round(ST[-1],1),os.path.getsize(out)//1000000,'MB')
