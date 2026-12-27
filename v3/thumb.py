"""thumb.py <picture> <out.jpg> <small line> <big line> <yellow line> [x y zoom flip-side]: a YouTube thumbnail, 1280x720. Few big words left, picture right; bottom right stays free for the length."""
import sys
from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageFilter
def make(bg,out,small,big,yel,x=0.,y=0.,z=1.,font='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'):
    I=Image.open(bg).convert('RGB');w,h=I.size;cw=w/z;ch=cw*9/16;a=x*(w-cw);b=y*(h-ch);I=I.crop((int(a),int(b),int(a+cw),int(b+ch))).resize((1280,720),3).filter(ImageFilter.UnsharpMask(3,90,2));I=ImageEnhance.Contrast(I).enhance(1.15)
    m=Image.linear_gradient('L').rotate(-90).resize((1280,720)).point(lambda v:max(0,min(245,int((v-95)*2.6))));I.paste((9,14,38),(0,0),m);d=ImageDraw.Draw(I)
    def fit(t,W,H):
        s=H
        while ImageFont.truetype(font,s).getbbox(t)[2]>W:s-=4
        return ImageFont.truetype(font,s)
    Y=46
    for t,W,H,c in((small,500,118,'white'),(big,500,118,'white'),(yel,640,330,'#ffd43b')):
        f=fit(t,W,H);q=f.getbbox(t);d.text((48+5,Y-q[1]+7),t,font=f,fill=(0,0,0));d.text((48,Y-q[1]),t,font=f,fill=c,stroke_width=3,stroke_fill=(9,14,38));Y+=q[3]-q[1]+40
    I.save(out,quality=92,subsampling=0);return I
if __name__=='__main__':a=sys.argv[1:];make(*a[:5],*map(float,a[5:8]))
