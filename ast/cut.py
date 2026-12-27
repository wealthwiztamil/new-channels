"""realistic cutaway engine; python3 cut.py <first> <last> [step] ; 96 frames = two crank turns"""
from lib import *
import numpy as np
NF=96;R_=.275;L_=.95
def appl(o):
    bpy.context.view_layer.objects.active=o;bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.ops.object.convert(target='MESH');return bpy.context.object
def cutb(o,c,keep=False):
    b=o.modifiers.new('x','BOOLEAN');b.object=c;b.operation='DIFFERENCE';b.solver='EXACT'
    try:b.material_mode='TRANSFER'
    except Exception:pass
    bpy.context.view_layer.objects.active=o;bpy.ops.object.modifier_apply(modifier='b' if 0 else b.name)
    if not keep:bpy.data.objects.remove(c)
def join(L):
    bpy.ops.object.select_all(action='DESELECT')
    for o in L:o.select_set(True)
    bpy.context.view_layer.objects.active=L[0];bpy.ops.object.join();return bpy.context.object
def fine(o,m=None,w=.006):
    b=o.modifiers.new('bv','BEVEL');b.width=w;b.segments=2;b.limit_method='ANGLE';b.angle_limit=math.radians(40);b.harden_normals=True
    for f in o.data.polygons:f.use_smooth=True
    e=o.modifiers.new('e','EDGE_SPLIT');e.split_angle=math.radians(38);return o
