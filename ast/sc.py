from lib import *
T=A+'tx/'
wood=lambda n='dark_planks',r=1:ph('w',n,r)
def table(tn='brown_planks_05',rep=1.2,s=3,_k=2):plane(s,s,(0,0,0),wood(tn,rep*_k))
brass=lambda:mat('brass',(.83,.55,.2),.24,1,bump=.03,bs=30,var=.1)
steel=lambda:mat('steel',(.75,.76,.78),.22,1,var=.08,bs=25)
black=lambda:mat('blk',(.02,.02,.022),.35)
rope=lambda:mat('rope',(.55,.38,.2),.95,bump=.6,bs=260)
def phone(img,loc,rot=(0,0,0),s=1):
    e=bpy.data.objects.new('ph',None);bpy.context.collection.objects.link(e)
    b=box((.074,.155,.008),(0,0,0),mat('pb',(.03,.03,.035),.25,.6),bev=.0038);g=plane(.069,.150,(0,0,.00415),tex('scr',T+img,None,.3,1,.32))
    for o in(b,g):o.parent=e
    e.location=loc;e.rotation_euler=[math.radians(a) for a in rot];e.scale=(s,)*3;return e
def bell(z=1.0,tied=True,x=0,y=0,s=1):
    P=[(0,0),(.018,0),(.03,-.006),(.043,-.03),(.05,-.07),(.058,-.105),(.074,-.13),(.088,-.146),(.09,-.153),(.084,-.156),(.07,-.14),(.053,-.108),(.045,-.07),(.038,-.032),(.0,-.012)]
    lathe([(a*s,b*s) for a,b in P],brass(),(x,y,z-.045*s));tor(.018*s,.006*s,(x,y,z-.03*s),brass(),(90,0,20))
    for q in(-.09,-.118):tor((.0545 if q>-.1 else .0665)*s,.0022*s,(x,y,z-.045*s+q*s),brass(),(0,0,0))
    cx=x+(.05*s if not tied else .012*s);cyl((x,y,z-.07*s),(cx,y,z-.205*s),.006*s,steel());bpy.ops.mesh.primitive_uv_sphere_add(radius=.021*s,location=(cx,y,z-.212*s),segments=40,ring_count=24);fin(bpy.context.object,brass())
    if tied:
        r=rope()
        for i in range(6):tor(.0215*s,.0052*s,(cx,y,z-(.196+.0075*i)*s),r,(8*(i%2*2-1),6,0),64,12)
        for i in range(3):tor(.0235*s,.0052*s,(cx,y,z-.212*s),r,(90,0,30+i*55),64,12)
        for a in(0,2.4,4.2):tube([(cx+.02*math.cos(a)*s,y+.02*math.sin(a)*s,z-.2*s),(x+.07*math.cos(a)*s,y+.07*math.sin(a)*s,z-.21*s),(x+.1*math.cos(a)*s,y+.1*math.sin(a)*s,z-.17*s),(x+.064*math.cos(a)*s,y+.064*math.sin(a)*s,z-.09*s),(x+.02*math.cos(a)*s,y+.02*math.sin(a)*s,z-.03*s),(x,y,z+.0)],.0045*s,r)
def wheel(loc,R=.62,rot=0):
    e=bpy.data.objects.new('wh',None);bpy.context.collection.objects.link(e);w=wood('fine_grained_wood',2);w2=wood('dark_wooden_planks',1);ir=mat('iron',(.12,.1,.09),.55,.9,bump=.3,bs=40,var=.2);old=set(bpy.data.objects)
    P=[(R-.09,-.035),(R,-.035),(R,.035),(R-.09,.035),(R-.09,-.035)];lathe(P,w2,(0,0,0));lathe([(R,-.037),(R+.014,-.037),(R+.014,.037),(R,.037),(R,-.037)],ir)
    for i in range(12):
        a=i*math.pi/6;cyl((.08*math.cos(a),.08*math.sin(a),0),((R-.08)*math.cos(a),(R-.08)*math.sin(a),0),.021,w,.017,24)
    lathe([(0,-.12),(.05,-.12),(.075,-.09),(.1,-.04),(.1,.04),(.075,.09),(.05,.12),(0,.12)],w2)
    for q in(-.05,.05):tor(.1,.009,(0,0,q),brass(),(0,0,0))
    tor(.06,.007,(0,0,.1),brass(),(0,0,0))
    for o in set(bpy.data.objects)-old:o.parent=e
    e.location=loc;e.rotation_euler=(math.radians(90),0,math.radians(rot));return e
