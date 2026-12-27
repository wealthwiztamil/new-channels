"""thumb.py <picture> <out.jpg> "white:LINE" "yellow:LINE" ...: a YouTube thumbnail, 1280x720. Words on the dark left side (2-6 huge words), picture right, bottom right free for the length.
Colours: white, yellow, red, cyan. Tamil in Anek Tamil ExtraBold, English in Anton. Needs Pillow with raqm (Tamil letters join right)."""
import os,re,sys
from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageFilter,features
H=os.path.dirname(os.path.abspath(__file__));C=dict(white='white',yellow='#ffd500',red='#ff2d2d',cyan='#22e6ff')
def font(t,s):
    if re.search('[\u0b80-\u0bff]',t):f=ImageFont.truetype(H+'/AnekTamil-Variable.ttf',s,layout_engine=ImageFont.Layout.RAQM);f.set_variation_by_axes([100,800] if f.get_variation_axes()[0]['maximum']<=130 and f.get_variation_axes()[0]['minimum']<100 else [800,100]);return f
    return ImageFont.truetype(next(p for p in(H+'/Anton-Regular.ttf','/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf') if os.path.exists(p)),s)
def make(bg,out,lines,W=700,top=50,bottom=650):
    assert features.check('raqm'),'Pillow without raqm: Tamil would break'
    I=Image.open(bg).convert('RGB').resize((1280,720),3);I=ImageEnhance.Color(ImageEnhance.Contrast(I).enhance(1.08)).enhance(1.12)
    m=Image.linear_gradient('L').rotate(-90).resize((1280,720)).point(lambda v:max(0,min(225,int((v-110)*2.4))));I.paste((6,9,24),(0,0),m)
    F=[]
    for l in lines:
        c,t=l.split(':',1);s=300
        while font(t,s).getbbox(t)[2]-font(t,s).getbbox(t)[0]>W:s-=6
        F.append([C[c],t,s])
    gap=30;h=lambda k:sum((lambda q:q[3]-q[1])(font(t,max(40,int(s*k))).getbbox(t)) for _,t,s in F)+gap*(len(F)-1);k=1.
    while h(k)>bottom-top:k-=.03
    y=(720-h(k))/2;S=Image.new('RGBA',I.size);d=ImageDraw.Draw(S);G=Image.new('L',I.size);g=ImageDraw.Draw(G)
    for c,t,s in F:
        f=font(t,int(s*k));b=f.getbbox(t);x=44-b[0];g.text((x,y-b[1]+6),t,font=f,fill=255,stroke_width=14);d.text((x,y-b[1]),t,font=f,fill=c,stroke_width=5,stroke_fill='#05070f');y+=b[3]-b[1]+gap
    I.paste((0,0,0),(0,0),G.filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*.8)));I.paste(S,(0,0),S);I.save(out,quality=92,subsampling=0)
if __name__=='__main__':make(sys.argv[1],sys.argv[2],sys.argv[3:])
