import bpy,math,os,glob,random,time,sys
from mathutils import Vector
A='/home/claude/ast/'
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=int(os.environ.get('SPP','56'));c.use_denoising=True;c.max_bounces=6;c.use_adaptive_sampling=True
    try:c.denoiser='OPENIMAGEDENOISE'
    except Exception as e:print(e)
    s.view_settings.view_transform='AgX'
    try:s.view_settings.look='AgX - Medium High Contrast'
    except Exception as e:print('look',e)
    return s
def find(n):
    g=glob.glob(f'{A}ph-*/{n}');assert g,n;return g[0]
def world(h,rot=0,st=1,bgst=None):
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;N=w.node_tree.nodes;L=w.node_tree.links;N.clear()
    e=N.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(find(f'{h}/{h}_2k.hdr'));m=N.new('ShaderNodeMapping');t=N.new('ShaderNodeTexCoord');b=N.new('ShaderNodeBackground');o=N.new('ShaderNodeOutputWorld')
    m.inputs['Rotation'].default_value[2]=math.radians(rot);b.inputs[1].default_value=st
    L.new(t.outputs['Generated'],m.inputs[0]);L.new(m.outputs[0],e.inputs[0]);L.new(e.outputs[0],b.inputs[0]);L.new(b.outputs[0],o.inputs[0])
def model(n,loc=(0,0,0),rot=0,sc=1,pick=None,size=None,tilt=(0,0)):
    old=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=find(f'{n}/1k/{n}_1k.gltf'));new=[o for o in bpy.data.objects if o not in old]
    top=[o for o in new if o.parent not in new]
    if pick is not None:
        top.sort(key=lambda o:o.name);keep=[top[i%len(top)] for i in pick]
        for o in top:
            if o not in keep:
                for c in list(o.children_recursive)+[o]:bpy.data.objects.remove(c)
        top=keep
        for o in top:o.location=(0,0,0) if len(top)==1 else o.location
    e=bpy.data.objects.new('E_'+n,None);bpy.context.collection.objects.link(e)
    for o in top:o.parent=e
    bpy.context.view_layer.update()
    P=[o.matrix_world@Vector(c) for t in top for o in [t,*t.children_recursive] if o.type=='MESH' for c in o.bound_box]
    lo=[min(p[i] for p in P) for i in range(3)];hi=[max(p[i] for p in P) for i in range(3)]
    if size:sc=size/max(hi[i]-lo[i] for i in range(3))
    for o in top:o.location-=Vector(((lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2]))
    e.location=loc;e.rotation_euler=(math.radians(tilt[0]),math.radians(tilt[1]),math.radians(rot));e.scale=(sc,)*3
    return e
def mat(name,col=(.8,.8,.8),rough=.5,metal=0,emit=None,es=0,trans=0,bump=0,bs=40,coat=0,var=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;p=N['Principled BSDF'];p.inputs['Base Color'].default_value=(*col,1);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
    p.inputs['Transmission Weight'].default_value=trans;p.inputs['Coat Weight'].default_value=coat;p.inputs['Coat Roughness'].default_value=.04
    if emit:p.inputs['Emission Color'].default_value=(*emit,1);p.inputs['Emission Strength'].default_value=es
    if bump or var:
        n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=bs;n.inputs['Detail'].default_value=8
        if bump:b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=bump;L.new(n.outputs[0],b.inputs['Height']);L.new(b.outputs[0],p.inputs['Normal'])
        if var:
            r=N.new('ShaderNodeMapRange');r.inputs[3].default_value=max(.02,rough-var);r.inputs[4].default_value=min(1,rough+var);L.new(n.outputs[0],r.inputs[0]);L.new(r.outputs[0],p.inputs['Roughness'])
    return m
def tex(name,diff,nor=None,rough=.8,rep=1,emit=0,arm=None):
    m=bpy.data.materials.new(name);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;p=N['Principled BSDF'];t=N.new('ShaderNodeTexCoord');q=N.new('ShaderNodeMapping');q.inputs['Scale'].default_value=(rep,)*3;L.new(t.outputs['UV'],q.inputs[0])
    i=N.new('ShaderNodeTexImage');i.image=bpy.data.images.load(diff);L.new(q.outputs[0],i.inputs[0]);L.new(i.outputs[0],p.inputs['Base Color']);p.inputs['Roughness'].default_value=rough
    if emit:L.new(i.outputs[0],p.inputs['Emission Color']);p.inputs['Emission Strength'].default_value=emit
    if nor:
        k=N.new('ShaderNodeTexImage');k.image=bpy.data.images.load(nor);k.image.colorspace_settings.name='Non-Color';L.new(q.outputs[0],k.inputs[0]);u=N.new('ShaderNodeNormalMap');L.new(k.outputs[0],u.inputs[1]);L.new(u.outputs[0],p.inputs['Normal'])
    return m
def ph(kind,n,rep=1):
    d=find(f'{n}/1k');f=lambda s:next((q for z in s.split('|') for q in glob.glob(f'{d}/*{z}*')),None);return tex(n,f('diff|_col|color'),f('nor_gl'),.85,rep)
def fin(o,m=None,smooth=True,bev=0,sub=0):
    if m:o.data.materials.clear();o.data.materials.append(m)
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3;b.limit_method='ANGLE'
    if sub:u=o.modifiers.new('s','SUBSURF');u.levels=u.render_levels=sub
    if smooth:
        for f in o.data.polygons:f.use_smooth=True
        if bev:o.modifiers.new('w','WEIGHTED_NORMAL')
    return o
def box(s,loc,m,rot=(0,0,0),bev=.01):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=[math.radians(a) for a in rot]);o=bpy.context.object;o.scale=s;bpy.ops.object.transform_apply(location=False,rotation=False);return fin(o,m,True,bev)
def cyl(a,b,r,m,r2=None,n=48,bev=0):
    a,b=Vector(a),Vector(b);d=b-a;bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=r,radius2=r if r2 is None else r2,depth=d.length,location=(a+b)/2);o=bpy.context.object;o.rotation_euler=d.to_track_quat('Z','Y').to_euler();return fin(o,m,True,bev or min(r*.12,.01))