def bee(loc,rot=0,s=1):
    e=bpy.data.objects.new('bee',None);bpy.context.collection.objects.link(e);old=set(bpy.data.objects);y=mat('by',(.85,.45,.04),.6,bump=.8,bs=300);k=mat('bk',(.015,.012,.01),.4,bump=.4,bs=300);w=mat('bw',(.95,.95,.9),.1,trans=.75)
    def sp(x,z,a,b,c,m):bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(x,0,z),segments=32,ring_count=20);o=bpy.context.object;o.scale=(a,b,c);fin(o,m)
    sp(.0,0,.0032,.0031,.0031,y);sp(.0045,-.0003,.0018,.0021,.002,k)
    for i in range(5):sp(-.0032-.0016*i,-.0002-.0004*i,.0014,.0029-.0004*i,.0027-.00038*i,[k,y][i%2])
    for q in(1,-1):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(-.002,q*.0058,.0036),segments=24,ring_count=12);o=bpy.context.object;o.scale=(.0022,.0056,.00012);o.rotation_euler=(q*.35,0,q*.35);fin(o,w)
        for j in range(3):cyl((-.001+.0012*j,q*.002,-.0024),(-.002+.002*j,q*.0042,-.0052),.00028,k,n=8)
        cyl((.0058,q*.0008,.001),(.0085,q*.0022,.0022),.0002,k,n=8)
    for o in set(bpy.data.objects)-old:o.parent=e
    e.location=loc;e.rotation_euler=(0,0,math.radians(rot));e.scale=(s,)*3
def grass(n,area,sc=1,seed=1,names=('grass_medium_01',)):
    random.seed(seed)
    for i in range(n):model(random.choice(names),(random.uniform(*area[0]),random.uniform(*area[1]),0),random.uniform(0,360),sc*random.uniform(.8,1.2),pick=[random.randrange(9)])
def glass(loc,h=.085,r=.032,tea=True):
    x,y,z=loc;g=mat('gl',(1,1,1),.02,trans=1);lathe([(0,0),(r*.78,0),(r,h),(r-.002,h),(r*.78-.0012,.002),(0,.002)],g,loc)
    if tea:lathe([(0,.0025),(r*.78-.0012,.0025),(r-.0055,h*.8),(0,h*.8)],mat('tea',(.52,.23,.07),.25,coat=.3),loc);lathe([(0,h*.801),(r-.0055,h*.801),(r-.0058,h*.83),(r*.6,h*.815),(0,h*.815)],mat('foam',(.8,.55,.3),.8,bump=.5,bs=400),loc)
def clock(loc,rot,size):
    e=model('alarm_clock_01',loc,rot,size=size)
    t=bpy.data.materials.new('clear');t.use_nodes=True;N=t.node_tree.nodes;N.clear();q=N.new('ShaderNodeBsdfTransparent');u=N.new('ShaderNodeOutputMaterial');t.node_tree.links.new(q.outputs[0],u.inputs[0])
    for o in e.children_recursive:
        if o.type=='MESH':
            for i,m in enumerate(o.data.materials):
                if m and 'glass' in m.name.lower():o.data.materials[i]=t
    bpy.context.view_layer.update();h=[o for o in e.children_recursive if o.name.startswith('houd_hand')][0];f=[o for o in e.children_recursive if o.name.startswith('alarm')][0]
    from mathutils import Matrix
    ax=(f.matrix_world.to_3x3()@Vector((0,-1,0))).normalized();c=h.matrix_world.translation.copy();h.matrix_world=Matrix.Translation(c)@Matrix.Rotation(math.radians(180),4,ax)@Matrix.Translation(-c)@h.matrix_world
