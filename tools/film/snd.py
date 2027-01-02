import numpy as np,json,wave,subprocess,sys
SR=48000;rg=np.random.default_rng(3)
def env(n,d):return np.exp(-np.arange(n)/SR/d)
def key():n=int(.05*SR);return (rg.normal(size=n)*env(n,.005)*.35+np.sin(2*np.pi*rg.uniform(170,230)*np.arange(n)/SR)*env(n,.012)*.5)*rg.uniform(.6,1)
def tone(fs,d,g=.3):
    n=int(d*4*SR);t=np.arange(n)/SR;return sum(np.sin(2*np.pi*f*t)*env(n,d) for f in fs)/len(fs)*g*np.minimum(1,t*300)
def pop():
    n=int(.12*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(420*t+1800*t*t))*env(n,.03)*.5
def done():a=np.zeros(int(1.6*SR));[a.__setitem__(slice(int(i*.09*SR),int(i*.09*SR)+len(x)),a[int(i*.09*SR):int(i*.09*SR)+len(x)]+x) for i,f in enumerate((659,880,1319)) for x in [tone([f,2*f],.25,.35)]];return a
def music(T,root):
    o=np.zeros(int((T+6)*SR));bar=2.4;ch=[(0,4,7,11),(9,12,16,19),(5,9,12,16),(7,11,14,17)]
    for b in range(int(T/bar)+1):
        c=ch[b%4];n=int(3.4*SR);t=np.arange(n)/SR;e=np.minimum(1,t/.5)*np.minimum(1,(3.4-t)/1.)
        s=int(b*bar*SR)
        for k in c:f=root*2**(k/12);o[s:s+n]+=(np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*1.003*t))*e*.05
        for i in range(8):
            f=root*4*2**(c[(i*3)%4]/12)/2;x=tone([f,2*f],.16,.1);p=s+int(i*bar/8*SR);o[p:p+len(x)]+=x
        for i in (0,4):
            m=int(.2*SR);u=np.arange(m)/SR;p=s+int(i*bar/8*SR);o[p:p+m]+=np.sin(2*np.pi*(55*u+9*(1-np.exp(-u*40))/40*10))*env(m,.06)*.22
    return o[:int(T*SR)]
for name,root in zip(sys.argv[1::2],map(float,sys.argv[2::2])):
    v=f'out/{name}.mp4';T=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',v]))
    a=music(T,root)*.75;E=dict(press=lambda:np.concatenate([key()*1.9,key()*1.2]),key=key,wire=pop,pop=pop,run=lambda:tone([520,780],.1,.5),done=done)
    for t,k in json.load(open(v+'.json')):
        x=E[k]();p=int(t*SR);x=x[:max(0,len(a)-p)];a[p:p+len(x)]+=x*.55
    f=int(.8*SR);a[-f:]*=np.linspace(1,0,f);a=np.tanh(a*1.2);a=a/abs(a).max()*.8
    w=wave.open('/tmp/s.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((a*32767).astype('<i2').tobytes());w.close()
    subprocess.run(['ffmpeg','-v','error','-y','-i',v,'-i','/tmp/s.wav','-c:v','copy','-af','loudnorm=I=-17:TP=-1.5','-ar','48000','-c:a','aac','-b:a','160k','-movflags','+faststart',f'send/{name}.mp4'],check=True);print(name,T)
