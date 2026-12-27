def ins(f,before,add):
    t=open(f).read();i=t.index('['+before);open(f,'w').write(t[:i]+add.strip()+'\n'+t[i:])
def rep(f,a,b):
    t=open(f).read();assert a in t,a;open(f,'w').write(t.replace(a,b))
