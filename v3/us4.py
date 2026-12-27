exec(open('chk.py').read().split("for i,t,_ in V['us']")[0])
for i in('b1','b2','m4'):
    for p in sorted(glob.glob(f'out/runs/newch7/voice_en/usn_{i}_s*.wav')):
        x,r=sf.read(p);x=trim(x,r);x,c=pauses(x,r);print(p[-9:],round(len(x)/r,1),hear(E_,x,r),flush=True)
for k in('prn_n1','pon_k1','pon_b1'):
    x,r=sf.read(f'a/{k}.wav');e=np.convolve(abs(x),np.ones(int(.02*r))/int(.02*r),'same')<.012;o=[];i=0
    while i<len(x):
        j=i
        while j<len(x) and e[j]==e[i]:j+=1
        if e[i] and j-i>.09*r:o.append((round(i/r,2),round((j-i)/r,2)))
        i=j
    print(k,round(len(x)/r,1),o)
