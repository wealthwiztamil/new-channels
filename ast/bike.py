from sc import *
def M_():
    return dict(paint=mat('paint',(.32,.006,.008),.22,.25,coat=1),chrome=mat('chrome',(.86,.87,.89),.06,1,var=.03,bs=18),alu=mat('alu',(.62,.63,.65),.36,1,bump=.10,bs=120,var=.1),cast=mat('cast',(.42,.43,.45),.55,1,bump=.25,bs=220,var=.1),blk=mat('bk',(.012,.012,.014),.32,coat=.5),satin=mat('sat',(.02,.02,.022),.5,.3),rub=mat('rub',(.014,.014,.015),.78,bump=.15,bs=300),lea=mat('lea',(.035,.016,.008),.55,bump=.35,bs=260),gold=mat('gold',(.7,.48,.2),.3,1),glass=mat('gls',(1,1,1),.0,trans=1),amber=mat('amb',(.9,.25,.01),.1,trans=.6),red=mat('rd',(.7,.01,.01),.1,trans=.3,emit=(.8,.02,.01),es=.4),hot=mat('hot',(.42,.30,.22),.16,1,var=.08))
def wheel_(x,m,R=.305,w=.055,disc=True,side=-1):
    y=0;z=R+.012
    # tyre: rounded profile with grooves
    P=[]
    for i in range(41):
        a=-math.pi*.80+i/40*math.pi*1.6;r=.0
        P.append((R-.05+.062*math.cos(a)*1.0,.052*math.sin(a)*w/.052))
    t=lathe(P,m['rub'],n=160);t.rotation_euler=(math.radians(90),0,0);t.location=(x,y,z)
    for k in range(56):
        a=k/56*2*math.pi
        for s in(1,-1):
            q=box((.007,.034,.007),(x+(R+.0035)*math.cos(a+s*.02),s*.021,z+(R+.0035)*math.sin(a+s*.02)),m['satin'],(0,-math.degrees(a),0),.001);q.rotation_euler=(0,-a,s*.5)
    rim=lathe([(R-.085,-.03),(R-.062,-.034),(R-.055,-.026),(R-.075,-.012),(R-.078,0),(R-.075,.012),(R-.055,.026),(R-.062,.034),(R-.085,.03),(R-.092,.012),(R-.092,-.012),(R-.085,-.03)],m['chrome'],n=128);rim.rotation_euler=(math.radians(90),0,0);rim.location=(x,0,z)
    hb=lathe([(0,-.055),(.018,-.055),(.022,-.045),(.042,-.04),(.042,-.034),(.026,-.03),(.026,.03),(.042,.034),(.042,.04),(.022,.045),(.018,.055),(0,.055)],m['alu']);hb.rotation_euler=(math.radians(90),0,0);hb.location=(x,0,z)
    for k in range(36):
        a=k/36*2*math.pi;s=1 if k%2 else -1;o=(.33 if (k//2)%2 else -.33);cyl((x+.04*math.cos(a+o),s*.036,z+.04*math.sin(a+o)),(x+(R-.09)*math.cos(a),s*.004,z+(R-.09)*math.sin(a)),.0016,m['chrome'],n=8,bev=.0003)
    if disc:
        dy=-.05;d=lathe([(.082,-.0025),(.142,-.0025),(.142,.0025),(.082,.0025),(.082,-.0025)],m['alu'],n=96);d.rotation_euler=(math.radians(90),0,0);d.location=(x,dy,z)
        for k in range(24):a=k/24*2*math.pi;r=(.10,.115,.13)[k%3];cyl((x+r*math.cos(a),dy-.0032,z+r*math.sin(a)),(x+r*math.cos(a),dy+.0032,z+r*math.sin(a)),.0042,m['satin'],n=14,bev=.0002)
        for k in range(5):a=k/5*2*math.pi;b=cyl((x+.04*math.cos(a),dy,z+.04*math.sin(a)),(x+.09*math.cos(a+.3),dy,z+.09*math.sin(a+.3)),.007,m['satin'],n=12)
    return z
def bolt(p,ax,m,r=.0055):
    p=Vector(p);cyl(p,p+Vector(ax)*.005,r,m['chrome'],n=6,bev=.0006)
def bike():
    m=M_();fx_,rx=.70,-.70;z=wheel_(fx_,m);wheel_(rx,m,disc=False)
    st=Vector((.40,0,.93));ax=Vector((.70,0,z));ud=(st-ax).normalized()
    for s in(1,-1):
        y=s*.085;a=Vector((ax.x,y,ax.z));cyl(a-ud*.02,a+ud*.34,.026,m['alu'],.024);cyl(a+ud*.33,a+ud*.76,.0185,m['chrome'])
        for k in range(9):tor(.0265,.0055,tuple(a+ud*(.35+k*.013)),m['rub'],(0,0,0),48,10).rotation_euler=ud.to_track_quat('Z','Y').to_euler()
        cyl((ax.x,y-.0,ax.z),(ax.x,y+s*.03,ax.z),.013,m['chrome'])
    cyl((ax.x,-.11,ax.z),(ax.x,.11,ax.z),.009,m['chrome'])
    for q in(.55,.72):
        c=ax+ud*q;b=box((.055,.22,.026),c,m['alu'],bev=.008);b.rotation_euler=ud.to_track_quat('Z','Y').to_euler()
    # caliper
    b=box((.05,.045,.085),(ax.x-.115,-.062,ax.z+.06),m['gold'],(0,-25,0),.01)
    # frame
    hd=ax+ud*.63+Vector((-.045,0,0));T=lambda P,r,k='blk':tube(P,r,m[k])
    T([hd,(.15,0,.80),(-.2,0,.76),(-.42,0,.77),(-.8,0,.80)],.021)
    for s in(1,-1):
        T([hd+Vector((0,0,-.05)),(.27,s*.05,.62),(.235,s*.075,.36),(.18,s*.085,.25),(-.05,s*.085,.24),(-.22,s*.085,.27)],.017)
        T([(-.22,s*.085,.27),(-.27,s*.085,.45),(-.33,s*.08,.7),(-.36,s*.075,.77)],.017);T([(-.22,s*.085,.45),(-.5,s*.085,.70),(-.62,s*.09,.77)],.012)
        T([(-.23,s*.09,.36),(-.45,s*.095,.335),(rx+.02,s*.095,z)],.019);box((.09,.012,.05),(rx+.01,s*.098,z),m['alu'],bev=.004);cyl((rx,s*.09,z),(rx,s*.125,z),.013,m['chrome'])
        lo,up=Vector((-.63,s*.125,.38)),Vector((-.53,s*.125,.74));dr=(up-lo).normalized();cyl(lo,lo+dr*.17,.019,m['blk']);cyl(lo+dr*.15,up,.008,m['chrome']);cyl(up-dr*.05,up,.022,m['chrome'])
        H=[];n=150
        for i in range(n):
            a=i/n*2*math.pi*8;e=dr.orthogonal().normalized();f=dr.cross(e);H.append(lo+dr*(.05+.27*i/n)+(e*math.cos(a)+f*math.sin(a))*.027)
        tube(H,.0042,m['chrome'],4)
        cyl((-.18,s*.10,.29),(-.18,s*.19,.29),.013,m['rub']);cyl((-.42,s*.10,.42),(-.42,s*.17,.42),.011,m['rub'])
    # tank: subdivided cage
    import bmesh
    me=bpy.data.meshes.new('tk');b=bmesh.new();X=[(.335,.05,.80,.90),(.28,.125,.785,.965),(.16,.145,.775,.995),(.02,.135,.775,.985),(-.10,.095,.775,.945),(-.165,.06,.775,.885)];R=[]
    for x,w,z0,z1 in X:
        h=z1-z0;R.append([b.verts.new(p) for p in[(x,-w*.55,z0),(x,-w,z0+h*.22),(x,-w*.98,z0+h*.62),(x,-w*.5,z1),(x,0,z1+.006),(x,w*.5,z1),(x,w*.98,z0+h*.62),(x,w,z0+h*.22),(x,w*.55,z0)]])
    for A_,B_ in zip(R,R[1:]):
        for i in range(8):b.faces.new((A_[i],A_[i+1],B_[i+1],B_[i]))
    b.faces.new(R[0][::-1]);b.faces.new(R[-1]);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);o=bpy.data.objects.new('tk',me);bpy.context.collection.objects.link(o);fin(o,m['paint'],sub=4)
    cyl((.10,0,.985),(.10,0,1.004),.032,m['chrome'],bev=.004);cyl((.10,0,1.0),(.10,0,1.008),.024,m['chrome'],bev=.003)
    for s in(1,-1):
        k=box((.13,.02,.075),(-.03,s*.121,.86),m['rub'],(0,6,s*-8),.02)
        c=box((.235,.03,.17),(-.285,s*.098,.635),m['paint'],(0,-16,0),.06);c=box((.09,.006,.014),(-.285,s*.115,.64),m['chrome'],(0,-16,0),.004)
    box((.27,.15,.17),(-.27,0,.64),m['satin'],(0,-16,0),.03);box((.12,.12,.09),(-.06,0,.725),m['satin'],bev=.02)
    # seat
    me=bpy.data.meshes.new('st');b=bmesh.new();R=[]
    for x,w,z0,z1 in[(-.13,.06,.80,.835),(-.18,.095,.80,.865),(-.32,.115,.805,.868),(-.46,.12,.81,.872),(-.6,.115,.825,.90),(-.72,.10,.84,.925),(-.77,.07,.85,.905)]:
        R.append([b.verts.new(p) for p in[(x,-w*.9,z0),(x,-w,(z0+z1)/2),(x,-w*.7,z1),(x,0,z1+.008),(x,w*.7,z1),(x,w,(z0+z1)/2),(x,w*.9,z0)]])
    for A_,B_ in zip(R,R[1:]):
        for i in range(6):b.faces.new((A_[i],A_[i+1],B_[i+1],B_[i]))
        b.faces.new((A_[0],B_[0],B_[-1],A_[-1]))
    b.faces.new(R[0][::-1]);b.faces.new(R[-1]);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);o=bpy.data.objects.new('st',me);bpy.context.collection.objects.link(o);fin(o,m['lea'],sub=3)
    for i in range(9):
        x=-.22-i*.042;tube([(x,-.108,.848+.004*(i>7)),(x,-.075,.874),(x,0,.8815),(x,.075,.874),(x,.108,.848)],.0032,m['lea'])
    # fenders
    def fender(x,a0,a1,R0):
        me=bpy.data.meshes.new('f');b=bmesh.new();G=[]
        for i in range(33):
            a=math.radians(a0+(a1-a0)*i/32);row=[]
            for j in range(9):
                u=j/8*2-1;r=R0-.022*u*u;row.append(b.verts.new((x+r*math.cos(a),u*.062,z+r*math.sin(a))))
            G.append(row)
        for p,q in zip(G,G[1:]):
            for j in range(8):b.faces.new((p[j],p[j+1],q[j+1],q[j]))
        b.to_mesh(me);o=bpy.data.objects.new('f',me);bpy.context.collection.objects.link(o);fin(o,m['paint']);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.003
    fender(fx_,35,150,.345);fender(rx,20,172,.352)
    # headlight, gauges, bars
    hl=Vector((.515,0,.90));l=lathe([(0,-.09),(.04,-.085),(.075,-.06),(.088,-.02),(.09,.012),(.09,.018)],m['blk'],n=80);l.location=hl;l.rotation_euler=(0,math.radians(90),0);r=tor(.089,.008,hl+Vector((.018,0,0)),m['chrome'],(0,90,0));r=lathe([(0,-.03),(.03,-.024),(.06,-.008),(.084,.014)],m['chrome'],n=80);r.location=hl;r.rotation_euler=(0,math.radians(90),0);g=lathe([(0,.032),(.045,.028),(.084,.016)],m['glass'],n=80);g.location=hl;g.rotation_euler=(0,math.radians(90),0);bpy.ops.mesh.primitive_uv_sphere_add(radius=.013,location=hl+Vector((.004,0,0)));fin(bpy.context.object,mat('bul',(1,1,1),.2,emit=(1,.9,.7),es=5))
    for s in(1,-1):cyl(hl+Vector((-.01,s*.088,0)),hl+Vector((-.03,s*.10,0)),.008,m['chrome'])
    for s in(1,-1):
        c=Vector((.435,s*.048,1.0));d=Vector((-.45,0,.9)).normalized();cyl(c-d*.04,c,.036,m['blk'],bev=.004);cyl(c,c+d*.003,.032,mat('dial',(.02,.02,.02),.4));tor(.035,.004,tuple(c+d*.002),m['chrome'],(0,0,0),64,12).rotation_euler=d.to_track_quat('Z','Y').to_euler();cyl(c+d*.004,c+d*.004+Vector((.012,s*.008,.018)),.0012,m['red'],n=8,bev=.0001)
        cyl((.44,s*.13,.905),(.44,s*.165,.905),.006,m['blk']);bpy.ops.mesh.primitive_uv_sphere_add(radius=.02,location=(.445,s*.18,.905));fin(bpy.context.object,m['amber'])
        tube([(.375,0,.985),(.375,s*.07,.985),(.39,s*.14,1.035),(.36,s*.24,1.055),(.31,s*.36,1.045)],.011,m['chrome']);a,b_=Vector((.345,s*.27,1.052)),Vector((.305,s*.385,1.043));cyl(a,b_,.0165,m['rub'],bev=.003);cyl(b_,b_+(b_-a).normalized()*.014,.018,m['alu'])
        box((.035,.035,.03),(.355,s*.235,1.056),m['satin'],bev=.007);tube([(.37,s*.235,1.05),(.392,s*.27,1.045),(.372,s*.33,1.04),(.36,s*.39,1.035)],.0045,m['alu'])
        tube([(.35,s*.22,1.065),(.33,s*.25,1.13),(.30,s*.285,1.165)],.0045,m['blk']);c=lathe([(0,-.012),(.03,-.01),(.047,0),(.047,.004)],m['blk'],n=64);c.location=(.295,s*.29,1.185);c.rotation_euler=(0,math.radians(-95),0);c2=cyl((.2905,s*.29,1.185),(.2895,s*.29,1.185),.0455,m['chrome'],n=64,bev=.0002)
    # engine
    cr=lathe([(0,-.125),(.085,-.125),(.105,-.115),(.112,-.09),(.112,.09),(.105,.115),(.085,.125),(0,.125)],m['cast'],n=96);cr.rotation_euler=(math.radians(90),0,0);cr.location=(.08,0,.36);g=box((.26,.2,.17),(-.09,0,.37),m['cast'],bev=.035)
    for s in(1,-1):
        c=lathe([(0,.012),(.06,.012),(.078,.006),(.088,-.006),(.088,-.02),(0,-.02)],m['alu'],n=96);c.rotation_euler=(math.radians(-90*s),0,0);c.location=(.085,s*.138,.36);c=lathe([(0,.012),(.05,.012),(.066,.005),(.074,-.006),(.074,-.03),(0,-.03)],m['alu'],n=96);c.rotation_euler=(math.radians(-90*s),0,0);c.location=(-.09,s*.128,.375)
        for k in range(8):a=k/8*2*math.pi+.2;bolt((.085+.077*math.cos(a),s*.143,.36+.077*math.sin(a)),(0,s,0),m,.005);bolt((-.09+.064*math.cos(a),s*.133,.375+.064*math.sin(a)),(0,s,0),m,.0045)
        tor(.034,.003,(.085,s*.150,.36),m['chrome'])
    up=Vector((.22,0,.98)).normalized();bs=Vector((.095,0,.455));eu=up.to_track_quat('Z','Y').to_euler();cyl(bs-up*.02,bs+up*.2,.062,m['cast'])
    for k in range(11):
        w=.172-.006*abs(k-4);f=box((w,w*1.02,.0042),bs+up*(.008+k*.0165),m['alu'],bev=.0016);f.rotation_euler=eu
    h=box((.15,.15,.05),bs+up*.205,m['cast'],bev=.016);h.rotation_euler=eu
    for k in range(3):f=box((.17,.165,.004),bs+up*(.19+k*.014),m['alu'],bev=.0014);f.rotation_euler=eu
    h=box((.125,.135,.05),bs+up*.25,m['alu'],bev=.02);h.rotation_euler=eu
    for a in(-1,1):
        for b2 in(-1,1):p=bs+up*.276+Vector((a*.045,b2*.05,0));bolt(p,up,m)
    cyl(bs+up*.18+Vector((0,-.07,0)),bs+up*.19+Vector((0,-.11,0)),.008,mat('cer',(.9,.9,.88),.2),n=24);cyl(bs+up*.19+Vector((0,-.11,0)),bs+up*.195+Vector((-.01,-.128,.004)),.0095,m['rub']);tube([bs+up*.195+Vector((-.01,-.128,.004)),(.06,-.14,.70),(.02,-.10,.76),(0,-.04,.78)],.0038,m['rub'])
    # carb and air filter
    p=bs+up*.2;cyl(p+Vector((-.06,0,0)),(-.02,0,.64),.024,m['alu']);cyl((-.02,0,.64),(-.075,0,.645),.03,m['cast']);cyl((-.045,0,.60),(-.045,0,.68),.022,m['alu']);cyl((-.075,0,.645),(-.17,0,.65),.042,m['satin'],.05)
    # exhaust
    tube([p+Vector((.06,-.02,0)),(.235,-.03,.65),(.30,-.06,.55),(.285,-.10,.38),(.20,-.135,.245),(.02,-.145,.215),(-.2,-.15,.225),(-.32,-.155,.25)],.0205,m['hot']);a,b_=Vector((-.28,-.156,.243)),Vector((-.86,-.165,.36));d=(b_-a).normalized();cyl(a,a+d*.10,.0215,m['chrome'],.043,bev=.001);cyl(a+d*.10,a+d*.50,.043,m['chrome'],bev=.004);cyl(a+d*.50,a+d*.58,.043,m['chrome'],.026,bev=.001);cyl(a+d*.57,a+d*.60,.021,m['satin'])
    tor(.036,.006,tuple(p+Vector((.075,-.02,0))),m['chrome'],(0,70,0),48,12)
    # chain on the far side, tail light, number plate, stand
    for s in(1,):
        tor(.095,.004,(rx,.112,z),m['gold']);n=78
        for i in range(n):
            u=i/n;x=rx+(.6)*u*1.0
            for zz in(.09,-.085):box((.012,.008,.008),(x,.112,z+zz*(1-u*.55)+.03*u),m['gold'],bev=.001)
    cyl((-.80,0,.80),(-.835,0,.805),.034,m['blk'],bev=.004);cyl((-.835,0,.805),(-.848,0,.807),.031,m['red'],bev=.004)
    tube([(-.12,.10,.25),(-.10,.16,.12),(-.06,.21,.012)],.009,m['blk'])
