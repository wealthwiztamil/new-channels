"""rooms.py [names]: realistic rooms with big screens. The screens stay dark here; the film draws live charts on them."""
from fin import *
from bpy_extras.object_utils import world_to_camera_view as wcv
import json
R={};Q={}
def RM(f):R[f.__name__]=f;return f
def tv(n,loc,w,h):
    x,y,z=loc;box((w+.07,.05,h+.07),(x,y,z),mat('bez',(.012,.012,.014),.3),bev=.008);plane(w,h,(x,y-.0262,z),mat('scr'+n,(.008,.012,.03),.12,emit=(.05,.09,.22),es=.55),(90,0,0));Q[n]=[(x-w/2,y-.0262,z+h/2),(x+w/2,y-.0262,z+h/2),(x+w/2,y-.0262,z-h/2),(x-w/2,y-.0262,z-h/2)]
def laptop(n,loc,rot=0,w=.34):
    """the screen faces -y, the side of the person who uses it"""
    old=set(bpy.data.objects);m=mat('al',(.55,.56,.58),.32,.9);d=w*.66;h=w*.62;box((w,d,.014),(0,0,.007),m,bev=.005)
    k=mat('lk',(.03,.03,.034),.5)
    for r in range(5):
        for c in range(12):box((w*.066,d*.085,.003),(-w*.40+c*w*.0727,d*.30-r*d*.105,.0152),k,bev=.001)
    box((w*.3,d*.26,.001),(0,-d*.31,.0145),mat('tp',(.42,.43,.45),.3,.8),bev=.0004)
    e2=bpy.data.objects.new('lid',None);bpy.context.collection.objects.link(e2);o2=set(bpy.data.objects);box((w,.008,h),(0,0,h/2),m,bev=.004);plane(w*.94,h*.92,(0,-.0045,h/2),mat('ls'+n,(.01,.014,.03),.15,emit=(.06,.11,.25),es=.6),(90,0,0))
    for o in set(bpy.data.objects)-o2:o.parent=e2
    e2.location=(0,d/2,.012);e2.rotation_euler[0]=math.radians(-14)
    e=bpy.data.objects.new('L',None);bpy.context.collection.objects.link(e)
    for o in set(bpy.data.objects)-old-{e}:
        if o.parent is None:o.parent=e
    e.location=loc;e.rotation_euler[2]=math.radians(rot);bpy.context.view_layer.update()
    M=e2.matrix_world;Q[n]=[tuple(M@Vector((a*w*.47,-.0047,h/2+b*h*.46))) for a,b in((-1,1),(1,1),(1,-1),(-1,-1))]
def shell(wallc,floor,w=12,d=9,h=3.6,rep=5):
    plane(w,d,(0,-d/2+1,0),wood(floor,rep));wl=mat('wall',wallc,.92,bump=.12,bs=45);box((w,.1,h),(0,1.05,h/2),wl);box((.1,d,h),(-w/2,-d/2+1,h/2),wl);box((.1,d,h),(w/2,-d/2+1,h/2),wl);box((w,d,.1),(0,-d/2+1,h+.05),mat('ceil',(.8,.79,.76),.95));box((w,.03,.12),(0,.985,.06),mat('sk',(.85,.84,.8),.5),bev=.005)
def area(loc,t,p,s,c):light(loc,t,p,s,c)
def strips(xs,y=-1.5,p=60,c=(1,.95,.86)):
    for x in xs:light((x,y,3.5),(x,y,0),p,1.1,c)
