import glob,sys
from PIL import Image
L=[f for f in sorted(glob.glob('out/*.png')) if not f.endswith('_d.png') and f!='out/t1.png' and (len(sys.argv)<2 or f.split('/')[-1][:-4] in sys.argv[1:])];c=4 if len(L)>6 else 2;w=560 if c==4 else 900;h=w*9//16
S=Image.new('RGB',(c*w,-(-len(L)//c)*h))
for i,f in enumerate(L):S.paste(Image.open(f).convert('RGB').resize((w,h)),(i%c*w,i//c*h))
S.save('sc.jpg');print([f[4:-4] for f in L])
