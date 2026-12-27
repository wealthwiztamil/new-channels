"""film2.py [ids]: frames for the realistic engine minute (key enr); ONE=1 only test frames"""
import sys,cv2,numpy as np,json,os,math
import b2
A='/home/claude/ast/out/';k='enr';d=b2.spec(k);only=sys.argv[1:];ONE=os.environ.get('ONE');os.makedirs('film',exist_ok=True)
W,H=1920,1080;NF=96;BG=cv2.resize(cv2.imread(A+'shopb.png'),(2400,1350));P=json.load(open(A+'cut.json'));X0=round(.14*2400)
C={};FL={}
def eng(i):
    i%=NF
    if i not in C:
        p=A+f'eng/{i:03d}.png'
        if not os.path.exists(p):   # draft: nearest finished frame
            have=sorted(int(f[:3]) for f in os.listdir(A+'eng'));j=min(have,key=lambda q:abs(q-i));p=A+f'eng/{j:03d}.png'
        e=cv2.imread(p,-1);h,w=e.shape[:2];a=e[...,3:].astype(np.float32)/255;B=BG[:h,X0:X0+w].astype(np.float32);C[i]=(B*(1-a)+e[...,:3]*a).astype(np.uint8)
    return C[i]
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);gy,gx=None,None
def at(ph):
    global gx,gy
    i=int(math.floor(ph));f=ph-i;a=eng(i)
    if f<.02:return a
    b=eng(i+1)
    if i%NF not in FL:
        s=lambda q:cv2.cvtColor(cv2.resize(q,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY);u,v=s(a),s(b);z=lambda F:cv2.resize(F,(a.shape[1],a.shape[0]))*2;FL[i%NF]=(z(dis.calc(u,v,None)),z(dis.calc(v,u,None)))
        while len(FL)>30:FL.pop(next(iter(FL)))
    if gx is None:gy,gx=np.mgrid[0:a.shape[0],0:a.shape[1]].astype(np.float32)
    F,G=FL[i%NF];r=lambda im,U,t:cv2.remap(im,gx+U[...,0]*t,gy+U[...,1]*t,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);return cv2.addWeighted(r(a,G,f),1-f,r(b,F,1-f),f,0)
ss=lambda x:(lambda q:q*q*(3-2*q))(min(1,max(0,x)))
full=(1.0,960,540);head=(1.75,860,330);cham=(1.62,850,470)       # zoom, centre in 1920x1080
def cam(a,b,u):return[a[i]+(b[i]-a[i])*ss(u) for i in range(3)]
# per line: phase(t,L,end) in frames, camera(u)
E_=dict(
 b1=(lambda t,L,e:t/3.4*NF,lambda t,L,e:cam(full,(1.10,930,560),t/e)),
 b2=(lambda t,L,e:10+t/7.0*NF,lambda t,L,e:cam((1.10,930,560),head,t/1.4)),
 c0=(lambda t,L,e:NF*(t/2.3),lambda t,L,e:cam(full,(1.05,950,545),t/e)),
 c1=(lambda t,L,e:1+22.5*min(1,t/e),lambda t,L,e:cam((1.05,950,545),cham,t/1.6)),
 c2=(lambda t,L,e:3+20.5*ss(min(1,t/4.6)),lambda t,L,e:cam(cham,(1.72,850,480),t/e)),
 d1=(lambda t,L,e:24.5+22.5*ss(min(1,t/3.7)),lambda t,L,e:cam((1.55,850,480),(1.72,850,450),t/e)),
 e1=(lambda t,L,e:46.6+.8*ss(t/1.7) if t<1.7 else 47.4+23.6*min(1,((t-1.7)/2.9))**.8 if t<4.6 else 71,lambda t,L,e:cam((1.85,850,420),(1.55,850,490),(t-1.5)/1.5)),
 f1=(lambda t,L,e:72+23.4*ss(min(1,t/5)),lambda t,L,e:cam((1.55,850,480),(1.25,930,500),t/e)),
 g1=(lambda t,L,e:NF*t/2.9,lambda t,L,e:cam(full,(1.06,950,545),t/e)))
B_=dict(a1=[('bike3',0,1.98,'in'),('bike1',1.98,3.3,'l'),('bike2',3.3,99,'in')],a2=[('bike4',0,1.2,'l'),('bike2',1.2,99,'in')])
SRC={}
def still(n):
    if n not in SRC:
        p=A+n+'.png'
        if not os.path.exists(p):p=A+'bike1.png'
        im=cv2.imread(p);q=cv2.imread(p[:-4]+'_d.png',0).astype(np.float32)/255;q=np.clip(q/(np.percentile(q,99.5)+1e-3),0,1);q=cv2.GaussianBlur(cv2.dilate(q,np.ones((9,9))),(0,0),9);SRC[n]=(im,cv2.resize(q,(W,H)))
    return SRC[n]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);X=xx-W/2;Y=yy-H/2
J={};M={}
for a,i in enumerate(d['ids']):
    L=d['len'][i];nx=d['ids'][a+1] if a+1<len(d['ids']) else None;end=(d['T'][nx]-d['T'][i]) if nx else L+3;N=int((end+.1)*30)+2;J[i]=N;M[i]=[]
    for f in range(N):
        t=f/30;go=not(only and i not in only) and not(ONE and not 0<=f-int(L*28.5)<=3)
        if i in B_:
            if not go:continue
            n,t0,t1,m=next(q for q in B_[i] if q[1]<=t<q[2]);t1=min(t1,end+.1);u=(t-t0)/(t1-t0);im,q=still(n)
            z=1.07+(.12*u*(.35+q) if m=='in' else .02*u);dx=(-1 if m=='l' else .1)*(2*u-1)*46*(.15+q);jit=1.6*math.sin(t*61)*(i=='a1')*(.3+min(1,t/2))   # engine shake
            o=cv2.remap(im,(X/z+W/2+dx).astype(np.float32),(Y/z+H/2+jit*q).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
        else:
            ph,cm=E_[i];p=ph(t,L,end);z,cx,cy=cm(t,L,end);cx=max(W/2/z,min(W-W/2/z,cx+(0 if z<1.2 else 150)));cy=max(H/2/z,min(H-H/2/z,cy));M[i].append([round(p,3),round(z,4),round(cx,1),round(cy,1)])
            if not go:continue
            e=at(p);big=BG.copy();big[:e.shape[0],X0:X0+e.shape[1]]=e;S=np.float32([[z/1.25,0,W/2-cx*z],[0,z/1.25,H/2-cy*z]]);o=cv2.warpAffine(big,S,(W,H),flags=cv2.INTER_AREA if z<1.25 else cv2.INTER_CUBIC)
        cv2.imwrite(f'film/{k}_{i}_{f:04d}.jpg',o,[1,91])
    print(i,N,flush=True)
json.dump(J,open(f'film/{k}.json','w'));json.dump(dict(m=M,p=P),open(f'film/{k}_m.json','w'))
