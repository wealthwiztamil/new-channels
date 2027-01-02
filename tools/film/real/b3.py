"""b3.py: small kit for realistic films in Blender (Cycles): materials with haze, shapes, camera."""
import bpy,math,random,os,sys
from mathutils import Vector as V
random.seed(4);R=random.uniform;S=None
cl=lambda x,a=0,b=1:max(a,min(b,x));mix=lambda a,b,k:a+(b-a)*k
def ease(k):k=cl(k);return k*k*(3-2*k)
def hexc(h):h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple((x/12.92 if x<.04045 else((x+.055)/1.055)**2.4) for x in c)+(1,)
def start(w=720,h=1280,samples=20,sun=(38,-35),strength=.085,haze='#c9dcec'):
    global S,HAZE
    bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;S.render.engine='CYCLES';c=S.cycles;c.samples=samples;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=5;c.diffuse_bounces=2;c.glossy_bounces=3;c.transmission_bounces=3;c.transparent_max_bounces=12;c.use_adaptive_sampling=True;c.adaptive_threshold=.04;c.caustics_reflective=c.caustics_refractive=False;c.sample_clamp_indirect=4
    r=S.render;r.resolution_x=w;r.resolution_y=h;r.use_persistent_data=True;r.image_settings.file_format='JPEG';r.image_settings.quality=94;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - High Contrast';S.view_settings.exposure=.3
    W=bpy.data.worlds.new('w');S.world=W;n=W.node_tree.nodes;s=n.new('ShaderNodeTexSky');s.sky_type='MULTIPLE_SCATTERING';s.sun_elevation=math.radians(sun[0]);s.sun_rotation=math.radians(180-sun[1]);s.sun_disc=False;W.node_tree.links.new(s.outputs[0],n['Background'].inputs[0]);n['Background'].inputs[1].default_value=strength
    l=bpy.data.lights.new('sun','SUN');l.energy=5.2;l.angle=.012;l.color=(1,.93,.82);o=bpy.data.objects.new('sun',l);S.collection.objects.link(o);o.rotation_euler=(math.radians(90-sun[0]),0,math.radians(sun[1]));HAZE=hexc(haze)
    cd=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cd);S.collection.objects.link(co);S.camera=co;cd.clip_end=9000;cd.clip_start=.1;return S
def cam(p,t,lens=35):
    c=S.camera;c.location=p;c.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler();c.data.lens=lens