def cart(loc=(0,0,0),rot=0):
    old=set(bpy.data.objects);w=wood('dark_wooden_planks',1);wheel((0,0,.62),rot=0);wheel((0,1.25,.62),rot=0);box((2.0,1.0,.07),(0,.62,.86),w);box((2.0,.05,.34),(0,.13,1.06),w);box((2.0,.05,.34),(0,1.11,1.06),w);cyl((-2.6,.62,.8),(-.6,.62,.84),.045,w)
    for x in(-.9,.9):
        for y in(.16,1.08):cyl((x,y,.9),(x,y,2.0),.028,w)
    lathe([(0,.42),(.25,.38),(.6,.24),(.95,.06),(1.12,-.04),(1.1,-.07),(.9,.02),(.5,.2),(0,.36)],mat('cloth',(.42,.05,.03),.9,bump=.5,bs=30),(0,.62,2.0));lathe([(0,.16),(.02,.12),(.05,.08),(.02,.04),(.06,0),(0,0)],brass(),(0,.62,2.4))
    for x in(-.7,0,.7):bell(1.98,True,x,-.3,1.1)
    e=bpy.data.objects.new('cart',None);bpy.context.collection.objects.link(e)
    for o in set(bpy.data.objects)-old-{e}:
        if o.parent is None:o.parent=e
    e.location=loc;e.rotation_euler[2]=math.radians(rot);return e
C={}
def S(f):C[f.__name__]=f;return f
@S
def bell1():
    world('lush_dirt_path',200,1.25);box((1.6,.09,.09),(0,0,1.045),wood('dark_wooden_planks',1),bev=.008);bell(1.0,True,0);bell(1.0,True,.34);bell(1.0,True,-.34);light((-1,-1.2,1.6),(0,0,.9),14,.5,(1,.85,.65))
    camera((-.3,-.72,.80),(.05,0,.885),62,2.4,(0,0,.86));return 0
@S
def wheel1():
    world('lush_dirt_path',150,1.3);plane(16,16,(0,0,0),ph('g','dirt_floor',8));cart((0,0,0),8)
    grass(26,((-2.6,2.6),(-1.2,-.3)),1.6);grass(26,((-3.4,3.4),(1.7,3.6)),1.9,3);light((-2.5,-3,3),(0,0,1),160,1,(1,.82,.6))
    camera((-1.9,-4.1,.75),(0,0,1.18),38,3.2,(0,-.05,1));return .15
@S
def bee1():
    world('meadow',40,1.2);random.seed(4)
    for k,(x,y,z) in enumerate([(-.075,.0,.26),(.06,.035,.27),(.0,.14,.3),(-.2,.16,.3),(.2,.18,.3),(-.12,.32,.32),(.13,.36,.33),(.3,.4,.33),(-.32,.42,.33)]):model('flower_gazania',(x,y,0),50*k,pick=[k%4+4],size=z)
    grass(8,((-.5,.5),(.35,1)),.7,2);bpy.context.view_layer.update()
    dg=bpy.context.evaluated_depsgraph_get();H=[]
    for i in range(60):
        x,y=random.uniform(-.13,.13),random.uniform(-.05,.1);h=bpy.context.scene.ray_cast(dg,(x,y,1),(0,0,-1))
        if h[0]:H.append(h[1].copy())
    H.sort(key=lambda p:-p.z);used=[]
    for p in H:
        if all((p-q).length>.055 for q in used):used.append(p)
        if len(used)==3:break
    for p,a in zip(used,(200,-20,120)):bee((p.x,p.y,p.z+.006),a,1.5)
    c=used[0];bee((c.x+.05,c.y-.03,c.z+.045),160,1.5);print('H',[tuple(round(v,3) for v in p) for p in used])
    m=sum((p for p in used),Vector())/len(used);camera((m.x+.05,m.y-.36,m.z+.1),(m.x,m.y,m.z+.012),70,5.6,(c.x,c.y,c.z));return 0
