"""film.py <key>: moving-camera frames from the photo-real stills and their depth"""
import sys,cv2,numpy as np,json,os
import b2
from scripts3 import syl
k=sys.argv[1];only=sys.argv[2:];d=b2.spec(k);A='/home/claude/ast/out/';os.makedirs('film',exist_ok=True)
S=dict(vaz=dict(a1=[('wheel1','l'),('தன் தேரோட','bell1','in')],a2=[('dusk1','in')],b1=[('leaf1','r')],b2=[('rain1','in'),('வெளியூர்','wait1','l')],b3=[('wait1','out'),('அவர் வந்துட்டே','dusk1','l')],b4=[('wheel1','r')],c1=[('bee1','r')],c2=[('bee1','in'),('அதனால','bell1','l')],c3=[('wheel1','out')],c4=[('bee1','out')],d1=[('leaf1','in')],d2=[('horn1','in')],d3=[('head1','l')],d4=[('night1','in')],d5=[('wait1','r')],e1=[('horn1','r')],e2=[('bell1','r')],e3=[('dusk1','out')]),
 una=dict(a1=[('msg1','in'),('அது தான்','done1','in')],a2=[('brain1','r')],b1=[('tea1','l')],b2=[('menu1','in')],b3=[('tea1','in'),('காசு','cash1','in')],b4=[('cash1','l')],b5=[('menu1','l')],c1=[('done1','l')],c2=[('goal1','in')],c3=[('brain1','in')],c4=[('tools1','r')],c5=[('note1','in')],c6=[('tools1','in')],e1=[('msg1','r')],e2=[('done1','r')],e3=[('brain1','l')],f1=[('home1','in')],f2=[('tea1','out')]))[k]
W,H=1920,1080;yy,xx=np.mgrid[0:H,0:W].astype(np.float32);X=xx-W/2;Y=yy-H/2;C={}
def get(n):
    if n not in C:
        im=cv2.imread(A+n+'.png');im=im if im.shape[1]==1920 else cv2.resize(im,(1920,1080),interpolation=cv2.INTER_CUBIC);q=cv2.imread(A+n+'_d.png',0).astype(np.float32)/255;hi=np.percentile(q,99.5)+1e-3;q=np.clip(q/hi,0,1);q=cv2.dilate(q,np.ones((9,9)));q=cv2.GaussianBlur(q,(0,0),9);C[n]=(im,cv2.resize(q,(W,H)) if n not in('wheel1','dusk1','wait1') else np.full((H,W),.45,np.float32))
    return C[n]
J={}
for a,i in enumerate(d['ids']):
    if i not in S:continue
    L=d['len'][i];nx=d['ids'][a+1] if a+1<len(d['ids']) else None;end=(d['T'][nx]-d['T'][i]) if nx else L+4;N=int((end+.1)*30)+2;J[i]=N
    if only and i not in only:continue
    say=d['say'][i];cut=[]
    for s in S[i]:
        if len(s)==2:cut.append((0,*s))
        else:q=say.index(s[0]);cut.append((syl(say[:q])/syl(say)*L,s[1],s[2]))
    for f in range(N):
        if os.environ.get('ONE') and f not in(int(L*.95*30),int(L*.95*30)+1,int(L*.45*30),int(L*.45*30)+1):continue
        t=f/30;j=max(x for x in range(len(cut)) if t>=cut[x][0]);t0,n,m=cut[j];t1=cut[j+1][0] if j+1<len(cut) else end+.1
        T=max(6,t1-t0);u=(t-t0)/T;u=u*.85+.15*u*u*(3-2*u);im,q=get(n);r=2*u-1
        z=1.10+{'in':.13*u*(.35+q),'out':.13*(1-u)*(.35+q)}.get(m,.03+.02*u*(.3+q));dx={'l':-1,'r':1}.get(m,.12)*r*46*(.15+q);dy=np.float32(4*np.sin(t*.9))
        mx=X/z+W/2+dx;my=Y/z+H/2+dy;o=cv2.remap(im,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
        if j and t-t0<.25:   # short dissolve between two pictures of one line
            pn=cut[j-1][1];pi,pq=get(pn);pz=1.13+.05*pq;p=cv2.remap(pi,(X/pz+W/2).astype(np.float32),(Y/pz+H/2).astype(np.float32),cv2.INTER_LINEAR);w=(t-t0)/.25;o=cv2.addWeighted(o,w,p,1-w,0)
        cv2.imwrite(f'film/{k}_{i}_{f:04d}.jpg',o,[1,90])
    print(i,N,flush=True)
json.dump(J,open(f'film/{k}.json','w'))