def build():
    M=dict(alu=mat('alu',(.60,.61,.63),.38,1,bump=.10,bs=90,var=.1),cast=mat('cast',(.36,.37,.39),.6,1,bump=.3,bs=130,var=.12),red=mat('red',(.20,.006,.006),.5,coat=.15),steel=mat('steel',(.72,.73,.75),.18,1,var=.06,bs=60),dark=mat('dark',(.10,.10,.11),.35,1,var=.1),chrome=mat('chrome',(.86,.87,.89),.06,1),bore=mat('bore',(.5,.5,.52),.22,1,var=.05,bs=80),cer=mat('cer',(.88,.87,.83),.15,coat=.6),brass=mat('brass',(.75,.5,.2),.25,1),hot=mat('hot',(.42,.29,.2),.18,1,var=.08),oil=mat('oil',(.35,.17,.02),.05,trans=.7),blk=mat('blk',(.015,.015,.017),.45))
    def front(o):c=box((4,2,5),(0,-1.0,1.2),M['red'],bev=0);c.data.materials[0]=M['red'];[c.modifiers.remove(m) for m in list(c.modifiers)];cutb(o,c);return fine(o)
    def raw(o):
        for m in list(o.modifiers):o.modifiers.remove(m)
        return o
    def C(a,b,r,m,n=96):return raw(cyl(a,b,r,m,n=n))
    def B(s,l,m):return raw(box(s,l,m,bev=0))
    # cylinder with cooling fins
    body=C((0,0,.612),(0,0,1.455),.385,M['cast']);cutb(body,C((0,0,.4),(0,0,1.6),.302,M['bore']));front(body)
    for k in range(9):
        z=.72+k*.082;f=raw(box((1.22,1.12,.022),(0,0,z),M['alu'],bev=0));v=f.modifiers.new('r','BEVEL');v.width=.12;v.segments=6;v.affect='EDGES';v.limit_method='ANGLE';f.scale=(1,1,1);f.modifiers.remove(v);cutb(f,C((0,0,z-.1),(0,0,z+.1),.386,M['alu']));front(f)
    lin=C((0,0,.612),(0,0,1.458),.318,M['steel']);cutb(lin,C((0,0,.4),(0,0,1.6),.3005,M['bore']));front(lin)
    # head
    h=B((1.16,1.0,.40),(0,0,1.665),M['alu']);cutb(h,C((0,0,1.40),(0,0,1.515),.295,M['dark']))
    for s in(-1,1):
        t=appl(tube([(s*.155,0,1.50),(s*.155,0,1.58),(s*.19,0,1.67),(s*.34,0,1.715),(s*.7,0,1.72)],.088,M['dark']));t.data.materials.clear();t.data.materials.append(M['dark']);cutb(h,t);cutb(h,C((s*.155,0,1.5),(s*.155,0,1.9),.026,M['brass']));cutb(h,C((s*.155,0,1.805),(s*.155,0,1.9),.083,M['alu']))
    cutb(h,C((0,0,1.45),(0,0,1.9),.045,M['dark']));front(h)
    for k in range(3):
        z=1.54+k*.11;f=B((1.30,1.12,.02),(0,0,z),M['alu']);cutb(f,B((1.15,.99,.1),(0,0,z),M['alu']));front(f)
    cv=B((1.0,.86,.66),(0,0,2.19),M['alu']);cutb(cv,B((.90,.76,.62),(0,0,2.15),M['cast']));cutb(cv,C((0,0,2.3),(0,0,2.7),.075,M['alu']));front(cv)
    # crankcase
    cc=C((0,-.5,0),(0,.42,0),.60,M['cast'],128);nk=B((1.0,.84,.3),(0,0,.46),M['cast']);cutb(cc,C((0,-.6,0),(0,.32,0),.50,M['dark'],128));cutb(nk,C((0,0,.2),(0,0,.8),.33,M['dark']));cutb(nk,C((0,-.6,0),(0,.32,0),.50,M['dark'],128));cutb(nk,C((0,-.6,0),(0,.5,0),.601,M['cast'],128));front(cc);front(nk)
    ol=C((0,-.004,0),(0,.31,0),.495,M['oil'],128);cutb(ol,B((2,2,2),(0,0,.64),M['oil']))
    for s in(-1,1):
        for y in(.25,):
            cyl((s*.50,y-.33,1.86),(s*.50,y-.33,1.90),.032,M['chrome'],n=6)
    # pipes
    tube([(-.58,.0,1.72),(-.80,.0,1.73),(-1.05,0,1.80),(-1.5,0,1.86)],.112,M['alu']);cyl((-.585,0,1.72),(-.63,0,1.72),.16,M['alu']);cyl((-.85,0,1.742),(-1.0,0,1.785),.135,M['blk'])
    tube([(.58,0,1.72),(.80,0,1.73),(1.0,0,1.62),(1.08,0,1.35),(1.10,0,.5),(1.10,0,-1)],.112,M['hot']);cyl((.585,0,1.72),(.63,0,1.72),.165,M['chrome'])
    # plug
    cyl((0,0,1.50),(0,0,1.74),.043,M['steel']);cyl((0,0,1.86),(0,0,1.96),.074,M['steel'],n=6);cyl((0,0,1.95),(0,0,2.40),.045,M['cer'],.036);cyl((0,0,2.40),(0,0,2.47),.024,M['brass']);cyl((0,0,2.44),(0,0,2.72),.062,M['blk'],.05);cyl((0,0,1.462),(0,0,1.5),.010,M['cer'],n=16,bev=.001);tube([(.034,0,1.50),(.034,0,1.462),(.022,0,1.444),(-.01,0,1.444)],.008,M['steel'])
    tube([(0,0,2.70),(0,.02,2.85),(-.2,.2,3.0),(-.6,.5,3.05)],.03,M['blk'])
    # moving parts
    P=[(0,.20),(.262,.20),(.272,.192)]
    for z in(.165,.128,.09):P+=[(.292,z+.012),(.292,z+.011),(.278,z+.010),(.278,z-.010),(.292,z-.011)]
    P=[(0,.20),(.280,.20),(.292,.190),(.292,.168),(.276,.167),(.276,.147),(.292,.146),(.292,.128),(.276,.127),(.276,.107),(.292,.106),(.292,.088),(.276,.087),(.276,.062),(.292,.061),(.292,-.20),(.265,-.20),(.265,.05),(0,.05)]
    pis=lathe(P,M['alu'],n=128);pin=E('pin',(0,0,0))
    rings=[tor(.279,.0115,(0,0,z),M['dark'],(0,0,0),128,10) for z in(.157,.117,.075)]
    w=raw(box((.40,.6,.30),(0,-.30,-.12),M['alu'],bev=0));cutb(pis,w)      # open skirt so that the rod shows
    gp=cyl((0,-.10,0),(0,.24,0),.062,M['steel'])
    for o in[pis,gp]+rings:o.parent=pin
    rod=E('rod',(0,0,0));a=[]
    for z,r,q in((0,.095,.058),(-L_,.15,.10)):
        c=C((0,-.075,z),(0,.045,z),r,M['steel']);cutb(c,C((0,-.2,z),(0,.2,z),q*1.02,M['brass']));fine(c,w=.008);a.append(c)
    s1=box((.115,.05,L_-.20),(0,-.015,-.46),M['steel'],bev=.012);s2=[box((.024,.11,L_-.21),(x,-.015,-.46),M['steel'],(0,x*-60,0),.008) for x in(-.05,.05)]
    for s in(-1,1):a.append(cyl((s*.145,-.015,-L_-.12),(s*.145,-.015,-L_+.10),.022,M['dark'],n=20))
    for o in a+[s1]+s2:o.parent=rod
    cr=E('crank',(0,0,0));import bmesh
    me=bpy.data.meshes.new('web');b=bmesh.new();V=[]
    for i in range(49):
        t=math.radians(200+140*i/48);V.append((.44*math.cos(t),.44*math.sin(t)))
    V+=[(.17,.12),(.15,.33)]+[(.15*math.cos(t),.275+.15*math.sin(t)) for t in np.linspace(.35,math.pi-.35,14)]+[(-.15,.33),(-.17,.12)]
    f=b.faces.new([b.verts.new((x,.075,z)) for x,z in V]);q=bmesh.ops.extrude_face_region(b,geom=[f]);bmesh.ops.translate(b,verts=[v for v in q['geom'] if isinstance(v,bmesh.types.BMVert)],vec=(0,.13,0));bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);web=bpy.data.objects.new('web',me);bpy.context.collection.objects.link(web);web.data.materials.append(M['steel']);fine(web,w=.014)
    K=[web,cyl((0,-.10,R_),(0,.10,R_),.10,M['chrome']),cyl((0,.05,0),(0,.45,0),.12,M['steel']),cyl((0,-.112,R_),(0,-.10,R_),.05,M['dark'],n=6)]
    for o in K:o.parent=cr
    va=[];sp=[];cams=[]
    for s in(-1,1):
        e=E('v',(s*.155,0,0));o=[lathe([(0,1.488),(.108,1.488),(.112,1.496),(.10,1.512),(.05,1.532),(.020,1.575),(.020,2.03),(0,2.03)],M['steel' if s<0 else 'hot'],n=64),cyl((0,0,1.985),(0,0,2.012),.082,M['steel']),cyl((0,0,2.012),(0,0,2.055),.06,M['chrome'])]
        for q in o:q.parent=e
        va.append(e);H=[(.066*math.cos(i/10*math.pi*2*1.0),.066*math.sin(i/10*math.pi*2),i/70) for i in range(71)];h=tube(H,.0105,M['chrome'],4);h.data.splines[0].order_u=4;sp.append(h);h.location=(s*.155,0,1.812)
        c=E('cam',(s*.155,0,2.155));cyl_=lambda p,q,r,m:cyl(p,q,r,m)
        me=bpy.data.meshes.new('lobe');b=bmesh.new();V=[]
        for i in range(72):
            t=i/72*2*math.pi;u=abs((t+math.pi)%(2*math.pi)-math.pi);r=.095+(.10*(.5+.5*math.cos(u/math.radians(62)*math.pi)) if u<math.radians(62) else 0);V.append((r*math.sin(t),-r*math.cos(t)))
        f=b.faces.new([b.verts.new((x,-.05,z)) for x,z in V]);q=bmesh.ops.extrude_face_region(b,geom=[f]);bmesh.ops.translate(b,verts=[v for v in q['geom'] if isinstance(v,bmesh.types.BMVert)],vec=(0,.10,0));bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);lb=bpy.data.objects.new('lobe',me);bpy.context.collection.objects.link(lb);lb.data.materials.append(M['steel']);fine(lb,w=.008)
        for q in(lb,cyl((0,-.07,0),(0,.42,0),.055,M['dark']),cyl((0,-.078,0),(0,-.07,0),.03,M['chrome'],n=6)):q.parent=c
        cams.append(c)
    # mixture droplets, smoke and fire
    def soft(c,es,k,pw):
        m=bpy.data.materials.new('soft');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;N.clear();o=N.new('ShaderNodeOutputMaterial');x=N.new('ShaderNodeMixShader');t=N.new('ShaderNodeBsdfTransparent');w=N.new('ShaderNodeLayerWeight');w.inputs[0].default_value=.5;q=N.new('ShaderNodeMath');q.operation='SUBTRACT';q.inputs[0].default_value=1;p=N.new('ShaderNodeMath');p.operation='POWER';p.inputs[1].default_value=pw;u=N.new('ShaderNodeMath');u.operation='MULTIPLY';u.inputs[1].default_value=k;e=N.new('ShaderNodeEmission');e.inputs[0].default_value=(*c,1);e.inputs[1].default_value=es
        L.new(w.outputs['Facing'],q.inputs[1]);L.new(q.outputs[0],p.inputs[0]);L.new(p.outputs[0],u.inputs[0]);L.new(u.outputs[0],x.inputs[0]);L.new(t.outputs[0],x.inputs[1]);L.new(e.outputs[0],x.inputs[2]);L.new(x.outputs[0],o.inputs[0]);return m
    dm=[soft((.35,.68,1),1.1,.75,2.2),soft((1,.28,.02),3,.7,2),soft((.16,.15,.145),1,.42,1.5)];rs=np.random.RandomState(4);D=[]
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1);base=bpy.context.object;base.location=(0,5,-9)
    for f in base.data.polygons:f.use_smooth=True
    for i in range(170):
        o=base.copy();o.data=base.data.copy();o.data.materials.clear();o.data.materials.append(dm[0]);bpy.context.collection.objects.link(o);D.append((o,rs.rand(6)))
    fl=bpy.data.materials.new('fire');fl.use_nodes=True;N=fl.node_tree.nodes;L=fl.node_tree.links;N.clear();o=N.new('ShaderNodeOutputMaterial');e=N.new('ShaderNodeEmission');t=N.new('ShaderNodeBsdfTransparent');x=N.new('ShaderNodeMixShader');n=N.new('ShaderNodeTexNoise');n.noise_dimensions='4D';n.inputs['Scale'].default_value=6;n.inputs['Detail'].default_value=6;n.inputs['Distortion'].default_value=1.2;r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.34;r.color_ramp.elements[0].color=(.75,.03,.0,1);r.color_ramp.elements[1].position=.66;r.color_ramp.elements[1].color=(1,.40,.03,1);g=N.new('ShaderNodeMapRange');g.inputs[1].default_value=.30;g.inputs[2].default_value=.55
    L.new(n.outputs[0],r.inputs[0]);L.new(r.outputs[0],e.inputs[0]);L.new(n.outputs[0],g.inputs[0]);L.new(g.outputs[0],x.inputs[0]);L.new(t.outputs[0],x.inputs[1]);L.new(e.outputs[0],x.inputs[2]);L.new(x.outputs[0],o.inputs[0])
    fire=[cyl((0,0,0),(0,0,1),rr_,fl,n=64,bev=.0001) for rr_ in(.285,.22,.15)]
    fp=bpy.data.lights.new('f','POINT');fp.color=(1,.42,.10);fp.shadow_soft_size=.08;fo=bpy.data.objects.new('f',fp);bpy.context.collection.objects.link(fo)
    return dict(pin=pin,rod=rod,cr=cr,va=va,sp=sp,cams=cams,D=D,dm=dm,fire=fire,fn=n,fe=e,fg=g,fp=fp,fo=fo)
