import soundfile as sf,numpy as np,json
exec(open('chk.py').read().split('import sherpa_onnx')[0])
o=[];mk={};S=lambda s,r:np.zeros(int(s*r));W=dict(g3='ஒன்,',g4='டூ,',g5='த்ரீ,',g6='ஃபோர்,',g7='ஃபைவ்,')
for i,g in(('g1',.6),('g2',1.0),('g3',.8),('g4',.8),('g5',.8),('g6',.8),('g7',0)):
    x,r=sf.read(sorted(glob.glob(f'out/runs/newch1[01]*/voice/bhg_{i}.wav'))[0]);x,_=pauses(trim(x,r,.03),r,.5)
    if i in W:mk[W[i]]=round(sum(map(len,o))/r,2)
    print(i,round(len(x)/r,2));o+=[x,S(g,r)]
y=np.concatenate(o);sf.write('a/bhg_b1.wav',y,r,subtype='PCM_16');json.dump({'b1':mk},open('mk_bhg.json','w'),ensure_ascii=False);print(len(y)/r,mk)
