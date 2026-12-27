"""fin.py [names]: realistic pictures for Tamil Fintech; the object sits right of the middle, the left stays calm for text"""
from sc import *
T=A+'tx/f_'
def sheet(img,loc,w,h,rot=0,th=.0012,n=1,rough=.85):
    x,y,z=loc
    for i in range(n):box((w,h,th),(x+.002*math.sin(i*3),y+.002*math.cos(i*2),z+th*(i+.5)),mat('ps',(.86,.85,.8),.9),(0,0,rot+(i-n+1)*1.1),.0003)
    return plane(w,h,(x,y,z+th*n+.0002),tex('sh'+img,T+img+'.png',None,rough),(0,0,rot))
def pen(a,b,col,r=.0045):
    a,b=Vector(a),Vector(b);d=(b-a).normalized();cyl(a,b,r,mat('pn',col,.2,coat=1));cyl(b,b+d*.018,r*.95,steel(),r*.25);cyl(a-d*.012,a,r*1.05,steel());cyl(a+d*.0,a+d*.035,.0014,steel()) if 0 else None
def cam(o,t,l=50,f=3.2,fo=None):camera(o,t,l,f,fo or t)
def desk(h='reading_room',r=120,st=.7,t='dark_planks'):world(h,r,st);table(t,1.2)
key=lambda p=5,c=(1,.88,.72):light((-.55,-.35,.65),(.05,0,0),p,.35,c)
F={}
def cork():
    m=mat('cork',(.50,.31,.15),.95,bump=.9,bs=170);N=m.node_tree.nodes;L=m.node_tree.links;n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=260;n.inputs['Detail'].default_value=5;c=N.new('ShaderNodeValToRGB');e=c.color_ramp.elements;e[0].position=.36;e[0].color=(.30,.16,.07,1);e[1].position=.6;e[1].color=(.56,.33,.15,1);g=N.new('ShaderNodeTexCoord');L.new(g.outputs['Object'],n.inputs[0]);L.new(n.outputs[0],c.inputs[0]);L.new(c.outputs[0],N['Principled BSDF'].inputs['Base Color']);return m
def S2(f):F[f.__name__]=f;return f
@S2
def fail():
    desk();sheet('omrf',(.07,.02,0),.30,.30,-9,n=4);pen((.235,-.16,.0055),(.262,-.02,.0055),(.6,.01,.01));glass((.27,.18,0));key();cam((-.09,-.46,.40),(-.05,.0,.0),45);return .1
@S2
def redpen():
    desk('school_hall',60,.8,'brown_planks_05');sheet('omrr',(.08,.02,0),.30,.30,7,n=3);pen((.07,-.125,.0095),(.17,-.045,.0095),(.65,.01,.01),.005);key(4);cam((-.08,-.42,.32),(-.045,.0,.01),45);return .1
@S2
def licence():
    desk();sheet('cert',(.10,.09,0),.30,.212,-7);box((.0856,.054,.0009),(.035,-.075,.0018),mat('lc',(.8,.85,.9),.3,coat=.6),(0,0,11),.0003);plane(.0846,.0533,(.035,-.075,.0025),tex('lic',T+'lic.png',None,.3),(0,0,11));k=steel()
    tor(.013,.0012,(.115,-.075,.0025),k,(0,0,0));box((.012,.045,.002),(.13,-.103,.002),k,(0,0,28),.0006);cyl((.12,-.083,.0005),(.12,-.083,.005),.011,black());key();cam((-.08,-.44,.35),(-.03,.01,.0),46);return .1
@S2
def form():
    desk('comfy_cafe',120,1,'brown_planks_05');model('clipboard',(.10,.0,0),0,size=.34);bpy.context.view_layer.update();sheet('form',(.10,-.012,.012),.195,.276,0,n=3);pen((.24,-.12,.006),(.20,.03,.006),(.02,.06,.35));glass((-.02,.21,0));key(5);cam((-.02,-.40,.34),(.02,-.005,.0),45);return .1
@S2
def report():
    desk('reading_room',200,.7);sheet('rep',(.08,.02,0),.21,.297,-10,n=5);model('magnifying_glass_01',(.115,-.075,.008),-35,size=.2,tilt=(90,0));glass((.26,.17,0));key();cam((-.05,-.38,.30),(.0,.01,.0),45);return .1
