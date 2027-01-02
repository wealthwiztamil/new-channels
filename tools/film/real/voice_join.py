import wave,numpy as np,subprocess
P=dict(Charvi='12221122112211',Ahana='21221122222122')
def rd(f):
    w=wave.open(f);return np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768
def f0(x,sr=24000):
    o=[]
    for i in range(0,len(x)-960,480):
        s=x[i:i+960]
        if np.sqrt(np.mean(s*s))<.03:continue
        s=s-s.mean();a=np.correlate(s,s,'full')[959:];a/=a[0];k=np.argmax(a[48:200])+48
        if a[k]>.5:o.append(sr/k)
    return np.median(o),np.percentile(o,90)-np.percentile(o,10)
for v,T in P.items():
    out=[];q=[]
    for i,t in enumerate(T,1):
        x=rd(f'/tmp/og/maya_{v}_b{i:02d}t{t}.wav');e=np.sqrt(np.convolve(x*x,np.ones(480)/480,'same'));k=np.where(e>.05*e.max())[0];x=x[max(0,k[0]-960):k[-1]+2880];x=x/np.sqrt(np.mean(x[np.abs(x)>.02]**2))*.12;m=240;x[:m]*=np.linspace(0,1,m);x[-m:]*=np.linspace(1,0,m)
        q.append(tuple(round(z) for z in f0(x)));out+=[x,np.zeros(int(24000*.38))]
        w=wave.open(f'{v}_b{i:02d}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes());w.close()
    y=np.concatenate(out);print(v,round(len(y)/24000,1),q)
    w=wave.open(f'{v}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes());w.close()
EQ='highpass=f=90,equalizer=f=3200:t=q:w=1.2:g=2,loudnorm=I=-15:TP=-1.5'
for n,src,af in(('Girl voice 1 - Charvi','Charvi',''),('Girl voice 2 - Ahana','Ahana',''),('Girl voice 3 - Charvi cute','Charvi','asetrate=24000*1.09,aresample=44100,atempo=0.955,')):
    subprocess.run(['ffmpeg','-y','-v','error','-i',src+'.wav','-af',af+EQ,'-ar','44100','-b:a','160k',n+'.mp3'],check=True)