@S
def leaf1():
    world('lythwood_room',60,.55);table('dark_planks',1.3);m=tex('leaf',T+'leaf.png',None,.7);e=mat('edge',(.45,.28,.1),.8,bump=.4,bs=90)
    random.seed(2)
    for i in range(9):box((.46,.043,.0016),(random.uniform(-.003,.003),random.uniform(-.002,.002),.002+i*.0019),e,(0,0,random.uniform(-.5,.5)),.0004)
    plane(.46,.0432,(0,0,.0185),m);plane(.46,.0432,(.03,-.085,.0036),m,(0,0,-5));box((.46,.043,.0024),(.03,-.085,.002),e,(0,0,-5),.0004)
    for x in(-.12,.12):tor(.0025,.0009,(x,0,.0195),rope(),(0,0,0),32,8)
    tube([(-.12,0,.02),(-.15,.05,.012),(-.2,.09,.004),(-.12,.13,.004),(-.02,.1,.004)],.0014,rope())
    model('vintage_oil_lamp',(.2,.2,0),0,size=.34);light((.2,.17,.3),(0,0,0),1.6,.05,(1,.62,.28));light((-.6,-.5,.7),(0,0,0),3,.5,(1,.8,.6))
    camera((-.06,-.5,.27),(.0,.02,.03),42,3.6,(0,-.02,.02));return .3
@S
def rain1():
    world('misty_pines',30,1.1);plane(10,10,(0,0,0),ph('g','brown_mud_leaves_01',5));random.seed(6)
    for i in range(10):model('fern_02',(random.uniform(-1.1,1.1),random.uniform(-.1,1.8),0),random.uniform(0,360),1,pick=[i])
    for i in range(5):model('periwinkle_plant',(random.uniform(-.5,.5),random.uniform(-.35,.1),0),random.uniform(0,360),1,pick=[i])
    camera((0,-1.35,.42),(0,.3,.3),42,2.8,(0,0,.25));return 0
@S
def wait1():
    world('courtyard_night',200,.5);table('dark_planks',1.2);model('Lantern_01',(.16,.1,0),25,size=.36);light((.16,.1,.16),(0,-.3,0),2.2,.04,(1,.55,.2));light((-.7,-.6,.6),(0,0,.1),3,.4,(1,.7,.45))
    random.seed(3)
    for i in range(3):model('periwinkle_plant',(-.2+.07*i,.02,.005),20*i,1,pick=[i+2],size=.22,tilt=(80,0))
    camera((-.15,-.72,.24),(.04,.02,.14),52,2.4,(.1,.05,.15));return .3
@S
def horn1():
    world('urban_street_01',95,1.1);table('brown_planks_05',1.2);model('Megaphone_01',(0,0,-.012),-140,size=.34);camera((-.12,-.78,.2),(0,0,.14),50,2.4,(0,-.05,.13));return 0
def hphones(loc,rot=0):
    old=set(bpy.data.objects);k=mat('hk',(.03,.03,.035),.45);l=mat('hl',(.02,.02,.02),.8,bump=.5,bs=200);r=mat('hr',(.7,.05,.04),.3,coat=.6)
    tube([(.085*math.cos(a),0,.085*math.sin(a)*1.15+.06) for a in[math.radians(q) for q in range(-8,190,12)]],.0075,k)
    for q in(1,-1):
        cyl((q*.072,0,.045),(q*.092,0,.045),.036,k,bev=.006);cyl((q*.092,0,.045),(q*.0945,0,.045),.03,r,bev=.001);o=tor(.026,.012,(q*.066,0,.045),l,(0,90,0))
    e=bpy.data.objects.new('hp',None);bpy.context.collection.objects.link(e)
    for o in set(bpy.data.objects)-old-{e}:
        if o.parent is None:o.parent=e
    e.location=loc;e.rotation_euler=(math.radians(-68),0,math.radians(rot))
