"""voice_in.py <folder> <voice prefix> <n>: cuts the silence, writes the line lengths (dur.json) and the mouth of the jester (/tmp/env.json) and clean wavs into /tmp/vc"""
import sys,wave,json,os,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));d,p,n=sys.argv[1],sys.argv[2],int(sys.argv[3]);os.makedirs('/tmp/vc',exist_ok=True);D=[];E={}
for i in range(1,n+1):
    w=wave.open(f'{d}/{p}b{i:02d}.wav');sr=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768;e=np.sqrt(np.convolve(x*x,np.ones(480)/480,'same'));k=np.where(e>.05*e.max())[0];a,b=max(0,k[0]-int(.04*sr)),min(len(x),k[-1]+int(.12*sr));x=x[a:b];m=int(.01*sr);x[:m]*=np.linspace(0,1,m);x[-m:]*=np.linspace(1,0,m)
    o=wave.open(f'/tmp/vc/b{i:02d}.wav','wb');o.setnchannels(1);o.setsampwidth(2);o.setframerate(sr);o.writeframes((x*32767).astype(np.int16).tobytes());o.close();D.append(round(len(x)/sr+(.45 if i<n else 1.3),2))
    if i in(1,n):
        q=sr//24;r=np.array([np.sqrt(np.mean(x[j:j+q]**2)) for j in range(0,len(x),q)]);r=np.clip(r/np.percentile(r,92),0,1)**.8;r[r<.12]=0;E[str(i-1)]=[0]*3+[round(float(v),2) for v in r]+[0]*60
json.dump(D,open(HERE+'/dur.json','w'));json.dump(E,open('/tmp/env.json','w'));print(D,round(sum(D),1))
