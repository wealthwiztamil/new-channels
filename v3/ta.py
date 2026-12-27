import soundfile as sf,numpy as np
from scripts3 import V,syl
exec(open('chk.py').read().split('import sherpa_onnx')[0])
import sys
for k in sys.argv[1:]:
    o=[];C=0
    for i,t,_ in V[k]:
        import glob
        g=sorted(glob.glob(f'out/runs/newch*/voice/{k}_{i}.wav'),key=lambda p:('newch1' in p,p))
        if not g:print('missing',k,i);continue
        x,r=sf.read(g[-1]);a=len(x)/r;x=trim(x,r,.04);x,c=pauses(x,r,.5 if k in("vaz","una") else .36);C+=c;sf.write(f'a/{k}_{i}.wav',x,r,subtype='PCM_16');o.append((i,round(syl(t)/(len(x)/r),1),round(len(x)/r,1),c))
    print(k,round(sum(z[2] for z in o)),'s, cuts',C,'syl/s',np.round(np.percentile([z[1] for z in o],[0,50,100]),1),[z for z in o if z[1]>7.6 or z[1]<5.3])
