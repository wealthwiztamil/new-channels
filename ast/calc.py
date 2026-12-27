from lib import *
import json
KP=json.load(open('/home/claude/v3/kal/pts.json'));KEYN=['-','C','±','%','÷','7','8','9','×','4','5','6','−','1','2','3','+','0','00','.','=']
s=reset();U=lambda x,y,z=0:Vector((x/100,-y/100,z))

plane(26,26,(9.6,-5.4,0),ph('w','dark_wooden_planks',2.0))
body=mat('body',(.022,.023,.026),.42,bump=.06,bs=140);alu=mat('alu',(.62,.63,.65),.30,1,var=.08,bs=70);km=[mat('k1',(.70,.70,.68),.42,bump=.02,bs=200),mat('k2',(.055,.058,.065),.40),mat('k3',(.62,.20,.015),.40),mat('k4',(.45,.018,.012),.40)]
ink=mat('ink',(.02,.02,.022),.5);wht=mat('wh',(.92,.92,.90),.5)
def rb(x0,y0,x1,y1,z0,z1,m,r,top=.03):
    bpy.ops.mesh.primitive_cube_add(size=1,location=((x0+x1)/200,-(y0+y1)/200,(z0+z1)/2));o=bpy.context.object;o.scale=((x1-x0)/100,(y1-y0)/100,z1-z0);bpy.ops.object.transform_apply(location=False,rotation=False)
    import bmesh
    b=bmesh.new();b.from_mesh(o.data);v=[e for e in b.edges if abs((e.verts[0].co-e.verts[1].co).z)>1e-4];bmesh.ops.bevel(b,geom=v,offset=r,segments=10,affect='EDGES',profile=.5);b.to_mesh(o.data);b.free();return fin(o,m,True,top)
rb(40,45,612,1000,.02,.62,body,.34,.07);rb(62,66,590,300,.60,.66,alu,.16,.02);rb(84,128,570,284,.64,.675,body,.07,.012)
lcd=mat('lcd',(.40,.46,.36),.35);rb(94,136,560,276,.66,.682,lcd,.03,.004)
sol=mat('sol',(.05,.012,.012),.12,coat=.6)
for i in range(4):rb(392+i*44,80,433+i*44,114,.64,.675,sol,.01,.004)
f=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf')
def text(t,x,y,z,size,m,par=None):
    c=bpy.data.curves.new('t','FONT');c.body=t;c.font=f;c.size=size;c.align_x='CENTER';c.align_y='CENTER';c.extrude=.002;o=bpy.data.objects.new('t',c);o.location=U(x,y,z);bpy.context.collection.objects.link(o);c.materials.append(m);return o
text('GTC-120',160,98,.664,.20,ink)
K={}
for k in KEYN[1:]:
    x,y=KP[k];op=k in'÷×−+';m=km[3] if k=='C' else km[2] if k=='=' else km[1] if op or k in'±%' else km[0]
    rb(x-57,y-52,x+57,y+52,.56,.625,ink,.13,.004);o=rb(x-51,y-46,x+51,y+46,.55,.86,m,.13,.055);l=text(k,x,y+(2 if k!='.' else -8),.862,.50 if len(k)<2 else .40,ink if m==km[0] else wht);K[k]=[o,l]
# note pad, wire and pen
L,T=KP['padL'];pap=mat('pap',(.86,.855,.83),.9,bump=.05,bs=60);bl=mat('ln',(.30,.44,.66),.9)
for i in range(5):o=rb(L-6+i*2,T-18+i,2060,985-i*2,.0+i*.045,.045+i*.045,pap,.04,.006)
wire=mat('wire',(.75,.75,.77),.2,1)
for i in range(17):
    x=L+50+i*62;c=cyl(U(x,T+14,.226),U(x,T+14,.232),.07,ink,n=24,bev=.0001);tube([U(x-6,T+14,.18),U(x-6,T+14,.44),U(x-3,T-16,.52),U(x+2,T-46,.36),U(x+4,T-46,.05)],.022,wire,8)
pen=mat('pen',(.012,.03,.12),.22,coat=.6);a,b=U(1640,1130,.36),U(1865,820,.36);d=(b-a).normalized()
cyl(a,b,.13,pen,n=48);cyl(b,b+d*.10,.132,alu,n=48);cyl(b+d*.10,b+d*.55,.12,alu,.045,n=48);cyl(b+d*.55,b+d*.66,.03,wire,.018,n=24)
w=bpy.data.worlds.new('w');world('autoshop_01',40,.45)
light((-2,4,9),(8,-5,0),1500,2.4,(1,.90,.76));light((20,-3,8),(8,-5,0),420,4,(.80,.88,1))
c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=19.2;o=bpy.data.objects.new('c',c);o.location=(9.6,-5.4,20);bpy.context.collection.objects.link(o);s.camera=o
s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.image_settings.file_format='PNG';s.render.use_persistent_data=True;s.view_settings.exposure=float(os.environ.get('EX','0'));os.makedirs(A+'out/kal',exist_ok=True)
q=float(os.environ.get('Q','1'));s.render.resolution_percentage=int(100*q);todo=KEYN if len(sys.argv)<2 else sys.argv[1:]
for k in todo:
    i=KEYN.index(k);n=f'{A}out/kal/k{i:02d}.png'
    for o in K.get(k,[]):o.location.z-=.14
    if i:x,y=KP[k];s.render.use_border=True;s.render.use_crop_to_border=False;s.render.border_min_x,s.render.border_max_x=(x-75)/1920,(x+75)/1920;s.render.border_min_y,s.render.border_max_y=1-(y+75)/1080,1-(y-75)/1080;s.render.film_transparent=False
    s.render.filepath=n;t=time.time();bpy.ops.render.render(write_still=True);print('K',k,round(time.time()-t,1),flush=True)
    for o in K.get(k,[]):o.location.z+=.14