@S
def head1():
    world('comfy_cafe',120,1.1);table();phone('ph2.png',(.12,-.02,.006),(0,0,-14));hphones((-.09,.03,.045),18);light((-.5,-.4,.7),(0,0,0),5,.4)
    camera((-.03,-.55,.36),(.01,.01,.02),44,3.4,(0,0,.03));return 0
@S
def night1():
    world('courtyard_night',200,.18);table('dark_planks',1.2);clock((-.1,.05,0),12,.19);model('vintage_oil_lamp',(.17,.13,0),0,size=.36);light((.17,.1,.3),(-.1,0,.08),2.2,.05,(1,.6,.28));light((-.5,-.7,.5),(-.1,0,.08),1.5,.4,(.5,.65,1));camera((-.05,-.62,.19),(.02,.04,.13),52,2.4,(-.1,0,.1));return .3
@S
def dusk1():
    world('sunset_meadow_path',0,1.2);plane(30,30,(0,0,0),ph('g','dirt_floor',14));cart((.5,2.2,0),0);grass(60,((-2.6,3),(-.6,3.8)),1.7,5);random.seed(1)
    for i in range(6):model('flower_gazania',(random.uniform(-1.1,.9),random.uniform(-.6,.1),0),random.uniform(0,360),1.4,pick=[i])
    camera((-.3,-3.4,.55),(.1,1.5,1.15),32,3.6,(.4,1.8,1));return .1
@S
def msg1():
    world('courtyard_night',200,.15);table('dark_planks',1.2);phone('ph1.png',(-.035,-.06,.055),(38,0,8),1.25);box((.1,.03,.06),(-.045,.0,.03),wood('fine_grained_wood',2),(0,0,8));clock((.17,.08,0),-15,.17);light((-.05,-.2,.35),(-.04,-.05,.05),.8,.2,(.75,.9,1));light((.5,.3,.5),(.1,.05,.05),2.2,.2,(1,.6,.3));camera((.03,-.62,.25),(.05,.02,.085),48,3,(-.02,-.06,.07));return .35
@S
def tea1():
    world('comfy_cafe',120,1);table('dark_planks',1.2);glass((-.06,-.05,0));glass((.03,-.09,0));glass((-.13,.03,0));model('vintage_electric_kettle',(.14,.1,0),200,size=.26);model('brass_pot_01',(-.2,.24,0),0,size=.22);light((-.6,-.5,.7),(0,0,.05),7,.4,(1,.86,.7))
    camera((-.08,-.72,.24),(.02,.03,.1),46,2.8,(-.03,-.07,.05));return .1
@S
def menu1():
    world('comfy_cafe',30,1.1);plane(8,8,(0,0,0),wood('brown_planks_05',4));model('standing_chalkboard_01',(0,0,0),0);bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();r=lambda z,x=0:bpy.context.scene.ray_cast(dg,(x,-3,z),(0,1,0))[1]
    a,b=r(.6),r(1.2);print('BOARD',a,b);d=(b-a).normalized();n=Vector((0,-d.z,d.y));c=(a+b)/2+n*.004
    plane(.66,.95,c,tex('bd',T+'board.png',None,.9),(math.degrees(math.atan2(d.z,d.y)),0,0));light((-1,-1.6,1.9),(0,0,.9),26,.6,(1,.9,.75))
    camera((-.4,-2.5,1.0),(0.05,0,.86),46,2.8,(0,-.2,.9));return 0
