import glob,cv2,numpy as np,json,sys
M=json.load(open('plan/pictures-map.json'));L=[(k,f'/tmp/picsin/{v}.jpg') for k,v in M.items()];import os;L=[x for x in L if os.path.exists(x[1])];a,b=map(int,sys.argv[1:]);I=[]
for k,p in L[a:b]:
    m=cv2.resize(cv2.imread(p),(300,169));cv2.putText(m,k,(4,163),0,.45,(0,0,0),3);cv2.putText(m,k,(4,163),0,.45,(255,255,255),1);I.append(m)
while len(I)%7:I.append(np.zeros_like(I[0]))
cv2.imwrite(f'/tmp/p{a}.jpg',np.vstack([np.hstack(I[i:i+7]) for i in range(0,len(I),7)]))
