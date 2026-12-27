exec(open('chk.py').read().split("for i,t,_ in V['us']")[0])
T_=rec('ta')
for i,t,_ in V['usn']:
    P=sorted(glob.glob(f'out/runs/newch[79]/voice_en/usn_{i}_s*.wav'))
    if not P:continue
    best=None
    for p in P:
        x,r=sf.read(p);x=trim(x,r);x,c=pauses(x,r);h=hear(E_,x,r);m=difflib.SequenceMatcher(None,norm(t),norm(h)).ratio();q=m-abs(len(x)/r-len(t)/14.0)/10
        if best is None or q>best[0]:best=(q,m,h,len(x)/r);sf.write(f'a/usn_{i}.wav',x,r,subtype='PCM_16')
    print(i,round(best[1],2),round(best[3],1),round(len(t.split())/best[3]*60),'wpm',best[2] if best[1]<.9 else '',flush=True)
for k,i in(('prn','n1'),('pon','j1'),('pon','j2'),('pon','k1'),('prn','a1'),('pon','a1'),('les','b1'),('prn','a4'),('pon','a3')):
    x,r=sf.read(f'a/{k}_{i}.wav');print(k,i,round(len(x)/r,1),hear(T_,x,r),'| SCRIPT',next(t for a,t,_ in V[k] if a==i),flush=True)
