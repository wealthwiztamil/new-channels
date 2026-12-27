import sys
exec(open('chk.py').read().split("E_=rec('en')")[0])
R_=rec('ta')
for k in sys.argv[1:]:
    for i,t,_ in V[k]:
        if not os.path.exists(f'a/{k}_{i}.wav'):continue
        x,r=sf.read(f'a/{k}_{i}.wav');h=hear(R_,x,r);c=lambda s:re.sub(r'[^\u0b85-\u0bb9]','',s);a,b=c(t),c(h);m=difflib.SequenceMatcher(None,a[:len(b)+2],b).ratio();print(k,i,round(m,2),h[:80],flush=True)