MAT={}
def mat(name,col='#888888',rough=.7,metal=0,var=.12,scale=.6,bump=.15,bs=8,emit=0,haze=1400,coat=0,rand=0,build=None):
    if name in MAT:return MAT[name]
    m=bpy.data.materials.new(name);T=m.node_tree;n=T.nodes;L=T.links.new;b=n['Principled BSDF'];out=n['Material Output'];b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Coat Weight'].default_value=coat
    g=n.new('ShaderNodeNewGeometry');nz=n.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=scale;nz.inputs['Detail'].default_value=6;L(g.outputs['Position'],nz.inputs['Vector'])
    c=hexc(col);h=n.new('ShaderNodeHueSaturation');h.inputs['Color'].default_value=c;mr=n.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=.3;mr.inputs['From Max'].default_value=.7;mr.inputs['To Min'].default_value=1-var*1.6;mr.inputs['To Max'].default_value=1+var;L(nz.outputs[0],mr.inputs['Value']);L(mr.outputs[0],h.inputs['Value'])
    if rand:
        oi=n.new('ShaderNodeObjectInfo');r2=n.new('ShaderNodeMapRange');r2.inputs['To Min'].default_value=.5-rand*.1;r2.inputs['To Max'].default_value=.5+rand*.1;L(oi.outputs['Random'],r2.inputs['Value']);L(r2.outputs[0],h.inputs['Hue'])
    L(h.outputs[0],b.inputs['Base Color'])
    if bump:
        n2=n.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=bs;n2.inputs['Detail'].default_value=5;L(g.outputs['Position'],n2.inputs['Vector']);bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.1;L(n2.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal'])
    if emit:b.inputs['Emission Color'].default_value=c;b.inputs['Emission Strength'].default_value=emit
    if build:build(n,L,b,g)
    if haze:
        cd=n.new('ShaderNodeCameraData');ma=n.new('ShaderNodeMath');ma.operation='DIVIDE';ma.inputs[1].default_value=-haze;ex=n.new('ShaderNodeMath');ex.operation='EXPONENT';su=n.new('ShaderNodeMath');su.operation='SUBTRACT';su.inputs[0].default_value=1;em=n.new('ShaderNodeEmission');em.inputs[0].default_value=HAZE;em.inputs[1].default_value=.8;ms=n.new('ShaderNodeMixShader');L(cd.outputs['View Distance'],ma.inputs[0]);L(ma.outputs[0],ex.inputs[0]);L(ex.outputs[0],su.inputs[1]);L(su.outputs[0],ms.inputs[0]);L(b.outputs[0],ms.inputs[1]);L(em.outputs[0],ms.inputs[2]);L(ms.outputs[0],out.inputs[0])
    MAT[name]=m;return m
def obj(name,me,m=None,loc=(0,0,0),rot=(0,0,0),par=None,sc=(1,1,1)):
    o=bpy.data.objects.new(name,me);S.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;o.scale=sc;o.parent=par
    if m and me and not me.materials:me.materials.append(m)
    return o
def empty(loc=(0,0,0),par=None):o=bpy.data.objects.new('e',None);S.collection.objects.link(o);o.location=loc;o.parent=par;return o
def me(v,f,smooth=False):
    m=bpy.data.meshes.new('m');m.from_pydata(v,[],f);m.update()
    if smooth:m.shade_smooth()
    return m
class B:
    """many pieces -> one mesh"""
    def __init__(s):s.v=[];s.f=[]
    def box(s,x,y,z,a,b,c,rz=0,bev=0):
        i=len(s.v);ca,sa=math.cos(rz),math.sin(rz)
        for dz in(-c/2,c/2):
            for dx,dy in((-a/2,-b/2),(a/2,-b/2),(a/2,b/2),(-a/2,b/2)):s.v.append((x+dx*ca-dy*sa,y+dx*sa+dy*ca,z+dz))
        s.f+=[(i,i+3,i+2,i+1),(i+4,i+5,i+6,i+7)]+[(i+k,i+(k+1)%4,i+4+(k+1)%4,i+4+k) for k in range(4)];return s
    def rod(s,p,q,r,n=8,r2=None):
        p,q=V(p),V(q);d=(q-p).normalized();u=d.orthogonal().normalized();w=d.cross(u);i=len(s.v);r2=r if r2 is None else r2
        for c,rr in((p,r),(q,r2)):
            for k in range(n):a=k/n*6.2832;s.v.append(tuple(c+u*math.cos(a)*rr+w*math.sin(a)*rr))
        s.f+=[(i+k,i+(k+1)%n,i+n+(k+1)%n,i+n+k) for k in range(n)]+[tuple(range(i+n-1,i-1,-1)),tuple(range(i+n,i+2*n))];return s
    def loft(s,secs,cap=True):
        """secs: rings of points"""
        i=len(s.v);n=len(secs[0])
        for r in secs:s.v+=[tuple(p) for p in r]
        for a in range(len(secs)-1):s.f+=[(i+a*n+k,i+a*n+(k+1)%n,i+(a+1)*n+(k+1)%n,i+(a+1)*n+k) for k in range(n)]
        if cap:s.f+=[tuple(range(i+n-1,i-1,-1)),tuple(range(i+(len(secs)-1)*n,i+len(secs)*n))]
        return s
    def ball(s,x,y,z,a,b=None,c=None,n=10):
        b=b or a;c=c or a;m=n//2+1;s.loft([[(x+a*math.sin(p)*math.cos(t/n*6.2832),y+b*math.sin(p)*math.sin(t/n*6.2832),z-c*math.cos(p)) for t in range(n)] for p in[max(.02,min(3.12,i/m*3.1416)) for i in range(m+1)]]);return s
    def mesh(s,smooth=False):return me(s.v,s.f,smooth)
def sq(x,y,z,a,b,p=5,n=32):
    """rounded rectangle ring"""
    o=[]
    for k in range(n):t=k/n*6.2832;c,q=math.cos(t),math.sin(t);o.append((x+a*abs(c)**(2/p)*(1 if c>0 else -1),y+b*abs(q)**(2/p)*(1 if q>0 else -1),z))
    return o
def bevel(o,w=.05,seg=2):
    m=o.modifiers.new('b','BEVEL');m.width=w;m.segments=seg;m.limit_method='ANGLE';return o
def show(L,on=True):
    for o in(L if isinstance(L,(list,tuple)) else [L]):
        o.hide_render=not on;o.hide_viewport=not on
        for c in o.children:show(c,on)