def E(n,loc):o=bpy.data.objects.new(n,None);bpy.context.collection.objects.link(o);o.location=loc;return o
def pose(G,f):
    A_=f/NF*720;th=math.radians(A_);s=math.sin(th);zp=R_*math.cos(th)+math.sqrt(L_**2-(R_*s)**2);G['pin'].location=(0,0,zp);G['rod'].location=(0,0,zp);xp=R_*s;zc=R_*math.cos(th);G['rod'].rotation_euler=(0,math.atan2(-xp,zp-zc),0);G['cr'].rotation_euler=(0,th,0);top=zp+.20;roof=1.512
    for i,c0 in enumerate((95,625)):
        d=(A_-c0+360)%720-360;l=.10*(.5+.5*math.cos(d/124*math.pi)) if abs(d)<124 else 0;G['va'][i].location[2]=-l;G['sp'][i].scale=(1,1,(.172-l)/1.0 if 0 else (.172-l));G['cams'][i].rotation_euler=(0,-math.radians(d/2),0)
    for o,r in G['D']:
        o.hide_render=False;rad=.26*math.sqrt(r[0]);an=r[1]*6.283;x,y=rad*math.cos(an),abs(rad*math.sin(an))*.9+.0;h=top+.02+(roof-top-.03)*r[2];z=h;sc=.013+.012*r[3];mt=0;w=.02*math.sin(th*3+r[4]*6)
        def port(u,sd):   # along a port: 0 outside, 1 at the valve
            P=[(sd*1.0,1.77 if sd<0 else 1.62),(sd*.7,1.725),(sd*.34,1.715),(sd*.19,1.66),(sd*.155,1.56),(sd*(.155+.10*(r[0]-.5)),1.47)];k=min(4.999,max(0,u*5));j=int(k);a,b=P[j],P[j+1];q=k-j;return a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q
        if A_<190:
            u=(A_/150)-r[5]*.95
            if u<0:o.hide_render=True
            elif u<.5:px,pz=port(u/.5,-1);x,y,z=px,.02+.09*r[1],pz+.05*(r[2]-.5)*2
            else:q=min(1,(u-.5)/.45);px,pz=port(1,-1);x,y,z=px+(x-px)*q,.04+(y-.04)*q,min(pz,pz+(h-pz)*q)
        elif A_<362:x+=w
        elif A_<540:mt=1;sc*=.9;o.hide_render=bool(A_>470 or r[4]<.35)
        else:
            mt=2;u=(A_-540)/165-r[5]*.85;sc*=4.2
            if u<0:x+=w
            elif u<1:
                if u<.35:q=u/.35;px,pz=port(1,1);x,y,z=x+(px-x)*q,y+(.04-y)*q,h+(pz-h)*q
                else:px,pz=port(1-(u-.35)/.65,1);x,y,z=px,.02+.09*r[1],pz+.05*(r[2]-.5)*2
                z=max(z,top+.02) if abs(x)<.28 else z
            else:o.hide_render=True
        o.location=(x,y+.015,z);o.scale=(sc,)*3;o.data.materials[0]=G['dm'][mt]
    p=(A_-356)/184;on=0<p<1;e=0
    if on:e=min(1,p/.04)*math.exp(-p*2.1)*(1-p)**.5
    for i,c in enumerate(G['fire']):
        c.hide_render=not on or p>.93;gr=min(1,.25+p*7);c.location=(0,0,roof-.03-(roof-top-.01)*(min(1,p*9+.2)));c.scale=(gr,gr,max(.01,(roof-top-.02)*min(1,p*9+.2)));
    G['fn'].inputs['W'].default_value=f*.17;G['fe'].inputs[1].default_value=.3+3.4*e;G['fg'].inputs[1].default_value=.28+.25*p if on else .3;G['fg'].inputs[2].default_value=.52+.3*p if on else .5
    G['fp'].energy=26*e;G['fo'].location=(0,-.05,(roof+top)/2);G['fo'].hide_render=not on
