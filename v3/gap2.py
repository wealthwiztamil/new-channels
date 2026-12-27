import soundfile as sf,numpy as np,json
x,r=sf.read('out/runs/newch9/voice/bho_b1.wav') if 0 else sf.read('a/bhg_b1.wav')
z=(np.convolve((x==0),np.ones(2400),'same')>2390);e=np.flatnonzero(np.diff(np.r_[0,(~z).astype(int),0]));P=[x[a:b] for a,b in zip(e[::2],e[1::2])]
P=[p[np.flatnonzero(abs(p)>0)[0]:np.flatnonzero(abs(p)>0)[-1]+1] for p in P]
def fd(p,ms=12):
    p=p.copy();n=int(ms*r/1000);p[:n]*=np.linspace(0,1,n);p[-n:]*=np.linspace(1,0,n);return p
def split(p):
    h=int(.01*r);en=np.array([np.sqrt((p[i:i+2*h]**2).mean()) for i in range(0,len(p)-2*h,h)]);on=np.argmax(en>.05);a,b=on+14,on+42;c=(a+np.argmin(en[a:b]))*h+h;print('number',round((c-on*h)/r,2),'s; dip',round(20*np.log10(en[a:b].min()+1e-9)));return fd(p[:c]),fd(p[c:])
S=lambda s:np.zeros(int(s*r))
four=P[5],P[6];pts=[split(P[2]),split(P[3]),split(P[4]),(fd(P[5]),fd(P[6])),split(P[7])]
o=[fd(P[0]),S(.6),fd(P[1]),S(1.1)];mk={}
for w,(a,b) in zip(['ஒன்,','டூ,','த்ரீ,','ஃபோர்,','ஃபைவ்,'],pts):
    mk[w]=round(sum(map(len,o))/r,2);o+=[a,S(.42),b,S(.75)]
y=np.concatenate(o[:-1]);sf.write('a/bhg_b1.wav',y,r,subtype='PCM_16');json.dump({'b1':mk},open('mk_bhg.json','w'),ensure_ascii=False);print(len(y)/r,mk)
