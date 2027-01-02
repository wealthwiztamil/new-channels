"""pictodo.py: list of scene pictures the owner can make in ChatGPT -> plan/pictures-todo.txt (name | prompt) and plan/pictures-map.json (name -> file in branch pics).
pictodo.py take <folder or zip>...: his finished pictures -> /tmp/picsin/<file>.jpg, ready for branch pics; those scenes then take no film (plan/own-pics.txt)."""
import sys,os,re,json,glob,io,zipfile;sys.path.insert(0,os.path.dirname(__file__))
import scenes
R=scenes.R
STYLE=dict(
 nattu='STYLE NATTU: bright cutaway picture of a machine or plant, as in a premium science book. Clean light background (pale yellow, mint or sky blue), one big object, inside parts visible in strong different colours, sharp studio light.',
 kalam='STYLE ZERO: dark cinematic film still. Black and deep teal, one single warm light in the picture, fog, huge scale, tiny human or none, lonely and mysterious.',
 vazhi='STYLE VAZHI: hand painted picture of old Tamil Nadu, oil painting look, sunset gold, maroon and leaf green. Nothing modern. People modestly dressed, adults.',
 gtc='STYLE GALAXY: modern 3D picture, dark violet room with neon green and blue light, a small Tamil shop or a laptop, clean and glowing.',
 fintech='STYLE MONEY: glossy 3D objects, one strong plain colour behind (change it every time), Indian rupee world.')
def todo(have,skip,want):
    L=[];M={}
    for i in range(40):
        for c in ('nattu','kalam','vazhi','gtc'):
            n=want[c]+i;f=f'{R}/scripts/{c}/{n:03d}.txt'
            if not os.path.exists(f) or (c,n) in skip:continue
            for k,p in enumerate(scenes.scenes(c,n),1):
                h=scenes.hid(c,p)
                if h in have or h in M.values():continue
                M[f'{c}_{n}_{k:02d}']=h;L.append((f'{c}_{n}_{k:02d}',p))
                if len(L)>=500:return L,M
    return L,M
def take(A):
    from PIL import Image
    M=json.load(open(R+'/plan/pictures-map.json'));os.makedirs('/tmp/picsin',exist_ok=True);ok=[];bad=[]
    def one(name,b):
        k=os.path.splitext(os.path.basename(name))[0].lower()
        if k not in M:bad.append(name);return
        m=Image.open(io.BytesIO(b)).convert('RGB');w,h=m.size;W=min(w,int(h*16/9));H=min(h,int(w*9/16));m.crop(((w-W)//2,(h-H)//2,(w+W)//2,(h+H)//2)).resize((1280,720),Image.LANCZOS).save(f'/tmp/picsin/{M[k]}.jpg',quality=90);ok.append((k,M[k]))
    for a in A:
        for f in ([a] if a.endswith('.zip') else glob.glob(a+'/**/*.*',recursive=True)):
            if f.endswith('.zip'):
                z=zipfile.ZipFile(f);[one(i.filename,z.read(i)) for i in z.infolist() if re.search(r'\.(jpe?g|png|webp)$',i.filename,re.I) and '__MACOSX' not in i.filename]
            elif re.search(r'\.(jpe?g|png|webp)$',f,re.I):one(f,open(f,'rb').read())
    o=R+'/plan/own-pics.txt';t=open(o,encoding='utf8').read();open(o,'a',encoding='utf8').write(''.join(f'{h} | {k} | ChatGPT\n' for k,h in ok if h not in t));print(len(ok),'taken',bad[:10])
if __name__=='__main__':
    if sys.argv[1:2]==['take']:take(sys.argv[2:])
    else:
        have={x.split('/')[-1][:-4] for x in open('/tmp/p.txt').read().split()};skip={('nattu',n) for n in range(8,13)}|{('kalam',n) for n in(6,7,8)}|{('vazhi',8)}
        L,M=todo(have,skip,dict(nattu=8,kalam=6,vazhi=8,gtc=9));json.dump(M,open(R+'/plan/pictures-map.json','w'),indent=0)
        H=['SCENE PICTURES TO MAKE (16:9, 1280x720 or larger, JPG). File name = the name at the start of the line + .jpg','For every line: draw what the line says, in the style of its channel (first word of the name). NO text, letters, numbers, logos or watermarks. No maps, flags or state emblems. No real or famous persons. The whole picture is filled, no frame. Every picture different in angle, distance and light: some very near, some far, some from above, some from below.','']+[STYLE[c] for c in('nattu','kalam','vazhi','gtc')]+['']
        open(R+'/plan/pictures-todo.txt','w').write('\n'.join(H)+'\n'.join(f'{i}. {k} | {p}' for i,(k,p) in enumerate(L,1))+'\n')
        from collections import Counter;print(len(L),Counter(k.split('_')[0] for k,_ in L))