if __name__=='__main__':
    a,b=int(sys.argv[1]),int(sys.argv[2]);st=int(sys.argv[3]) if len(sys.argv)>3 else 1;out=os.environ.get('OUT','eng');os.makedirs(A+'out/'+out,exist_ok=True)
    s=reset();G=build();world('autoshop_01',150,.75);bk=mat('std',(.02,.02,.022),.4,.2);box((.62,.5,.10),(0,0,-.66),bk,bev=.02);box((.16,.30,1.2),(-.0,.02,-1.25),bk,bev=.02)
    light((-2.6,-3.6,4.2),(0,0,1.1),330,1.6,(1,.95,.88));light((3.0,-2.6,1.6),(0,0,1.0),150,1.2,(.72,.85,1));light((0,-4,.6),(0,0,.8),60,2)
    cam=camera((.95,-6.3,1.75),(.62,0,1.0),36,1.6,(0,-.05,1.2));s.render.use_persistent_data=True;q=float(os.environ.get('Q','.6667'));s.render.resolution_x=int(1920*q);s.render.resolution_y=int(1080*q);s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.film_transparent=True;s.render.use_border=True;s.render.use_crop_to_border=True;s.render.border_min_x,s.render.border_max_x,s.render.border_min_y,s.render.border_max_y=.14,.62,0,1;cam.data.dof.use_dof=False;s.view_settings.exposure=.1
    from bpy_extras.object_utils import world_to_camera_view as wc
    import json
    bpy.context.view_layer.update();pose(G,int(os.environ.get('LF','12')));bpy.context.view_layer.update();pz=G['pin'].location[2]
    W=dict(piston=(.1,-.29,pz+.0),cyl=(-.35,0,1.0),rod=(0,-.03,pz-.45),crank=(0,.07,0),intake=(-.155,0,1.62),exhaust=(.155,0,1.62),plug=(0,-.04,2.2),cam=(-.155,-.05,2.25),spring=(.155,-.06,1.9),inp=(-.9,-.1,1.76),exp=(1.1,-.1,1.1),fins=(.55,0,1.0),spark=(0,0,1.45))
    json.dump({k:[round(1920*c.x),round(1080*(1-c.y))] for k,v in W.items() for c in[wc(s,cam,Vector(v))]},open(A+'out/cut.json','w'))
    for f in range(a,b,st):
        p=f'{A}out/{out}/{f:03d}.png'
        if os.path.exists(p) and not os.environ.get('FORCE'):continue
        t=time.time();pose(G,f);s.render.filepath=p;bpy.ops.render.render(write_still=True);print('F',f,round(time.time()-t,1),flush=True)