def tor(R,r,loc,m,rot=(90,0,0),n=96,k=20,arc=None):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=n,minor_segments=k,location=loc,rotation=[math.radians(a) for a in rot]);return fin(bpy.context.object,m)
def tube(pts,r,m,res=12,cyc=False):
    c=bpy.data.curves.new('t','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=8;c.resolution_u=res;s=c.splines.new('NURBS');s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts):p.co=(*q,1)
    s.use_endpoint_u=True;s.order_u=min(4,len(pts));s.use_cyclic_u=cyc;c.use_fill_caps=True;o=bpy.data.objects.new('t',c);bpy.context.collection.objects.link(o);c.materials.append(m);return o
def lathe(P,m,loc=(0,0,0),n=96,ang=360,start=0,sub=0):
    import bmesh
    me=bpy.data.meshes.new('l');b=bmesh.new();vs=[b.verts.new((p[0],0,p[1])) for p in P];es=[b.edges.new((vs[i],vs[i+1])) for i in range(len(vs)-1)]
    bmesh.ops.rotate(b,verts=vs,cent=(0,0,0),matrix=__import__('mathutils').Matrix.Rotation(math.radians(start),3,'Z'))
    bmesh.ops.spin(b,geom=vs+es,cent=(0,0,0),axis=(0,0,1),angle=math.radians(ang),steps=n,use_duplicate=False)
    bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-5);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);o=bpy.data.objects.new('l',me);bpy.context.collection.objects.link(o);o.location=loc;fin(o,m)
    x=o.modifiers.new('e','EDGE_SPLIT');x.split_angle=math.radians(38);return o
def plane(sx,sy,loc,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_plane_add(size=1,location=loc,rotation=[math.radians(a) for a in rot]);o=bpy.context.object;o.scale=(sx,sy,1);o.data.materials.append(m);return o
def light(loc,to,pw,size=1,col=(1,1,1)):
    l=bpy.data.lights.new('a','AREA');l.energy=pw;l.size=size;l.color=col;o=bpy.data.objects.new('a',l);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();bpy.context.collection.objects.link(o);return o
def camera(loc,to,lens=50,f=None,focus=None):
    c=bpy.data.cameras.new('c');c.lens=lens;o=bpy.data.objects.new('c',c);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();bpy.context.collection.objects.link(o);bpy.context.scene.camera=o
    if f:c.dof.use_dof=True;c.dof.aperture_fstop=f;c.dof.focus_distance=(Vector(focus or to)-Vector(loc)).length
    return o
def render(name,w=1920,h=1080,depth=True,exp=0):
    s=bpy.context.scene;q=float(os.environ.get('Q','1'));s.render.resolution_x=int(w*q);s.render.resolution_y=int(h*q);s.render.image_settings.file_format='PNG';s.render.image_settings.color_depth='8';s.view_settings.exposure=exp;s.render.filepath=f'{A}out/{name}.png';t=time.time();bpy.ops.render.render(write_still=True)
    if depth:
        cam=s.camera;m=bpy.data.materials.new('D');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;N.clear();c=N.new('ShaderNodeCameraData');r=N.new('ShaderNodeMath');r.operation='DIVIDE';r.inputs[0].default_value=float(cam.get('near',.4));e=N.new('ShaderNodeEmission');o=N.new('ShaderNodeOutputMaterial');L.new(c.outputs[1],r.inputs[1]);L.new(r.outputs[0],e.inputs[0]);L.new(e.outputs[0],o.inputs[0])
        vl=bpy.context.view_layer;vl.material_override=m;w0=s.world;b=bpy.data.worlds.new('k');b.use_nodes=True;b.node_tree.nodes['Background'].inputs[0].default_value=(0,0,0,1);s.world=b;d0=cam.data.dof.use_dof;cam.data.dof.use_dof=False
        s.cycles.samples,sp=4,s.cycles.samples;s.cycles.use_denoising=False;s.view_settings.view_transform,vt='Raw',s.view_settings.view_transform;s.view_settings.look='None';s.view_settings.exposure=0;s.render.resolution_x=int(960*q);s.render.resolution_y=int(540*q);s.render.filepath=f'{A}out/{name}_d.png';bpy.ops.render.render(write_still=True)
    print('RENDERED',name,round(time.time()-t,1),flush=True)
