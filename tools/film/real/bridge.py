"""bridge.py: a railway over rice fields, step by step (true size in metres). state(t) sets the picture for a time."""
import sys,json,math,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from b3 import *;import b3
def build(w=720,h=1280,samples=20):
    G={};s=start(w,h,samples);P=32.;H=11.;CUT=-3.
    con=mat('con','#a8a397',.85,var=.16,scale=.35,bump=.12,bs=5);con2=mat('con2','#a29e94',.85,var=.15,scale=.5);steel=mat('steel','#70757c',.35,1,bump=0);dark=mat('dark','#1b1d20',.6,bump=0);red=mat('red','#b3261a',.38,.1,var=.06,bump=.03,coat=.3);yel=mat('yel','#e0a010',.4,.1,var=.06,bump=.03,coat=.3);rub=mat('rub','#141414',.9);blue=mat('blue','#1d5fa8',.35,bump=0,coat=.4);white=mat('white','#eceff2',.22,0,var=.02,bump=0,coat=1);glass=mat('glass','#0a1018',.05,.3,bump=0);orange=mat('orange','#f06a12',.7,bump=0)
    # ------ land: paddies with water, bunds, rice
    def wat(n,L,b,g):b.inputs['Roughness'].default_value=.07;b.inputs['Specular IOR Level'].default_value=.6
    water=mat('water','#4b4a36',.07,var=.2,scale=.05,bump=.04,bs=1.5,build=wat);bund=mat('bund','#5b4a2c',.95,var=.35,scale=.8,bump=.5,bs=6);earth=mat('earth','#6b4a2d',.95,var=.3,scale=.6,bump=.6,bs=4)
    def field(y0,y1,x0=-700,x1=700):
        return obj('fld',me([(x0,y0,0),(x1,y0,0),(x1,y1,0),(x0,y1,0)],[(0,1,2,3)]),water)
    G['back']=[field(CUT,1500,-1600,1600)];G['front']=[field(-400,CUT,-900,900)];lf=mat('leaf3','#7d9f2c',.9,var=.3,scale=.02,bump=0)
    for a,z,key in((CUT,9000,'back'),(-9000,CUT,'front')):G[key].append(obj('big',me([(-9000,a,-.06),(9000,a,-.06),(9000,z,-.06),(-9000,z,-.06)],[(0,1,2,3)]),lf))
    bb=B();bf=B();PX,PY=36.,24.
    for i in range(-24,25):bb.box(i*PX+18,350,.12,.9,706,.5);bf.box(i*PX+18,-201.5,.12,.9,397,.5)
    for j in range(0,30):bb.box(0,9+j*PY,.12,1700,.9,.5)
    for j in range(0,16):bf.box(0,-15-j*PY,.12,1700,3.4 if j==1 else .9,.5)
    G['back'].append(obj('bb',bb.mesh(),bund));G['front'].append(obj('bf',bf.mesh(),bund))
    leaf=mat('leaf','#6f9a22',.55,var=.3,scale=.3,bump=0,rand=.35);patch=[]
    for v in range(3):
        b=B()
        for i in range(13):
            for j in range(13):
                cx,cy=(i-6)*.46+R(-.07,.07),(j-6)*.46+R(-.07,.07)
                for k in range(9):
                    a=R(0,6.28);h=R(.55,.95);l=R(.12,.42);w=.022;dx,dy=math.cos(a),math.sin(a);i0=len(b.v);b.v+=[(cx-dy*w,cy+dx*w,0),(cx+dy*w,cy-dx*w,0),(cx+dx*l*.45+dy*w,cy+dy*l*.45-dx*w,h*.72),(cx+dx*l*.45-dy*w,cy+dy*l*.45+dx*w,h*.72),(cx+dx*l,cy+dy*l,h*(1 if l<.3 else .85))];b.f+=[(i0,i0+1,i0+2,i0+3),(i0+3,i0+2,i0+4)]
        m=b.mesh();m.materials.append(leaf);patch.append(m)
    far=B();far.box(0,0,.55,PX-1.5,PY-1.5,.5);fm=far.mesh();fm.materials.append(mat('leaf2','#7d9f2c',.8,var=.35,scale=.25,bump=1,bs=7,rand=.35))
    G['road']=[];G['pr']=[]
    def rice(x0,x1,y0,y1,key,skip=lambda x,y:False):
        for i in range(int(x0//PX),int(x1//PX)+1):
            for j in range(int((y0-9)//PY),int((y1-9)//PY)+1):
                cx,cy=i*PX,9+j*PY+PY/2
                if skip(cx,cy):continue
                near=-170<cx<430 and -112<cy<75
                if not near:G[key].append(obj('p',fm,None,(cx,cy,0)));continue
                for a in range(6):
                    for c in range(4):
                        x,y=cx-14.6+a*5.85,cy-8.7+c*5.8
                        if key=='back' and y-2.9<CUT:continue
                        if key=='front' and y+2.9>CUT:continue
                        if skip(x,y) or abs(y+39)<4.6:continue
                        o=obj('r',random.choice(patch),None,(x,y,0),(0,0,random.choice((0,1.5708,3.1416))));G[key].append(o)
                        if abs(y)<7.5:G['road'].append(o)
                        if abs(y)<6.5 and abs((x+16)%32-16)<4.6:G['pr'].append(o)
    yard=lambda x,y:abs(x-20)<115 and 75<y<232
    rice(-700,700,-2,600,'back',yard);rice(-500,500,-330,-4,'front')
    # edge of the near row behind the cut (the rice right at the cut plane)
    for i in range(-14,15):
        o=obj('r',random.choice(patch),None,(i*5.85+1,CUT+3.02,0),(0,0,0));G['back'].append(o);G['road'].append(o)
    tree=[];bar=mat('bark','#4d3a28',.9);tl=mat('tl','#3d6420',.8,var=.35,scale=.5,bump=1,bs=3,rand=.3)
    for v in range(3):
        b=B();[b.ball(R(-2,2),R(-2,2),R(4.5,8),R(1.5,2.6),R(1.5,2.6),R(1.3,2.2),12) for k in range(11)];tree.append(b.mesh(True));tree[-1].materials.append(tl)
    def trees(n,x0,x1,y0,y1,key):
        for k in range(n):o=obj('t',random.choice(tree),None,(R(x0,x1),R(y0,y1),R(-1,0)),(0,0,R(0,6)),sc=[R(.7,1.5)]*3);G[key].append(o)
    trees(170,-700,700,330,345,'back');trees(160,-900,900,560,640,'back');trees(60,-320,-160,150,330,'back');trees(50,180,420,120,330,'back');trees(90,-500,500,-340,-325,'front')
    hl=mat('hill','#5d7d52',1,var=.25,scale=.01,bump=0)
    for k in range(9):
        b=B();b.ball(0,0,0,R(260,520),R(120,220),R(50,130),28);G['back'].append(obj('h',b.mesh(True),hl,(-1500+k*370,1380+R(-60,60),-8)))
    hs=mat('wall','#e4dccb',.9);rf=mat('roof','#8d3b27',.8,var=.25,scale=1.2,bump=.6,bs=3)
    for k in range(26):
        x,y=R(-620,620),R(250,325);b=B().box(0,0,2,9,7,4);r=B();r.v=[(-5.2,-4.2,4),(5.2,-4.2,4),(5.2,4.2,4),(-5.2,4.2,4),(-5.2,0,6.6),(5.2,0,6.6)];r.f=[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)];a=R(-.3,.3);G['back']+=[obj('hs',b.mesh(),hs,(x,y,0),(0,0,a)),obj('rf',r.mesh(),rf,(x,y,0),(0,0,a))]
    # ------ the cut: soil in layers
    def soil(n,L,b,g):
        sp=n.new('ShaderNodeSeparateXYZ');L(g.outputs['Position'],sp.inputs[0]);nz=n.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=.05;nz.inputs['Detail'].default_value=5;L(g.outputs['Position'],nz.inputs['Vector']);m1=n.new('ShaderNodeMath');m1.operation='MULTIPLY_ADD';m1.inputs[1].default_value=6;m1.inputs[2].default_value=-3;L(nz.outputs[0],m1.inputs[0]);ad=n.new('ShaderNodeMath');ad.operation='ADD';L(sp.outputs[2],ad.inputs[0]);L(m1.outputs[0],ad.inputs[1]);mr=n.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=-60;mr.inputs['From Max'].default_value=0;L(ad.outputs[0],mr.inputs['Value'])
        cr=n.new('ShaderNodeValToRGB');e=cr.color_ramp.elements;pts=[(0,'#5f5a54'),(.22,'#6e665c'),(.30,'#7d6a52'),(.32,'#b08a4e'),(.47,'#b98f50'),(.50,'#7c6a55'),(.72,'#6f5f4e'),(.76,'#5b4632'),(.93,'#4a3524'),(.97,'#33241a'),(1,'#2a1d14')];e[0].position,e[0].color=pts[0][0],hexc(pts[0][1]);e[1].position,e[1].color=pts[-1][0],hexc(pts[-1][1])
        for p,c in pts[1:-1]:x=e.new(p);x.color=hexc(c)
        L(mr.outputs[0],cr.inputs[0]);n3=n.new('ShaderNodeTexNoise');n3.inputs['Scale'].default_value=.9;n3.inputs['Detail'].default_value=8;L(g.outputs['Position'],n3.inputs['Vector']);vo=n.new('ShaderNodeTexVoronoi');vo.inputs['Scale'].default_value=.75;L(g.outputs['Position'],vo.inputs['Vector']);rk=n.new('ShaderNodeMapRange');rk.inputs['From Min'].default_value=-42;rk.inputs['From Max'].default_value=-37;rk.inputs['To Min'].default_value=1;rk.inputs['To Max'].default_value=.0;L(ad.outputs[0],rk.inputs['Value'])
        hs_=n.new('ShaderNodeHueSaturation');mm=n.new('ShaderNodeMapRange');mm.inputs['From Min'].default_value=.25;mm.inputs['From Max'].default_value=.75;mm.inputs['To Min'].default_value=.62;mm.inputs['To Max'].default_value=1.3;L(n3.outputs[0],mm.inputs['Value']);L(mm.outputs[0],hs_.inputs['Value']);L(cr.outputs[0],hs_.inputs['Color']);mx=n.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='OVERLAY';L(rk.outputs[0],mx.inputs[0]);L(hs_.outputs[0],mx.inputs[6]);L(vo.outputs['Color'],mx.inputs[7]);bw=n.new('ShaderNodeRGBToBW');L(vo.outputs['Color'],bw.inputs[0]);cb=n.new('ShaderNodeCombineColor');[L(bw.outputs[0],cb.inputs[i]) for i in range(3)];L(cb.outputs[0],mx.inputs[7]);L(mx.outputs[2],b.inputs['Base Color'])
        bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.8;bp.inputs['Distance'].default_value=.5;L(n3.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal'])
    sm=mat('soil','#775533',.95,haze=0,build=soil);G['soil']=obj('soil',me([(-400,CUT,-90),(400,CUT,-90),(400,CUT,.02),(-400,CUT,.02)],[(0,1,2,3)]),sm)
    gl=bpy.data.materials.new('glow');gn=gl.node_tree.nodes;gt=gn.new('ShaderNodeBsdfTransparent');ge=gn.new('ShaderNodeEmission');ge.inputs[0].default_value=hexc('#ffb52e');ga=gn.new('ShaderNodeAddShader');gl.node_tree.links.new(gt.outputs[0],ga.inputs[0]);gl.node_tree.links.new(ge.outputs[0],ga.inputs[1]);gl.node_tree.links.new(ga.outputs[0],gn['Material Output'].inputs[0]);G['gl']=ge;G['firm']=obj('firm',me([(-60,CUT-.1,-62),(60,CUT-.1,-62),(60,CUT-.1,-41),(-60,CUT-.1,-41)],[(0,1,2,3)]),gl)
    # ------ bridge parts
    pm=B();pm.loft([sq(0,0,z,a,b) for z,a,b in((0,1.5,2.9),(.3,1.5,2.9),(6.5,1.5,2.9),(8.6,1.6,3.5),(10.2,1.75,4.3),(H,1.75,4.3))]);pier=pm.mesh(True);cap=B().box(0,0,-1.1,8.4,9.4,2.2).mesh();pile=B().rod((0,0,0),(0,0,-44),.75,24).mesh(True)
    PL=[(x,y) for x in(-2.7,0,2.7) for y in(CUT,.4,3.6)]
    L2=P/2-.06;sec=[(-6,0),(-6,.28),(-2.9,.62),(-2.6,3.05),(2.6,3.05),(2.9,.62),(6,.28),(6,0)];hol=[(-2.5,.34),(-2.2,2.7),(2.2,2.7),(2.5,.34)]
    gb=B();n=len(sec);
    for x in(-L2,L2):gb.v+=[(x,y,-z) for y,z in sec]
    gb.f=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    for sgn,x in((0,-L2),(1,L2)):
        i=len(gb.v);gb.v+=[(x,y,-z) for y,z in hol]+[(x+(1.2 if x<0 else -1.2),y,-z) for y,z in hol];o=sgn*n
        gb.f+=[(o+0,o+1,o+2,i+0),(o+2,o+3,i+1,i+0),(o+3,o+4,i+2,i+1),(o+4,o+5,i+3,i+2),(o+5,o+6,o+7,i+3),(o+7,o+0,i+0,i+3)]+[(i+k,i+(k+1)%4,i+4+(k+1)%4,i+4+k) for k in range(4)]+[(i+4,i+5,i+6,i+7)]
    gir=gb.mesh();gir.materials.append(con)
    para=B();[para.box(0,e*5.85,.5,P-.1,.16,1.0) for e in(-1,1)];para=para.mesh();para.materials.append(con2)
    slab=B();[slab.box(0,e*2.3,.16,P,2.5,.32) for e in(-1,1)];slab=slab.mesh();slab.materials.append(con2);rail=B();[rail.box(0,e*2.3+q*.75,.42,P,.1,.2) for e in(-1,1) for q in(-1,1)];rail=rail.mesh();rail.materials.append(steel)
    pole=B();[pole.rod((0,e*5.3,0),(0,e*5.3,7.6),.13) for e in(-1,1)];[pole.rod((0,e*5.3,6.6),(0,e*2.3,6.9),.05) for e in(-1,1)];[pole.rod((-P/2,e*2.3,6.1),(P/2,e*2.3,6.1),.025,5) for e in(-1,1)];[pole.rod((-P/2,e*2.3,7.1),(P/2,e*2.3,7.1),.025,5) for e in(-1,1)];pole=pole.mesh();pole.materials.append(steel)
    ZD=H+.35+3.05;G['pier']={};G['span']={};G['top']={};G['para']={}
    for k in range(-14,40):
        x=k*P;G['pier'][k]=obj('pier',pier,con,(x,0,0));G['span'][k]=obj('gir',gir,None,(x+P/2,0,ZD));G['para'][k]=obj('para',para,None,(x+P/2,0,ZD));G['top'][k]=[obj('sl',slab,None,(x+P/2,0,ZD)),obj('ra',rail,None,(x+P/2,0,ZD)),obj('po',pole,None,(x+P/2,0,ZD))]
    G['cap']={k:obj('cap',cap,con2,(k*P,.6,0)) for k in(-1,0,1)};G['piles']={k:[obj('pile',pile,con2,(k*P+x,y,-2)) for x,y in PL] for k in(-1,0,1)}
    # ------ train
    def train(nc=7):
        root=empty();pr=[(-1.68,.9),(-1.72,1.8),(-1.66,2.6),(-1.35,3.3),(-.7,3.68),(0,3.75),(.7,3.68),(1.35,3.3),(1.66,2.6),(1.72,1.8),(1.68,.9),(1.3,.45),(-1.3,.45)]
        def ring(x,sy,sz,z0=.45):return[(x,y*sy,z0+(z-.45)*sz) for y,z in pr]
        head=B();head.loft([ring(x,a,c) for x,a,c in((-12.4,1,1),(2.5,1,1),(5.5,.98,.96),(8,.9,.8),(10,.74,.58),(11.5,.52,.38),(12.3,.26,.22),(12.45,.08,.1))]);car=B();car.loft([ring(-12.4,1,1),ring(12.4,1,1)]);hm,cm=head.mesh(True),car.mesh(True);hm.materials.append(white);cm.materials.append(white)
        win=B();[win.box(0,e*1.7,2.35,21,.06,.72) for e in(-1,1)];win=win.mesh();win.materials.append(glass);st=B();[st.box(0,e*1.735,1.45,24.6,.05,.28) for e in(-1,1)];st=st.mesh();st.materials.append(blue);ws=B();ws.loft([[(x,y*a,z) for y,z in((-1,zb),(-.6,zt),(.6,zt),(1,zb))] for x,a,zb,zt in((4.9,1.15,2.95,3.72),(7.6,1.0,2.35,2.98))]);ws=ws.mesh();ws.materials.append(glass)
        bog=B();[bog.box(x,0,.3,3.6,2.5,.5) for x in(-8,8)];[bog.rod((x+d,e*.9,.35),(x+d,e*.62,.35),.42,16) for x in(-8,8) for d in(-1.1,1.1) for e in(-1,1)];bog=bog.mesh();bog.materials.append(dark)
        for i in range(nc):
            x=-i*25.1;obj('tr',hm if i==0 else cm,None,(x,0,0),par=root);obj('st',st,None,(x-(2 if i==0 else 0),0,0),par=root,sc=(.82 if i==0 else 1,1,1));obj('w',win,None,(x-(3.6 if i==0 else 0),0,0),par=root,sc=(.72 if i==0 else 1,1,1));obj('b',bog,None,(x-(1.5 if i==0 else 0),0,0),par=root)
            if i==0:obj('ws',ws,None,(x,0,0),par=root)
        return root
    G['train']=train(8);G['tr2']=train(2)
    # ------ wrong way: track laid on the field
    bal=mat('bal','#6a655e',1,var=.4,scale=5,bump=1,bs=9);tk=B();N=60
    G['bad']=empty();bm=B()
    for i in range(-60,61):bm.box(i*.66,0,.42,.26,2.6,.2)
    sl=me(*(lambda b:(b.v,b.f))(bm));G['badm']=[]
    rm=B();[rm.loft([[(x,q*.75-.05,.52),(x,q*.75+.05,.52),(x,q*.75+.05,.7),(x,q*.75-.05,.7)] for x in[j*.8 for j in range(-52,53)]]) for q in(-1,1)];bl=B();bl.loft([[(x,-2.3,0),(x,-1.5,.38),(x,1.5,.38),(x,2.3,0)] for x in[j*.8 for j in range(-52,53)]])
    for mm,mt_ in((sl,mat('slp','#5b4636',.9)),(rm.mesh(),steel),(bl.mesh(),bal)):o=obj('bad',mm,mt_,par=G['bad']);G['badm'].append((o,[tuple(v.co) for v in mm.vertices]))
    from mathutils import noise
    mud=mat('mud','#3a281a',.62,var=.3,scale=.9,bump=.5,bs=5,haze=0);NX,NY=190,46;v=[];f=[]
    for i in range(NX+1):
        for j in range(NY+1):
            x=-27+i*.28;y=CUT-.03+j*.2;n=noise.fractal(V((x*.33,y*.5,1.7)),1,2,3);end=max(0,1-((x+2)/24)**6);z=(.55*math.exp(-((abs(y)-2.25)/.75)**2)+.25*math.exp(-(y/5)**2))*end*(1+.7*n)+.06*n*end;v.append((x,y,max(-.02,z) if abs(y)>1.5 else z-.25))
    for i in range(NX):
        for j in range(NY):a=i*(NY+1)+j;f.append((a,a+NY+1,a+NY+2,a+1))
    k=len(v)
    for i in range(NX+1):q=v[i*(NY+1)];v.append((q[0],q[1],-1.2+.25*noise.noise(V((q[0]*.7,0,3)))))
    for i in range(NX):f.append((i*(NY+1),k+i,k+i+1,(i+1)*(NY+1)))
    G['mud']=obj('mud',me(v,f,True),mud)
    # ------ drilling machine
    rig=empty((0,3.4,0));G['rig']=rig;b=B();[b.box(0,e*1.55,.55,6.2,.75,1.1) for e in(-1,1)];bevel(obj('trk',b.mesh(),rub,par=rig),.25,3);b=B().box(-.6,0,1.9,5.4,3,1.5).box(-2.4,0,3,1.8,3,.9);bevel(obj('bod',b.mesh(),yel,par=rig),.12);b=B().box(1.3,1.0,3.1,1.7,1.3,1.5);bevel(obj('cab',b.mesh(),glass,par=rig),.1)
    b=B();[b.rod((x,-6.0+y,2.0),(x,-6.0+y,23),.09) for x in(-.5,.5) for y in(-.5,.5)]
    for i in range(20):z=2+i*1.05;[b.rod((-.5*a,-6.0+.5*c,z),(.5*a,-6.0+.5*c,z+1.05),.045,6) for a in(1,-1) for c in(1,-1)]
    b.box(0,-6.2,23.2,1.6,2.2,.6).rod((0,-1.2,2.4),(0,-5.6,13),.16);b.box(0,-3.4,2.2,1.4,5.2,.5);obj('mast',b.mesh(),red,(0,0.2,0),par=rig)
    kl=B().rod((0,0,0),(0,0,46),.2,12);G['kelly']=obj('kelly',kl.mesh(),steel,(0,CUT-.05,0));au=B();n=90
    for i in range(n):
        a,c=i/n*6*6.2832,(i+1)/n*6*6.2832;z,z2=i/n*3.4,(i+1)/n*3.4;j=len(au.v);au.v+=[(.15*math.cos(a),.15*math.sin(a),z),(.72*math.cos(a),.72*math.sin(a),z),(.72*math.cos(c),.72*math.sin(c),z2),(.15*math.cos(c),.15*math.sin(c),z2)];au.f.append((j,j+1,j+2,j+3))
    G['auger']=obj('auger',au.mesh(),steel,(0,CUT-.05,0));hole=mat('hole','#120c08',1,haze=0,bump=0);hm_=B();hm_.v=[(-.8,CUT-.02,0),(.8,CUT-.02,0),(.8,CUT-.02,-1),(-.8,CUT-.02,-1)];hm_.f=[(3,2,1,0)];G['hole']=obj('hole',hm_.mesh(),hole);b=B();[b.ball(R(-1.6,1.6)+3.4,R(-1.3,1.3)+CUT+2.2,R(0,.5),R(.3,.75),n=10) for k in range(26)];G['dirt']=obj('dirt',b.mesh(True),earth)
    b=B();[b.rod((.58*math.cos(a),.58*math.sin(a),0),(.58*math.cos(a),.58*math.sin(a),43.5),.035,6) for a in[k/12*6.2832 for k in range(12)]]
    for i in range(75):z=i*.58;[b.rod((.58*math.cos(k/12*6.2832),.58*math.sin(k/12*6.2832),z),(.58*math.cos((k+1)/12*6.2832),.58*math.sin((k+1)/12*6.2832),z),.02,4) for k in range(12)]
    G['cage']=obj('cage',b.mesh(),mat('rebar','#9a5a34',.5,.7,bump=0,haze=0),(0,CUT-.1,0));G['conc']=obj('conc',B().rod((0,0,0),(0,0,1),.76,24).mesh(True),con,(0,CUT-.12,-44));G['hose']=obj('hose',B().rod((0,0,0),(0,0,60),.16,12).mesh(True),yel,(0,CUT-.1,0));fr=B();fr.loft([sq(0,0,z,1.72,3.12) for z in(0,2.6)]);G['form']=obj('form',fr.mesh(True),blue)
    ds=B();ds.rod((0,0,0),(0,0,1),.42,20);G['drop']=[obj('drop',B().ball(0,0,0,.5,.5,1.1,14).mesh(True),gl) for _ in range(7)]
    # ------ carrier with many wheels, and the launching machine
    cv=empty();G['cv']=cv;b=B().box(0,0,1.75,35,2.2,.8);[b.box(-16+i*2.0,0,1.25,.5,5.4,.4) for i in range(17)];bevel(obj('cvb',b.mesh(),red,par=cv),.05);b=B();[b.rod((-16+i*2.0,e*2.6-.35,.62),(-16+i*2.0,e*2.6+.35,.62),.62,18) for i in range(17) for e in(-1,1)];obj('cvw',b.mesh(True),rub,par=cv);b=B();[b.box(e*18.6,0,1.9,2,2.4,2.1) for e in(-1,1)];bevel(obj('cvc',b.mesh(),glass,par=cv),.15);G['load']=obj('load',gir,None,(0,0,5.25),par=cv)
    lm=empty();G['lm']=lm;b=B();Lg=78;x0=-34
    for e in(-1,1):
        y=e*5.1
        for z in(9.2,11.6):b.box(x0+Lg/2,y,z,Lg,.7,.45)
        for i in range(26):
            a=x0+i*3;b.rod((a,y,9.2),(a+1.5,y,11.6),.13,6);b.rod((a+1.5,y,11.6),(a+3,y,9.2),.13,6)
    for x in(-32,-4,33,43):b.box(x,0,11.9,.9,11,.6)
    obj('lmb',b.mesh(),red,par=lm);b=B();[b.box(x,e*5.1,4.8,.8,.7,8.6) for x in(-31,) for e in(-1,1)];[b.box(x,e*3.4,4.8,.9,.7,8.8) for x in(1.2,) for e in(-1,1)];[b.box(x,e*5.1,.45,2.2,.9,.5) for x in(-31,1.2) for e in(-1,1)];[b.box(1.2,e*4.2,8.9,1,2.4,.5) for e in(-1,1)]
    obj('leg',b.mesh(),yel,par=lm);G['fleg']=obj('fl',(lambda b:([b.box(33.5,e*2.6,2.65,.8,.7,13.3) for e in(-1,1)],b.box(33.5,0,-3.5,1.1,6.4,.5).mesh())[1])(B()),yel,par=lm);b=B();[b.rod((x+d,e*5.1-.25,.45),(x+d,e*5.1+.25,.45),.4,16) for x in(-31,1.2) for d in(-.7,.7) for e in(-1,1)];obj('rol',b.mesh(True),steel,par=lm)
    G['trol']=[]
    for i in range(2):
        t=empty(par=lm);obj('tro',(lambda b:([b.box(0,e*3.4,12.9,2.4,1.5,1.1) for e in(-1,1)],b.box(0,0,12.6,1.4,10.6,.6).mesh())[1])(B()),yel,par=t);c=obj('cab',(lambda b:([b.rod((x,y,0),(x,y,-1),.05,6) for x in(-.4,.4) for y in(-2.4,2.4)],b.mesh())[1])(B()),dark,(0,0,12.4),par=t);G['trol'].append((t,c))
    G['hang']=obj('hang',gir,None)
    # ------ factory beside the line
    F=[];G['yard']=F;fl=mat('floor','#8f8b82',.9,var=.15,scale=.15,bump=.15);F.append(obj('floor',B().box(20,153,.1,230,157,.6).mesh(),fl));rl=mat('hallr','#3f6f9c',.45,.3,var=.05,bump=.02);hw=mat('hallw','#d8dde0',.6,bump=0)
    for k in range(2):
        b=B();yc=108+k*40;b.loft([[(x,yc+17*math.cos(a),7+5*math.sin(a)) for a in[j/14*3.1416 for j in range(15)]]+[(x,yc-17,7)] for x in(-88,-28)],True);F.append(obj('hr',b.mesh(),rl));F.append(obj('hw',B().box(-58,yc,3.6,60,33.6,7).mesh(),hw));F.append(obj('dr',B().box(-27.9,yc,4,.3,16,7).mesh(),dark))
    for r in range(5):
        for c in range(3):F.append(obj('g',gir,None,(0+c*37,98+r*17,4.6)));F.append(obj('sup',B().box(-13,0,.8,1.2,5,1.2).box(13,0,.8,1.2,5,1.2).mesh(),con2,(0+c*37,98+r*17,0)))
    wm=B();[wm.loft([sq(x,e*.11,z,p,q,2.4,12) for x,z,p,q in((.02,.03,.13,.06),(0,.12,.075,.07),(0,.45,.07,.07),(0,.86,.1,.095))]) for e in(-1,1)];wm=wm.mesh(True);wm.materials.append(mat('wpant','#26344d',.85,bump=0));wv=B();wv.loft([sq(0,0,z,p,q,2.6,16) for z,p,q in((.84,.12,.18),(1.05,.12,.17),(1.3,.14,.22),(1.44,.1,.2),(1.5,.05,.07))]);[wv.rod((0,e*.22,1.4),(.06,e*.28,1.1),.055,10).rod((.06,e*.28,1.1),(.2,e*.2,.95),.045,10) for e in(-1,1)];wv=wv.mesh(True);wv.materials.append(orange);ws2=B();[ws2.loft([sq(0,0,z,.145,.226,2.6,16) for z in(y,y+.05)],False) for y in(1.1,1.24)];ws2=ws2.mesh(True);ws2.materials.append(mat('strip','#dfe6d2',.3,bump=0));wh_=B().ball(0,0,1.62,.095,.085,.115,14);[wh_.ball(.21,e*.2,.94,.045,n=8) for e in(-1,1)];wh_=wh_.mesh(True);wh_.materials.append(mat('wskin','#a06c48',.6,bump=0));hmt=B().ball(0,0,1.68,.125,.115,.09,16).loft([sq(.02,0,z,.15,.13,2,16) for z in(1.665,1.68)]).mesh(True);hmt.materials.append(yel);G['wk']=[]
    def worker(x,y,z,key=None,a=None):
        a=R(0,6.28) if a is None else a;o=obj('wk',wm,None,(x,y,z),(0,0,a));[obj('wp',q_,None,(0,0,0),par=o) for q_ in(wv,ws2,wh_,hmt)];(F if key is None else key).append(o);return o
    for k in range(46):worker(R(-25,120),R(88,225),.4)
    gc=B();[gc.box(0,e*30,8.5,1.2,1.0,16.5) for e in(-1,1)];[gc.box(0,e*30,.8,9,1.2,.9) for e in(-1,1)];[gc.box(q,0,17.4,.9,66,1.8) for q in(-1.3,1.3)];gc=gc.mesh();gc.materials.append(yel);G['gc']=[obj('gc',gc,None,(x,133,.4)) for x in(30,66)];F+=G['gc'];G['ygir']=obj('yg',gir,None,(48,133,9));F.append(G['ygir']);F.append(obj('yb',B().box(0,0,3.3,40,1.2,1.2).mesh(),red,(48,133,8.4)))
    def carcol(n,L,b,g):
        oi=n.new('ShaderNodeObjectInfo');cr=n.new('ShaderNodeValToRGB');cr.color_ramp.interpolation='CONSTANT';e=cr.color_ramp.elements;e[0].color=hexc('#e9ebee');e[1].position=.8;e[1].color=hexc('#202328')
        for p,c in((.3,'#9aa1a8'),(.45,'#b81c1c'),(.6,'#1f4f9c'),(.7,'#d9a514')):x=e.new(p);x.color=hexc(c)
        L(oi.outputs['Random'],cr.inputs[0]);L(cr.outputs[0],b.inputs['Base Color'])
    # ------ weight: one girder and 900 cars, on a place of its own
    G['wgt']=[];Wy=6000;G['wgt'].append(obj('f2',B().box(0,Wy,-.5,16000,9000,1).mesh(),fl));G['wgt'].append(obj('g2',gir,None,(0,Wy,4.1)));[G['wgt'].append(obj('su',B().box(x,Wy,.5,1.4,5,1.05).mesh(),con2)) for x in(-13,13)];[worker(x,Wy-7.5,0,G['wgt'],-1.57) for x in(-6,-4.6,5)]
    cb=B();cb.loft([[(x,y*a,z0+(z-.3)*c) for y,z in((-.78,.3),(-.84,.75),(-.8,.95),(.8,.95),(.84,.75),(.78,.3))] for x,a,c,z0 in((-1.85,.86,.8,.3),(-1.6,1,1,.3),(1.3,1,.95,.3),(1.8,.85,.7,.3))]);cb=cb.mesh();cbm=mat('car','#c81e1e',.25,.2,bump=0,coat=1,build=carcol);cb.materials.append(cbm);ct=B();ct.loft([[(x,-.7*a,z),(x,.7*a,z)] + [(x,.7*a,.9),(x,-.7*a,.9)] for x,a,z in((-1.6,1,1.05),(-1.2,.92,1.5),(.1,.92,1.5),(.85,1,.95))]);ct=ct.mesh();ct.materials.append(glass);cw=B();[cw.rod((x,e*.8-.1,.3),(x,e*.8+.1,.3),.3,14) for x in(-1.1,1.1) for e in(-1,1)];cw=cw.mesh(True);cw.materials.append(rub);G['cars']=[]
    for i in range(900):
        x,y=(i%30-14.5)*2.15,Wy+12+(i//30)*4.3;c=obj('car',cb,None,(x,y,0),(0,0,-1.5708));obj('ct',ct,None,par=c);obj('cw',cw,None,par=c);G['cars'].append(c)
    # farmers in the field
    fc=[mat('fa'+str(i),c,.8,bump=0) for i,c in enumerate(('#c23b53','#2f78b5','#e8e2d0','#d98a1f'))];sk=mat('skin','#8a5a3a',.6,bump=0);hat=mat('hat','#cfa95f',.9);G['farm']=[]
    for k in range(9):
        o=empty(((-5.2,-3.6,-1.5,3.4,5.2,-7,7.5,1.2,-9)[k],(-22,-26,-17,-20,-27,-15,-16,-13.5,-19)[k],0));b=B();[b.rod((e*.13,0,-.1),(e*.11,0,.85),.085,8) for e in(-1,1)];obj('l',b.mesh(True),fc[(k+2)%4],par=o);u=empty((0,0,.85),o);obj('b',B().loft([sq(0,0,z,a,b_,2.4,14) for z,a,b_ in((0,.17,.13),(.3,.2,.14),(.5,.22,.12),(.58,.08,.07))]).mesh(True),fc[k%4],par=u);obj('h',B().ball(0,0,.74,.12,n=12).rod((-.2,0,.48),(-.3,.3,.12),.045).rod((.2,0,.48),(.3,.3,.12),.045).mesh(True),sk,par=u);ht=B();ht.rod((0,0,.8),(0,0,1.0),.32,18,.02);obj('ht',ht.mesh(True),hat,par=u);o.rotation_euler[2]=R(0,6.28);G['farm'].append((o,u,R(0,6)))
    G.update(H=H,ZD=ZD,P=P,CUT=CUT,Wy=Wy);b3.G=G;return G
