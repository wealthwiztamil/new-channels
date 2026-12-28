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
def fill(I,w,h):
    k=max(w/I.width,h/I.height);J=I.resize((max(w,round(I.width*k)),max(h,round(I.height*k))),3);x=(J.width-w)//2;y=(J.height-h)//2;return J.crop((x,y,x+w,y+h))
def words(I,L,box,align='l',k0=1.,plate=None):
    """the lines as large as the box allows; plate: colours behind each line"""
    x0,y0,w,h=box;F=[]
    for c,t in L:
        s=300;p=60 if plate else 0
        while s>40 and font(t,s).getbbox(t)[2]-font(t,s).getbbox(t)[0]>w-p:s-=5
        F.append([c,t,s])
    m=min(q[2] for q in F);F=[[c,t,min(s,int(m*1.5))] for c,t,s in F];gap=54 if plate else 26
    H_=lambda k:sum((lambda q:q[3]-q[1])(font(t,int(s*k)).getbbox(t)) for _,t,s in F)+gap*(len(F)-1)
    k=k0
    while H_(k)>h and k>.2:k-=.03
    y=y0+(h-H_(k))/2;S=Image.new('RGBA',I.size);d=ImageDraw.Draw(S);G=Image.new('L',I.size);g=ImageDraw.Draw(G)
    for i,(c,t,s) in enumerate(F):
        f=font(t,int(s*k));b=f.getbbox(t);tw,th=b[2]-b[0],b[3]-b[1];x=x0 if align=='l' else x0+(w-tw)/2 if align=='c' else x0+w-tw
        if plate:
            d.rounded_rectangle((x-26,y-20,x+tw+26,y+th+22),14,fill=plate[i%len(plate)]);g.rounded_rectangle((x-26,y-12,x+tw+26,y+th+34),14,fill=255);d.text((x-b[0],y-b[1]),t,font=f,fill=c)
        else:g.text((x-b[0],y-b[1]+6),t,font=f,fill=255,stroke_width=14);d.text((x-b[0],y-b[1]),t,font=f,fill=c,stroke_width=6,stroke_fill='#05070f')
        y+=th+gap
    I.paste((0,0,0),(0,0),G.filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*.75)));I.paste(S,(0,0),S);return I
def styled(pic,out,L,st,a='#123a63',b='#1f6fae',hi='#ffd500'):
    """five other arrangements, so that no two neighbours in the list look alike. L: [first words, second words]"""
    if st in(1,3,4):   # narrow room: a long line becomes two
        N=[]
        for c,l in zip(('white',hi),L):
            w=l.split();q=min(range(1,len(w)),key=lambda i:abs(len(' '.join(w[:i]))-len(' '.join(w[i:]))),default=0) if len(l)>11 and len(w)>1 else 0
            N+=[(c,' '.join(w[:q])),(c,' '.join(w[q:]))] if q else [(c,l)]
    else:N=list(zip(('white',hi),L))
    P=Image.open(pic).convert('RGB');P=ImageEnhance.Color(ImageEnhance.Contrast(P).enhance(1.08)).enhance(1.15);W,H_=1280,720;g=Image.linear_gradient('L')
    if st==0:   # words below on a dark foot
        I=fill(P,W,H_);m=g.resize((W,H_)).point(lambda v:max(0,min(240,int((v-85)*1.9))));I.paste((5,8,20),(0,0),m);words(I,N,(48,300,1000,372))
    elif st==1:   # slanted colour field left, picture right
        I=fill(P,900,H_);J=Image.new('RGB',(W,H_));J.paste(I,(380,0));c=Image.new('RGB',(W,H_),a);c.paste(Image.new('RGB',(W,H_),b),(0,0),g.resize((W,H_)));m=Image.new('L',(W*2,H_*2));ImageDraw.Draw(m).polygon([(0,0),(1500,0),(1180,1440),(0,1440)],fill=255);m=m.resize((W,H_),3);I=J
        e=Image.new('L',(W*2,H_*2));ImageDraw.Draw(e).polygon([(1500,0),(1540,0),(1220,1440),(1180,1440)],fill=255);I.paste(c,(0,0),m);I.paste(hi,(0,0),e.resize((W,H_),3));words(I,N,(44,60,560,600))
    elif st==2:   # two plates across the picture
        I=fill(P,W,H_);I=ImageEnhance.Brightness(I).enhance(.72);words(I,list(zip(('#101010','white'),L)),(60,120,1060,440),plate=[hi,'#d81f2a'])
    elif st==3:   # round window on a colour field
        I=Image.new('RGB',(W,H_),a);I.paste(Image.new('RGB',(W,H_),b),(0,0),g.rotate(90).resize((W,H_)));m=Image.new('L',(1400,1400));ImageDraw.Draw(m).ellipse((20,20,1380,1380),fill=255);m=m.resize((700,700),3);r=Image.new('L',(1500,1500));ImageDraw.Draw(r).ellipse((10,10,1490,1490),fill=255);I.paste(hi,(610,-15),r.resize((750,750),3));I.paste(fill(P,700,700),(635,10),m);words(I,N,(44,70,600,580))
    else:   # words right, picture left clear
        I=fill(P,W,H_);m=g.rotate(90).resize((W,H_)).point(lambda v:max(0,min(235,int((v-90)*2.2))));I.paste((6,9,24),(0,0),m);words(I,N,(560,90,676,520),align='r')
    I.save(out,quality=92,subsampling=0)
if __name__=='__main__':make(sys.argv[1],sys.argv[2],sys.argv[3:])
