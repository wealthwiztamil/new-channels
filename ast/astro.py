from lib import *
import numpy as np
s=reset()
M=dict(suit=mat('suit',(.80,.79,.76),.78,bump=.22,bs=55),grey=mat('gr',(.30,.31,.33),.6,.2,bump=.1,bs=90),dark=mat('dk',(.03,.03,.035),.5),shell=mat('sh',(.86,.86,.85),.28,coat=.4),visor=mat('vis',(.95,.62,.20),.045,1),metal=mat('me',(.75,.76,.78),.25,1),red=mat('rd',(.55,.02,.02),.5),blue=mat('bl',(.02,.10,.45),.5))
def seg(P,R,m,wr=.5):   # soft limb with fabric folds
    P=[Vector(p) for p in P];o=[]
    N=60;L=[];
    for i in range(N+1):
        u=i/N*(len(P)-1);j=min(int(u),len(P)-2);f=u-j;f2=f*f*(3-2*f);p=P[j].lerp(P[j+1],f);r=R[j]+(R[j+1]-R[j])*f2;L.append((p,r))
    c=bpy.data.curves.new('l','CURVE');c.dimensions='3D';c.bevel_depth=1;c.bevel_resolution=14;sp=c.splines.new('NURBS');sp.points.add(N)
    for i,(q,(p,r)) in enumerate(zip(sp.points,L)):q.co=(*p,1);q.radius=r*(1+.026*wr*math.sin(i*1.9)*(.5+.5*math.sin(i*.41))+.03*wr*math.sin(i*.77+1))
    sp.use_endpoint_u=True;sp.order_u=4;c.use_fill_caps=True;ob=bpy.data.objects.new('l',c);bpy.context.collection.objects.link(ob);c.materials.append(m);return ob
def ball(p,r,m,sc=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=r,location=p);o=bpy.context.object;o.scale=sc;return fin(o,m)
# body: z up, faces -y
seg([(0,0,.02),(0,0,.20),(0,-.01,.42),(0,0,.60),(0,0,.70)],[.19,.215,.235,.225,.15],M['suit'],.7);ball((0,0,.05),.205,M['suit'],(1,.9,.8))
tor(.205,.016,(0,0,.17),M['grey'],(0,0,0));tor(.150,.022,(0,0,.715),M['metal'],(0,0,0))
arms=[[(-.21,0,.58),(-.33,-.03,.50),(-.47,-.12,.52),(-.60,-.24,.66)],[(.21,0,.58),(.34,-.02,.46),(.45,-.14,.34),(.60,-.27,.38)]]
legs=[[(-.10,0,0),(-.14,-.10,-.24),(-.17,-.15,-.44),(-.20,.02,-.66),(-.21,.12,-.82)],[(.10,0,0),(.16,-.02,-.26),(.20,-.03,-.46),(.24,.12,-.68),(.27,.24,-.80)]]
for a in arms:
    ball(a[0],.115,M['suit']);seg(a,[.105,.098,.085,.07],M['suit'],1.2);d=(Vector(a[3])-Vector(a[2])).normalized();e=Vector(a[3]);cyl(e-d*.02,e+d*.02,.076,M['metal']);ball(e+d*.075,.062,M['grey'],(1,1,1.05))
    for k in range(4):
        o=d.orthogonal().normalized();w=d.cross(o);q=e+d*.10+o*(k-1.5)*.032;tube([q,q+d*.05+w*.012,q+d*.085+w*.04],.0165,M['grey'],6)
    o=d.orthogonal().normalized();w=d.cross(o);tube([e+d*.05+o*.05,e+d*.09+o*.085+w*.02,e+d*.12+o*.09+w*.04],.018,M['grey'],6)
    m=(Vector(a[1])+Vector(a[2]))/2;dd=(Vector(a[2])-Vector(a[1])).normalized();c=cyl(m-dd*.018,m+dd*.018,.099,M['red'],n=64)
for l in legs:
    seg(l,[.125,.125,.112,.10,.088],M['suit'],1.3);d=(Vector(l[4])-Vector(l[3])).normalized();e=Vector(l[4]);cyl(e-d*.02,e+d*.02,.092,M['metal']);b=ball(e+d*.07+Vector((0,-.05,0)),.085,M['shell'],(1,1.55,.85));b.rotation_euler=(.5,0,0);b=ball(e+d*.115+Vector((0,-.05,0)),.088,M['dark'],(1,1.55,.30));b.rotation_euler=(.5,0,0)
# helmet
ball((0,0,.90),.205,M['shell'],(1,1.02,1.02));v=ball((0,-.045,.905),.187,M['visor'],(1,1,.86));tor(.168,.016,(0,-.115,.905),M['shell'],(82,0,0))
for x in(-1,1):box((.045,.07,.07),(x*.205,-.01,.95),M['grey'],bev=.012);cyl((x*.205,-.05,.95),(x*.205,-.062,.95),.022,mat('lamp',(1,1,1),.2,emit=(.9,.95,1),es=14))
# backpack and chest box
box((.42,.20,.60),(0,.27,.46),M['shell'],bev=.04);box((.30,.10,.14),(0,.24,.83),M['shell'],bev=.03)
box((.22,.10,.13),(0,-.245,.43),M['shell'],bev=.02)
for i in range(4):cyl((-.075+i*.05,-.294,.455),(-.075+i*.05,-.31,.455),.014,[M['red'],M['dark'],M['metal'],M['blue']][i],n=24)
box((.14,.012,.025),(0,-.296,.405),M['dark'],bev=.004)
for x in(-1,1):tube([(x*.09,-.27,.37),(x*.17,-.27,.28),(x*.25,-.10,.24),(x*.23,.12,.28)],.017,M['grey'],8);seg([(x*.13,-.215,.62),(x*.15,-.225,.45),(x*.15,-.20,.28)],[.018]*3,M['grey'],0)
box((.055,.012,.035),(.125,-.232,.555),M['blue'],bev=.004)
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.02,.024,.04,1)
light((-2.6,-1.2,-.6),(0,0,.3),420,2.2,(1,.55,.20));light((-1.5,-3,1.2),(0,0,.4),24,1.5,(1,.86,.7));light((2.2,1.6,1.8),(0,0,.4),110,1.0,(.55,.72,1));light((-3,2,.2),(0,0,.3),150,1.2,(1,.50,.15))
camera((.25,-4.6,.55),(0,0,.12),68);s.render.film_transparent=True;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.image_settings.color_depth='8';q=float(os.environ.get('Q','1'));s.render.resolution_x=s.render.resolution_y=int(1100*q);s.render.filepath=A+'out/astro.png';bpy.ops.render.render(write_still=True);print('RENDERED')
