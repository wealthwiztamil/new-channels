import glob,os,numpy as np,soundfile as sf,re,difflib,shutil,json
from scripts3 import V,syl
from scipy.signal import resample_poly
os.makedirs('a',exist_ok=True);B='out/runs/newch2'
def trim(x,r,pad=.05):
    e=np.convolve(abs(x),np.ones(int(.02*r))/int(.02*r),'same');k=np.where(e>.012*max(1e-3,abs(x).max()/.6))[0];return x[max(0,k[0]-int(pad*r)):k[-1]+int(pad*r)]
def pauses(x,r,mx=.32):  # shorten long silences
    e=np.convolve(abs(x),np.ones(int(.03*r))/int(.03*r),'same');q=e<.01;out=[];i=0;cuts=0
    while i<len(x):
        j=i
        while j<len(x) and q[j]==q[i]:j+=1
        s=x[i:j]
        if q[i] and len(s)>mx*r:h=int(mx*r/2);s=np.concatenate([s[:h],s[-h:]]);cuts+=1
        out.append(s);i=j
    return np.concatenate(out),cuts
import sherpa_onnx
d='/home/claude/samples/sherpa-onnx-whisper-small/'
f=lambda p:[x for x in glob.glob(d+p) if 1][0]
rec=lambda l:sherpa_onnx.OfflineRecognizer.from_whisper(encoder=f('*encoder*int8*'),decoder=f('*decoder*int8*'),tokens=f('*tokens.txt'),language=l,num_threads=2)
def hear(R,x,r):
    s=R.create_stream();s.accept_waveform(16000,resample_poly(x,16000//np.gcd(16000,r),r//np.gcd(16000,r)).astype('float32'));R.decode_stream(s);return s.result.text
E_=rec('en');norm=lambda s:re.sub(r'[^a-z0-9 ]','',s.lower()).split()
for i,t,_ in V['us']:
    best=None
    for p in sorted(glob.glob(f'{B}/voice_en/us_{i}_s*.wav')):
        x,r=sf.read(p);x=trim(x,r);x,c=pauses(x,r);h=hear(E_,x,r);m=difflib.SequenceMatcher(None,norm(t),norm(h)).ratio();q=(m,-abs(len(x)/r-len(t)/14.0)/10,p,h,len(x)/r)
        if best is None or m+q[1]>best[0]+best[1]:best=q;sf.write(f'a/us_{i}.wav',x,r,subtype='PCM_16')
    print(i,best and (round(best[0],2),round(best[4],1),round(len(t.split())/best[4]*60),'wpm',best[3] if best[0]<.85 else ''),flush=True)