def monitor(img,loc,rot=0,w=.54):
    old=set(bpy.data.objects);h=w*.5625;b=mat('mb',(.02,.02,.022),.35);box((w+.016,.018,h+.02),(0,0,h/2+.12),b,bev=.005);plane(w,h,(0,-.0096,h/2+.12),tex('mon',T+img+'.png',None,.25,1,1.1),(90,0,0));box((.05,.03,.16),(0,.03,.09),b,bev=.006);box((.24,.18,.01),(0,.03,.005),b,bev=.004)
    e=bpy.data.objects.new('m',None);bpy.context.collection.objects.link(e)
    for o in set(bpy.data.objects)-old-{e}:o.parent=e
    e.location=loc;e.rotation_euler[2]=math.radians(rot)
def keyb(loc,rot=0):
    old=set(bpy.data.objects);box((.36,.12,.012),(0,0,.006),mat('kb',(.03,.03,.034),.5),bev=.004);k=mat('kk',(.09,.09,.10),.55)
    for r in range(5):
        for c in range(14):box((.0205,.019,.007),(-.163+c*.025,.044-r*.0225,.0145),k,bev=.0022)
    e=bpy.data.objects.new('k',None);bpy.context.collection.objects.link(e)
    for o in set(bpy.data.objects)-old-{e}:o.parent=e
    e.location=loc;e.rotation_euler[2]=math.radians(rot)
@S2
def screen():
    world('reading_room',30,.3);table('dark_planks',1.2);monitor('chart',(.22,.2,0),-14,.62);keyb((.13,-.1,0),-8);glass((-.13,.02,0));light((-.5,-.5,.7),(.1,0,.1),4,.4,(.7,.82,1));cam((-.12,-1.12,.38),(.05,.05,.2),45,3.2,(.2,.12,.2));return .1
@S2
def blocks():
    desk('comfy_cafe',120,.9,'brown_planks_05')
    for n,x,y,r in(('5',-.03,-.01,14),('15',.075,.015,-6),('8',.18,-.01,-20)):
        s=.082;box((s,s,s),(x,y,s/2),wood('fine_grained_wood',2),(0,0,r),.006);a=math.radians(r);plane(s*.80,s*.80,(x+math.sin(a)*(s/2+.0006),y-math.cos(a)*(s/2+.0006),s/2),tex('n'+n,T+f'n{n}.png',None,.7),(90,0,r))
    model('potted_plant_04',(.24,.25,0),0,size=.3);key(4);cam((-.07,-.80,.22),(-.02,0,.05),50,3);return .1
@S2
def doors():
    world('large_corridor',90,.5);plane(8,8,(0,0,0),wood('dark_planks',4));wl=mat('wall',(.55,.52,.46),.9,bump=.15,bs=60);box((8,.1,3.2),(0,.06,1.6),wl)
    for i,(n,x) in enumerate((('d5',-.35),('d15',1.0),('d8',2.35))):
        box((1.06,.06,2.16),(x,0,1.08),mat('fr',(.75,.73,.68),.6),bev=.01);box((.9,.05,2.02),(x,-.025,1.01),wood('dark_wooden_planks',1),bev=.008);box((.46,.012,.28),(x,-.058,1.52),steel(),bev=.004);plane(.43,.258,(x,-.066,1.52),tex(n,T+n+'.png',None,.4),(90,0,0));cyl((x+.36,-.05,1.0),(x+.36,-.11,1.0),.012,brass());cyl((x+.37,-.11,1.0),(x+.24,-.11,1.0),.011,brass());light((x,-.9,2.9),(x,0,1.1),26,.3,(1,.86,.66))
    cam((-1.0,-6.0,1.45),(-.15,0,1.12),35,4,(1,0,1.2));return .1
@S2
def names():
    desk('wooden_lounge',60,.8)
    for n,x,y,r in(('p1',-.05,-.03,14),('p2',.11,.03,0),('p3',.27,-.01,-14)):
        a=math.radians(r);w=.135;e=bpy.data.objects.new('c',None);bpy.context.collection.objects.link(e);h=.062
        for s in(-1,1):o=box((w,.0016,h),(0,s*.0135,.028),mat('cd',(.93,.92,.88),.8),(-s*25*-1,0,0),.0004);o.parent=e
        q=plane(w*.97,w*.97*400/900,(0,-.0152,.0282),tex(n,T+n+'.png',None,.8),(65,0,0));q.parent=e;e.location=(x,y,0);e.rotation_euler[2]=a;glass((x+.035,y+.12,0))
    key(5);cam((-.05,-.98,.34),(.0,.02,.045),46,4,(.1,0,.03));return .1
