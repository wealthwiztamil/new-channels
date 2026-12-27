"""voices.py <folder of runs> <store>: takes every finished recording (runs/<job>/voice/<id>.wav), cuts the silence, keeps one file per sentence in <store>
and <store>/index.json {sentence without signs: file}. The store lives in the PRIVATE repository only (branch new-channels-voices)."""
import glob,json,os,re,sys,numpy as np,soundfile as sf
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));norm=lambda t:re.sub(r'\W','',t)
def trim(x,r,pad=.05):
    e=np.convolve(abs(x),np.ones(int(.02*r))/int(.02*r),'same');k=np.where(e>.012*max(1e-3,abs(x).max()/.6))[0];return x[max(0,k[0]-int(pad*r)):k[-1]+int(pad*r)]
def pauses(x,r,mx=.42):
    e=np.convolve(abs(x),np.ones(int(.03*r))/int(.03*r),'same');q=e<.01;out=[];i=0
    while i<len(x):
        j=i
        while j<len(x) and q[j]==q[i]:j+=1
        s=x[i:j]
        if q[i] and len(s)>mx*r:h=int(mx*r/2);s=np.concatenate([s[:h],s[-h:]])
        out.append(s);i=j
    return np.concatenate(out)
def syl(t):return sum(1 for i,c in enumerate(t) if 'அ'<=c<='ஹ' and t[i+1:i+2]!='்')
def add(I,S,t,x,r,name):
    f=re.sub(r'[^\w.-]','_',name)+'.wav';sf.write(f'{S}/{f}',x,r,subtype='PCM_16');I[norm(t)]=f
if __name__=='__main__':
    A,S=sys.argv[1:3];os.makedirs(S,exist_ok=True);F=S+'/index.json';I=json.load(open(F)) if os.path.exists(F) else {};n=0;odd=[]
    for d in sorted(glob.glob(A+'/*/')):
        job=os.path.basename(d[:-1]);J=f'{R}/voice/{job}.json'
        if not os.path.exists(J):print('no lines for',job);continue
        for l in json.load(open(J))['lines']:
            c=sorted(glob.glob(f"{d}voice/{l['id']}.wav")+glob.glob(f"{d}voice_en/{l['id']}_s*.wav")+glob.glob(f"{d}voice_en/{l['id']}.wav"))
            if not c:print('missing',job,l['id']);continue
            x,r=sf.read(c[0]);x=x if x.ndim==1 else x[:,0]
            if abs(x).max()<.01:print('silent',job,l['id']);continue
            x=pauses(trim(x,r),r);add(I,S,l['text'],x,r,job+'__'+l['id']);n+=1;k=syl(l['text'])
            if k>12 and not 3.6<=k/(len(x)/r)<=8.6:odd.append((job,l['id'],round(k/(len(x)/r),1)))
    json.dump(I,open(F,'w'),ensure_ascii=False,indent=0);print(n,'recordings kept;',len(I),'sentences in the store; odd speed:',odd)