@RM
def rclass():
    world('school_hall',60,.35);shell((.34,.47,.50),'brown_planks_05');strips((-3,0,3),-1.4,85);strips((-2,2),-4.5,45)
    tv('wall',(.0,.95,1.98),3.3,1.86)
    for s in(-1,1):box((.9,.32,2.1),(s*3.9,.78,1.05),wood('fine_grained_wood',2),bev=.01)
    for s in(-1,1):
        for j in range(3):
            model('book_encyclopedia_set_01',(s*3.9,.62,.55+j*.55),0,size=.62)
    model('potted_plant_04',(2.65,.55,0),0,size=.95);model('potted_plant_04',(-2.65,.55,0),40,size=.95)
    n=0
    for j,(y,xs) in enumerate(((-1.25,(-2.1,-.7,.7,2.1)),(-2.75,(-1.65,0,1.65)))):
        for x in xs:
            t=wood('fine_grained_wood',2);box((1.05,.52,.035),(x,y,.74),t,bev=.006);b=mat('leg',(.05,.05,.055),.4,.7)
            for a in(-.46,.46):
                for q in(-.2,.2):cyl((x+a,y+q,0),(x+a,y+q,.73),.016,b)
            n+=1;laptop(f'l{n}',(x,y+.02,.758),0,.42)
    return ((0,-6.1,1.95),(0,.6,1.42),32),['wall']+[f'l{i}' for i in range(1,n+1)]
@RM
def rtrade():
    world('blender_institute',60,.25);shell((.045,.075,.16),'dark_planks');strips((-3,3),-2.2,40,(.75,.86,1));light((0,-4.6,3.3),(0,-1.6,.8),30,1.2,(.8,.9,1))
    tv('wall',(0,.95,2.2),4.7,1.75)
    wd=wood('dark_wooden_planks',1);box((5.6,.75,.05),(0,-1.7,.75),wd,bev=.008);b=mat('leg',(.05,.05,.055),.4,.7)
    for a in(-2.6,0,2.6):box((.06,.6,.72),(a,-1.7,.36),b,bev=.004)
    for i,x in enumerate((-1.9,-.64,.64,1.9)):
        tv(f'm{i+1}',(x,-1.55,1.22),1.1,.62);box((.05,.04,.2),(x,-1.52,.86),b,bev=.004);box((.3,.2,.015),(x,-1.55,.78),b,bev=.004);keyb((x,-1.9,.775),0)
    return ((0,-6.0,1.95),(0,.4,1.48),33),['wall','m1','m2','m3','m4']
@RM
def rhome():
    world('comfy_cafe',120,.45);shell((.62,.47,.29),'brown_planks_05');strips((-2.5,2.5),-1.6,75,(1,.86,.68))
    tv('wall',(-.2,.95,1.85),2.7,1.52);t=wood('dark_wooden_planks',1);box((3.4,.5,.45),(-.2,.7,.35),t,bev=.01)
    model('potted_plant_04',(2.5,.45,0),0,size=1.3);model('book_encyclopedia_set_01',(1.0,.62,.575),0,size=.5);model('alarm_clock_01',(-1.55,.6,.575),0,size=.2)
    w=wood('fine_grained_wood',2);box((1.5,.8,.05),(0,-1.9,.45),w,bev=.012)
    for a in(-.66,.66):
        for q in(-.32,.32):box((.06,.06,.43),(a,-1.9+q,.215),w,bev=.006)
    laptop('l1',(0,-1.85,.476),0,.5);glass((.55,-2.0,.476),.11,.042);glass((-.55,-1.8,.476),.11,.042)
    return ((0,-5.4,1.75),(-.05,.6,1.28),34),['wall','l1']
if __name__=='__main__':
    P={}
    for n in(sys.argv[1:] or R):
        reset();Q.clear();(o,t,l),N=R[n]();camera(o,t,l,16,t);s=bpy.context.scene;s.render.resolution_x,s.render.resolution_y=1920,1080;bpy.context.view_layer.update()
        P[n]={k:[[round(v.x*1920,1),round((1-v.y)*1080,1)] for v in(wcv(s,s.camera,Vector(p)) for p in Q[k])] for k in N}
        render(n,exp=.35);json.dump(P[n],open(A+f'out/{n}.json','w'));print(n,P[n],flush=True)