@S
def cash1():
    world('comfy_cafe',120,1);table('dark_planks',1.2);model('CashRegister_01',(0,.05,0),-18,size=.5);glass((-.2,-.22,0));light((-.7,-.8,.8),(0,0,.2),12,.4,(1,.88,.7));camera((-.14,-1.25,.42),(-.02,0,.23),48,2.8,(-.02,-.12,.2));return .1
@S
def brain1():
    world('artist_workshop',60,.35);table('dark_planks',1.2);model('circuit_board',(0,0,.002),24,size=.34);light((-.3,.35,.35),(0,0,0),3,.2,(.3,.6,1));light((.4,-.3,.35),(0,0,0),2.4,.2,(1,.5,.25));camera((-.1,-.34,.2),(.0,.0,.015),50,2.6,(0,-.02,.01));return .3
@S
def tools1():
    world('auto_service',40,1.3);table('brown_planks_05',1.2);model('metal_toolbox',(.05,.16,0),12,size=.44);model('adjustable_wrench',(-.17,-.09,.0),70,size=.24,tilt=(90,0));model('combination_wrench',(-.0,-.15,0),95,size=.2);model('ratchet_wrench',(.13,-.12,0),80,size=.22,tilt=(90,0));light((-.6,-.6,.8),(0,0,.05),8,.4,(1,.9,.75));camera((-.1,-.78,.42),(.0,.03,.09),48,3.4,(0,-.02,.08));return .1
def paper(img,loc,rot=0,w=.15):
    box((w*1.04,w*1.38,.012),(loc[0],loc[1],.006),mat('pg',(.85,.8,.68),.9,bump=.2,bs=200),(0,0,rot),.002);plane(w,w*1.333,(loc[0],loc[1],.0126),tex('pp',T+img,None,.9),(0,0,rot))
    cyl((loc[0]+w*.85,loc[1]-.07,.006),(loc[0]+w*.75,loc[1]+.06,.006),.0045,mat('pen',(.03,.08,.4),.2,coat=1));cyl((loc[0]+w*.85,loc[1]-.07,.006),(loc[0]+w*.862,loc[1]-.085,.006),.0045,brass(),.0008)
@S
def note1():
    world('artist_workshop',60,1.1);table('dark_planks',1.2);paper('note.png',(-.02,0),7);glass((.19,.1,0));light((-.5,-.2,.6),(0,0,0),4,.3,(1,.88,.7));camera((-.03,-.30,.30),(.02,.005,.0),45,3.6,(-.02,0,.01));return .1
@S
def home1():
    world('artist_workshop',200,1.1);table('brown_planks_05',1.2);paper('home.png',(-.02,0),-6);glass((-.2,.1,0));light((.5,-.2,.6),(0,0,0),4,.3,(1,.88,.7));camera((.03,-.30,.30),(-.02,.005,.0),45,3.6,(-.02,0,.01));return .1
@S
def goal1():
    world('comfy_cafe',120,1.1);table('dark_planks',1.2);paper('goal.png',(0,0),-8);light((-.5,-.3,.6),(0,0,0),4,.3,(1,.9,.75));glass((.2,.12,0));camera((.04,-.30,.30),(.02,.005,.0),45,3.6,(0,0,.01));return .1
@S
def done1():
    world('comfy_cafe',200,1);table('dark_planks',1.2);phone('ph2.png',(-.03,-.05,.055),(38,0,-8),1.25);box((.1,.03,.06),(-.02,.01,.03),wood('fine_grained_wood',2),(0,0,-8));glass((-.17,-.02,0));glass((.13,.06,0));light((-.5,-.5,.7),(0,0,.05),6,.4,(1,.88,.7));camera((-.03,-.62,.25),(-.01,.02,.075),48,3,(-.03,-.05,.07));return .1
if __name__=='__main__':
    for n in(sys.argv[1:] or C):
        try:reset();x=C[n]() or 0;render(n,exp=x)
        except Exception as e:import traceback;traceback.print_exc()
