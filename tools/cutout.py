"""cutout.py <folder>: the person or object of each picture alone, without its background (<name>.png), for the thumbnails"""
import glob,os,sys
from PIL import Image
from rembg import new_session,remove
S=None
for f in sorted(glob.glob(sys.argv[1]+'/*.jpg')):
    o=f[:-4]+'.png'
    if os.path.exists(o):continue
    S=S or new_session('isnet-general-use');I=remove(Image.open(f).convert('RGB'),session=S,post_process_mask=True);A=I.getchannel('A').point(lambda v:255 if v>60 else 0);b=A.getbbox();part=A.histogram()[255]/(I.width*I.height)
    if not b or part<.08 or part>.75:print(f,'no clear subject',round(part,2));continue
    I.crop(b).save(o);print(o,b)