def coin(x,y,z,m,r=.0125):cyl((x,y,z),(x,y,z+.0018),r,m,bev=.0003)
@S2
def coins():
    desk('reading_room',120,.7);g=mat('gold',(.83,.60,.2),.25,1,bump=.05,bs=400,var=.08);random.seed(2)
    for i,n in enumerate((4,8,13,19)):
        for k in range(n):coin(.03+i*.036+random.uniform(-.0008,.0008),-.055+random.uniform(-.0008,.0008),k*.00185,g)
    for i in range(7):coin(random.uniform(.0,.2),random.uniform(-.115,-.085),.0002+.0003*i,g)
    box((.2,.12,.004),(.1,.08,.002),mat('ev',(.6,.45,.28),.9),(0,0,-8),.001);plane(.2,.12,(.1,.08,.0043),tex('env',T+'env.png',None,.9),(0,0,-8));key(4);cam((-.03,-.36,.17),(.02,.0,.02),46,3,(.09,-.05,.015));return .1
@S2
def sticky():
    world('blender_institute',60,.7);box((2,.02,1.4),(0,.01,.5),cork(),bev=.001);r=mat('pin',(.7,.03,.03),.25,coat=1)
    for n,x,z,a in(('st1',-.03,.56,4),('st2',.125,.52,-5),('st3',.275,.57,3)):
        box((.142,.0012,.142),(x,-.003,z),mat('q',(.8,.75,.5),.9),(0,-a,0),.0003);o=plane(.14,.14,(x,-.0042,z),tex(n,T+n+'.png',None,.9));o.rotation_euler=(math.radians(90),math.radians(-a),0);cyl((x,-.004,z+.057),(x,-.016,z+.057),.0045,r,.006);
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.0075,location=(x,-.018,z+.057));fin(bpy.context.object,r)
    light((-.7,-.7,1.1),(.1,0,.5),9,.3,(1,.9,.78));cam((-.09,-1.12,.53),(-.015,0,.53),46,4);return .1
@S2
def paper3():
    desk('school_hall',60,.8);sheet('qp',(.09,.015,0),.21,.297,-8,n=6);pen((.22,-.13,.009),(.215,.02,.009),(.02,.05,.35));model('alarm_clock_01',(.25,.17,0),-20,size=.12);key(5);cam((-.04,-.38,.31),(.01,.01,.0),45);return .1
def crump(x,y,s,seed):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=6,radius=s,location=(x,y,s*.8));o=bpy.context.object
    for i,(sc,st) in enumerate(((.034,.026),(.017,.016),(.008,.006))):
        t=bpy.data.textures.new(f'v{seed}{i}','VORONOI');t.noise_scale=sc;t.distance_metric='DISTANCE';d=o.modifiers.new('d','DISPLACE');d.texture=t;d.strength=st;d.texture_coords='GLOBAL';d.mid_level=.5
    fin(o,mat('cp',(.88,.87,.83),.9),False)
@S2
def crumple():
    desk('comfy_cafe',200,.9);sheet('neat',(.12,.03,0),.19,.25,-9,n=9);pen((.23,-.12,.012),(.225,.03,.012),(.02,.05,.35));crump(-.05,-.05,.03,1);crump(-.005,-.115,.026,2);crump(-.085,.05,.028,3);key(5);cam((-.10,-.50,.35),(-.045,.0,.01),45);return .1
@S2
def stairs():
    world('reading_room',120,.75);plane(6,6,(0,0,0),wood('dark_planks',3));m=wood('fine_grained_wood',2)
    for i in range(4):
        x=.02+i*.115;h=.075*(i+1);box((.112,.30,h),(x,0,h/2),m,bev=.003);plane(.104,.030,(x,-.1512,h-.03),tex(f's{i+1}',T+f's{i+1}.png',None,.6),(90,0,0))
    g=mat('gold',(.83,.60,.2),.25,1);cyl((.365,-.02,.30),(.365,-.02,.306),.03,black());cyl((.365,-.02,.306),(.365,-.02,.34),.006,g,.01);lathe([(0,0),(.008,.002),(.024,.02),(.028,.05),(.0265,.05),(.022,.022),(0,.006)],g,(.365,-.02,.338))
    light((-.7,-.8,1),(.15,0,.15),12,.4,(1,.88,.72));cam((-.08,-1.36,.40),(.05,0,.185),46,3.5,(.2,-.15,.17));return .1
@S2
def summary():
    desk('wooden_lounge',60,.9,'brown_planks_05');sheet('sum',(.09,.01,0),.21,.277,-8,n=9);pen((.23,-.11,.012),(.215,.04,.012),(.55,.02,.02));glass((.27,.16,0));key(5);cam((-.04,-.38,.31),(.01,.005,.0),45);return .1
if __name__=='__main__':
    for n in(sys.argv[1:] or F):
        try:reset();x=F[n]() or 0;render('fin_'+n+os.environ.get('SUF',''),exp=x)
        except Exception as e:import traceback;traceback.print_exc()
