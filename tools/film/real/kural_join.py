"""kural_join.py <stone frames> <out.mp4> <pics folder>: paintings (the owner's own) with a living camera, dust and light, and the stone pictures in between"""
import sys,json,os,cv2,numpy as np,subprocess,math
HERE=os.path.dirname(os.path.abspath(__file__));D=json.load(open(HERE+'/kural-dur.json'));ST=[sum(D[:i]) for i in range(len(D)+1)];S,OUT,PC=sys.argv[1:4];W,H,F=1920,1080,24
M=json.load(open(HERE+'/../../../plan/pictures-map.json'));im={}
def pic(k):
    if k not in im:im[k]=cv2.resize(cv2.imread(f"{PC}/{M['vazhi_kural_'+k]}.jpg"),(2880,1620),interpolation=cv2.INTER_CUBIC)
    return im[k]
# line -> parts (painting, from x,y,zoom, to x,y,zoom, share of the line)
P={0:[('04',.5,.5,1.05,.62,.42,1.5,.55),('03',.5,.55,1.1,.55,.62,1.9,.45)],1:[('02',.45,.5,1.05,.62,.45,1.5,1)],5:[('01',.5,.5,1.0,.42,.5,1.35,.5),('01',.62,.45,1.9,.64,.5,2.3,.5)],6:[('01',.68,.42,2.3,.6,.45,1.7,.45),('02',.55,.4,1.3,.86,.4,2.2,.55)],9:[('04',.25,.45,1.9,.6,.5,1.05,1)],10:[('16',.55,.3,1.5,.55,.35,1.1,.2),('03',.5,.55,1.3,.55,.62,2.1,.2),('21',.12,.4,2.2,.2,.3,1.5,.3),('04',.3,.4,1.2,.2,.3,2.1,.3)],11:[('18',.5,.5,1.05,.5,.5,1.35,.5),('14',.5,.5,1.0,.5,.42,1.3,.5)],12:[('24',.62,.5,1.0,.68,.25,1.6,1)]}
rng=np.random.default_rng(3);DU=rng.random((70,5));e=lambda k:k*k*(3-2*k)
yy,xx=np.mgrid[0:H,0:W];vig=(1-.38*(((xx-W/2)/(W*.62))**2+((yy-H/2)/(H*.72))**2).clip(0,1))[...,None]
def paint(b,k,t):
    L=P[b];c=0
    for i,q in enumerate(L):
        if k<c+q[7] or i==len(L)-1:break
        c+=q[7]
    u=e(min(1,max(0,(k-c)/q[7])));x,y,z=[q[1+j]+(q[4+j]-q[1+j])*u for j in range(3)];s=pic(q[0]);w,h=2880/z,1620/z;a=min(max(x*2880-w/2,0),2880-w);o=min(max(y*1620-h/2,0),1620-h)
    f=cv2.warpAffine(s,np.float32([[W/w,0,-a*W/w],[0,H/h,-o*H/h]]),(W,H),flags=cv2.INTER_AREA if z<1.4 else cv2.INTER_LINEAR).astype(np.float32)
    g=np.zeros((H,W),np.float32)
    for p in DU:cv2.circle(g,(int((p[0]+.02*math.sin(t*.6+p[2]*9)+t*.006*p[3])%1*W),int((p[1]-t*.02*(.4+p[3]))%1*H)),int(2+5*p[4]**3),float(.25+.5*(.5+.5*math.sin(t*2*p[3]+p[2]*20))),-1)
    f+=cv2.GaussianBlur(g,(0,0),2)[...,None]*np.array([120,190,255])*.55;return f*vig,c,i
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',OUT],stdin=subprocess.PIPE);last=None;key=None;fade=0;old=None
for f in range(round(ST[-1]*F)):
    t=f/F;b=0
    while b<len(D)-1 and t>=ST[b+1]:b+=1
    k=(t-ST[b])/D[b];i=0
    if b in P:n,_,i=paint(b,k,t)
    else:
        q=f'{S}/{f:05d}.jpg';n=cv2.resize(cv2.imread(q),(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32) if os.path.exists(q) else last*1
    kk=(b in P and(b,i)) or ('st' if b in(3,4) else b)
    if key is not None and kk!=key:old=last;fade=10
    key=kk
    if fade:fade-=1;a=1-fade/10;n=n*a+old*(1-a)
    last=n;p.stdin.write(n.clip(0,255).astype(np.uint8).tobytes())
p.stdin.close();p.wait();print(OUT,round(ST[-1],1))