@S
def bike1():
    world('autoshop_01',150,1.0);plane(12,12,(0,0,0),ph('c','concrete_floor_worn_001' if glob.glob(A+'ph-*/concrete_floor_worn_001') else 'dirt_floor',3));bike();light((-1.2,-2.4,2.6),(0,0,.5),120,1.2,(1,.93,.85));light((1.8,1.6,2.0),(0,0,.6),90,.8,(.75,.86,1));light((2.2,-1.5,.9),(.4,0,.6),25,.5);camera((1.05,-2.9,.92),(.0,0,.56),50,4,(.1,-.1,.55));return .1
@S
def bike2():
    world('autoshop_01',150,1.0);plane(12,12,(0,0,0),ph('c','concrete_floor_worn_001' if glob.glob(A+'ph-*/concrete_floor_worn_001') else 'dirt_floor',3));bike();light((-1,-2.0,1.8),(0,0,.5),60,.8,(1,.93,.85));light((1.4,-1.2,1.2),(0,0,.5),25,.5,(.75,.86,1));camera((.42,-1.15,.62),(.07,0,.49),52,3.2,(.09,-.12,.48));return .1
@S
def bike3():
    world('autoshop_01',150,1.0);plane(12,12,(0,0,0),ph('c','concrete_floor_worn_001',3));bike();light((-1.2,-2.0,2.4),(0.3,-.3,1),70,.8,(1,.93,.85));light((1.6,-1.4,1.8),(.4,0,1),40,.5,(.75,.86,1));camera((-.35,-1.15,1.42),(.34,-.16,1.02),45,2.8,(.33,-.30,1.05));return .1
@S
def bike4():
    world('autoshop_01',150,1.0);plane(12,12,(0,0,0),ph('c','concrete_floor_worn_001',3));bike();light((-1.8,-2.2,1.6),(-.6,0,.4),70,.8,(1,.93,.85));light((-1.8,1.0,1.2),(-.6,0,.4),30,.5,(.75,.86,1));camera((-1.75,-1.05,.52),(-.55,-.05,.42),48,3.0,(-.75,-.16,.34));return .1
if __name__=='__main__':
    for n in sys.argv[1:]:reset();x=C[n]() or 0;render(n,exp=x)
