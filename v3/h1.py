exec(open('chk.py').read().split("E_=rec('en')")[0])
R_=rec('ta');x,r=sf.read('a/bhg_b1.wav')
q=np.where(x==0)[0];seg=[];i=0
z=(np.convolve((x==0),np.ones(2400),'same')>2390)
e=np.flatnonzero(np.diff(np.r_[0,(~z).astype(int),0]));P=list(zip(e[::2],e[1::2]))
for a,b in P:
    print(round(a/r,2),round(b/r,2),hear(R_,np.r_[np.zeros(4800),x[a:b],np.zeros(4800)],r),'||',hear(R_,np.r_[np.zeros(4800),x[a:a+int(.6*r)],np.zeros(9600)],r))
