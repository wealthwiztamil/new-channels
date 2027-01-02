"""retime.py <film.mp4> <old dur.json> <new dur.json> <out.mp4> [new.mp4:beats,...]: every step of the film is stretched to the true length of its spoken line; steps drawn again are taken from new films (their pictures already have the new length)"""
import sys,json,cv2,numpy as np,subprocess
f,a,b,out=sys.argv[1:5];A=json.load(open(a));B=json.load(open(b));F=24;st=lambda D:[sum(D[:i]) for i in range(len(D)+1)];SA,SB=st(A),st(B);NEW={}
for q in sys.argv[5:]:p,l=q.split(':');[NEW.__setitem__(int(x),p) for x in l.split(',')]
P=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
fl=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST);C={}
def rd(p,i,z):
    if p not in C or C[p][1]>i+2 or C[p][1]<i-60:c=cv2.VideoCapture(p);c.set(cv2.CAP_PROP_POS_FRAMES,max(0,i));C[p]=[c,i,{}]
    c=C[p]
    while i not in c[2]:
        ok,m=c[0].read()
        if not ok:return c[2][max(c[2])]
        c[2][c[1]]=m;c[1]+=1
        for k in [k for k in c[2] if k<i-3]:del c[2][k]
    return c[2][i]
yy,xx=np.mgrid[0:1920,0:1080].astype(np.float32);N={}
for i in range(len(B)):
    n0,n1=round(SB[i]*F),round(SB[i+1]*F);m0,m1=round(SA[i]*F),round(SA[i+1]*F)
    for j in range(n0,n1):
        if i in NEW:P.stdin.write(rd(NEW[i],N.setdefault(NEW[i],0),0).tobytes());N[NEW[i]]+=1;continue
        u=(j-n0)/max(1,n1-n0)*(m1-m0);k=int(u);w=u-k;p=rd(f,m0+min(k,m1-m0-1),0)
        if w>.06 and m0+k+1<m1:
            q=rd(f,m0+k+1,0)
            if w>.94:p=q
            else:
                g1,g2=[cv2.resize(cv2.cvtColor(z,cv2.COLOR_BGR2GRAY),(540,960)) for z in(p,q)];v=cv2.resize(fl.calc(g1,g2,None),(1080,1920))*2
                if np.abs(v).mean()<30:p=cv2.addWeighted(cv2.remap(p,xx-v[...,0]*w,yy-v[...,1]*w,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),1-w,cv2.remap(q,xx+v[...,0]*(1-w),yy+v[...,1]*(1-w),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),w,0)
        P.stdin.write(p.tobytes())
P.stdin.close();P.wait();print(out,SB[-1])
