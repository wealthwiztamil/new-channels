"""ownthumb.py: a thumbnail the owner laid in thumbs-in/ (c_n.png/jpg/webp, or inside a ZIP there) -> 1280x720 JPG under 2 MB. take(R,c,n,out) gives True when it was used."""
import glob,io,os,re,zipfile
def take(R,c,n,out):
    from PIL import Image
    ok=re.compile(rf'^{c}_0*{n}\.(png|jpe?g|webp)$',re.I);C=[]
    for f in sorted(glob.glob(R+'/thumbs-in/**/*',recursive=True),key=lambda f:f.lower().endswith('.zip')):
        if ok.match(os.path.basename(f)):C.append(lambda f=f:open(f,'rb').read())
        elif f.lower().endswith('.zip'):
            try:
                z=zipfile.ZipFile(f)
                C+=[lambda z=z,i=i:z.read(i) for i in z.infolist() if ok.match(os.path.basename(i.filename)) and '__MACOSX' not in i.filename and i.file_size<3e7]
            except Exception as e:print('zip not readable',os.path.basename(f),e)
    for g in C:
        try:
            m=Image.open(io.BytesIO(g())).convert('RGB');w,h=m.size
            if w<1000 or not 1.4<w/h<2.1:print('own picture refused: size',w,h);continue
            if w/h>16/9:d=int((w-h*16/9)/2);m=m.crop((d,0,w-d,h))
            else:d=int((h-w*9/16)/2);m=m.crop((0,d,w,h-d))
            m=m.resize((1280,720),Image.LANCZOS);q=92
            while 1:
                b=io.BytesIO();m.save(b,'JPEG',quality=q)
                if b.tell()<1.9e6 or q<60:break
                q-=6
            open(out,'wb').write(b.getvalue());print('own picture used',c,n);return True
        except Exception as e:print('own picture not readable',e)
    return False
