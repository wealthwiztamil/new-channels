"""sputnik.py <out> <first> <last> [step] [width] [samples]: Zero Light sample, space journey part 1, 16:9. Earth pictures: NASA Blue Marble / night lights (public domain)."""
import sys,os,json,math;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from b3 import *;import b3
HERE=os.path.dirname(os.path.abspath(__file__));D=json.load(open(HERE+'/sputnik-dur.json'));ST=[sum(D[:i]) for i in range(len(D)+1)];FPS=24;G={}
def emat(n,c,s,al=1):
    m=bpy.data.materials.new(n);t=m.node_tree;e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=hexc(c);e.inputs[1].default_value=s;out=t.nodes['Material Output']
    tr=t.nodes.new('ShaderNodeBsdfTransparent');mx=t.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=al;t.links.new(tr.outputs[0],mx.inputs[1]);t.links.new(e.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],out.inputs[0]);m['e']=1;return m,e.inputs[1],mx.inputs[0]
def sphere(r,n=96):
    b=B();m=n//2;b.loft([[(r*math.sin(p)*math.cos(t/n*6.28319),r*math.sin(p)*math.sin(t/n*6.28319),-r*math.cos(p)) for t in range(n)] for p in[max(.004,min(3.1376,i/m*3.14159)) for i in range(m+1)]]);return b.mesh(True)
def build(w,samples):
    s=start(w,w*9//16,samples,haze='#000000');s.world.node_tree.nodes.clear();N=s.world.node_tree.nodes;L=s.world.node_tree.links.new;bg=N.new('ShaderNodeBackground');wo=N.new('ShaderNodeOutputWorld');tc=N.new('ShaderNodeTexCoord');vo=N.new('ShaderNodeTexVoronoi');vo.inputs['Scale'].default_value=170;L(tc.outputs['Generated'],vo.inputs['Vector']);mr=N.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=.09;mr.inputs['From Max'].default_value=.02;mr.inputs['To Max'].default_value=1;L(vo.outputs['Distance'],mr.inputs['Value']);nz=N.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=30;L(tc.outputs['Generated'],nz.inputs['Vector']);pw=N.new('ShaderNodeMath');pw.operation='POWER';pw.inputs[1].default_value=7;L(nz.outputs[0],pw.inputs[0]);mu=N.new('ShaderNodeMath');mu.operation='MULTIPLY';L(mr.outputs[0],mu.inputs[0]);L(pw.outputs[0],mu.inputs[1]);m2=N.new('ShaderNodeMath');m2.operation='MULTIPLY_ADD';m2.inputs[1].default_value=90;m2.inputs[2].default_value=.0012;L(mu.outputs[0],m2.inputs[0]);bg.inputs[0].default_value=(.75,.9,1,1);L(m2.outputs[0],bg.inputs[1]);lp=N.new('ShaderNodeLightPath');b2=N.new('ShaderNodeBackground');b2.inputs[0].default_value=(.45,.62,.8,1);b2.inputs[1].default_value=.16;mx=N.new('ShaderNodeMixShader');L(lp.outputs['Is Glossy Ray'],mx.inputs[0]);L(bg.outputs[0],mx.inputs[1]);L(b2.outputs[0],mx.inputs[2]);L(mx.outputs[0],wo.inputs[0])
    sun=next(o for o in s.objects if o.type=='LIGHT');G['sun']=sun;sun.data.energy=4;sun.data.color=(1,.93,.84);s.view_settings.exposure=0;s.camera.data.clip_end=9000
    R0=600;G['R0']=R0
    def tex(n,L,b,g):
        sp=n.new('ShaderNodeTexCoord');im=n.new('ShaderNodeTexImage');im.image=bpy.data.images.load(HERE+'/tex/earth.jpg');im.projection='SPHERE';im2=n.new('ShaderNodeTexImage');im2.image=bpy.data.images.load(HERE+'/tex/night.jpg');im2.projection='SPHERE'
        for i in(im,im2):L(sp.outputs['Object'],i.inputs[0])
        L(im.outputs[0],b.inputs['Base Color']);G['sdir']=n.new('ShaderNodeVectorMath');G['sdir'].operation='DOT_PRODUCT';L(g.outputs['Normal'],G['sdir'].inputs[0]);mr=n.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=.06;mr.inputs['From Max'].default_value=-.14;L(G['sdir'].outputs['Value'],mr.inputs['Value']);mm=n.new('ShaderNodeMix');mm.data_type='RGBA';L(mr.outputs[0],mm.inputs[0]);mm.inputs[6].default_value=(0,0,0,1);sb=n.new('ShaderNodeMix');sb.data_type='RGBA';sb.blend_type='SUBTRACT';sb.clamp_result=True;sb.inputs[0].default_value=1;sb.inputs[7].default_value=(.03,.045,.085,1);L(im2.outputs[0],sb.inputs[6]);L(sb.outputs[2],mm.inputs[7]);L(mm.outputs[2],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=5
    em=mat('earth_',col='#ffffff',rough=.55,bump=0,haze=0,build=tex);E=obj('E',sphere(R0,160),em);G['E']=E
    def cl_(n,L,b,g):
        tc=n.new('ShaderNodeTexCoord');a=n.new('ShaderNodeTexNoise');a.inputs['Scale'].default_value=.019;a.inputs['Detail'].default_value=15;a.inputs['Roughness'].default_value=.62;a.inputs['Distortion'].default_value=.25;L(tc.outputs['Object'],a.inputs['Vector']);r=n.new('ShaderNodeMapRange');r.inputs['From Min'].default_value=.53;r.inputs['From Max'].default_value=.8;r.inputs['To Max'].default_value=.92;L(a.outputs[0],r.inputs['Value']);L(r.outputs[0],b.inputs['Alpha'])
    obj('cl',sphere(R0*1.004,128),mat('clouds','#ffffff',1,bump=0,var=0,haze=0,build=cl_),par=E)
    at=bpy.data.materials.new('atm');n=at.node_tree.nodes;n.clear();L=at.node_tree.links.new;lw=n.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5;em_=n.new('ShaderNodeEmission');em_.inputs[0].default_value=hexc('#4aa8ff');tr=n.new('ShaderNodeBsdfTransparent');ad=n.new('ShaderNodeAddShader');ou=n.new('ShaderNodeOutputMaterial');ge=n.new('ShaderNodeNewGeometry');dt=n.new('ShaderNodeVectorMath');dt.operation='DOT_PRODUCT';L(ge.outputs['Normal'],dt.inputs[0]);G['sdir2']=dt;cr=n.new('ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].position=.52;e[0].color=(0,0,0,1);e[1].position=.985;e[1].color=(0,0,0,1);x=e.new(.86);x.color=(.9,.9,.9,1);L(lw.outputs['Facing'],cr.inputs[0]);mr=n.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=-.25;mr.inputs['From Max'].default_value=.35;L(dt.outputs['Value'],mr.inputs['Value']);mm=n.new('ShaderNodeMath');mm.operation='MULTIPLY';L(cr.outputs[0],mm.inputs[0]);L(mr.outputs[0],mm.inputs[1]);m3=n.new('ShaderNodeMath');m3.operation='MULTIPLY';m3.inputs[1].default_value=.85;L(mm.outputs[0],m3.inputs[0]);L(m3.outputs[0],em_.inputs[1]);L(em_.outputs[0],ad.inputs[0]);L(tr.outputs[0],ad.inputs[1]);L(ad.outputs[0],ou.inputs[0]);obj('at',sphere(R0*1.0105,160),at,par=E)
    # Sputnik: polished ball 58 cm, four rods
    S=empty();G['S']=S;al=mat('alu','#dfe3e8',.24,.92,var=.05,scale=6,bump=.015,bs=30,haze=0);obj('ball',sphere(.29,64),al,par=S);b=B();b.loft([[(.296*math.cos(a)*c,z,.296*math.sin(a)*c) for a in[k/64*6.28319 for k in range(64)]] for z,c in((-.012,.99),(-.012,1.03),(.012,1.03),(.012,.99))],False);[b.rod((.301*math.cos(a),-.014,.301*math.sin(a)),(.301*math.cos(a),.014,.301*math.sin(a)),.006,6) for a in[k/36*6.283 for k in range(36)]];obj('ring',b.mesh(True),mat('alu2','#9aa0a8',.3,1,bump=0,haze=0),par=S)
    b=B()
    for l,a in((2.4,.6),(2.4,-.6),(2.9,.6),(2.9,-.6)):pass
    for k,(l,sx,sz) in enumerate(((2.4,1,1),(2.4,-1,1),(2.9,1,-1),(2.9,-1,-1))):
        u=V((sx*.42,1,sz*.42)).normalized();p=V((sx*.1,.24,sz*.1));b.rod(p,p+u*.12,.03,14,.018);b.rod(p+u*.1,p+u*l,.011,10,.006)
    obj('rods',b.mesh(True),al,par=S);lm,G['lamp'],_=emat('lamp','#ffd9a0',0);G['glow']=obj('gl',sphere(.02,16),lm,(0,-.3,0),par=S)
    G['rings']=[]
    for i in range(4):
        m,en,a=emat(f'rg{i}','#7fd8ff',2,.5);b=B();b.loft([[(r*math.cos(t),y,r*math.sin(t)) for t in[k/96*6.28319 for k in range(96)]] for r,y in((1,0),(1.02,0))],False);G['rings'].append((obj('rg',b.mesh(),m),en,a))
    m,en,a=emat('orbit','#ffb85c',5);b=B();r=R0*1.13;P=[V((r*math.cos(t),r*math.sin(t)*.42,r*math.sin(t)*.907)) for t in[k/200*6.28319 for k in range(201)]];[b.rod(P[i],P[i+1],1.3,6) for i in range(200)];G['orbit']=obj('ob',b.mesh(),m);m,_,_=emat('dot','#ffffff',30);G['dot']=obj('dot',sphere(9,20),m)
    # rocket R-7 on its stand at night
    RK=empty((0,3000,0));G['RK']=RK;wh=mat('rk','#8f968c',.5,.2,var=.12,scale=.6,bump=.05,haze=0);gy=mat('rk2','#4b4f4c',.5,.5,haze=0);b=B();b.loft([sq(0,0,z,r,r,2,36) for z,r in((0,1.03),(19,1.03),(19.2,1.3),(20,1.47),(26,1.35),(26.2,1.2),(28,1.1),(29.2,.55),(30,.05))]);obj('core',b.mesh(True),wh,par=RK)
    for k in range(4):
        a=k*1.5708+.785;b=B();b.loft([[(math.cos(a)*(1.03+r*1.0)+x,math.sin(a)*(1.03+r*1.0)+y,z) for x,y,_ in sq(0,0,0,r,r,2,28)] for z,r in((0,1.34),(1.5,1.34),(12,.9),(19.4,.12))]);obj('bst',b.mesh(True),gy if k%2 else wh,par=RK);b=B();[b.rod((math.cos(a)*2.3+dx,math.sin(a)*2.3+dy,0),(math.cos(a)*2.3+dx,math.sin(a)*2.3+dy,-.9),.25,14,.42) for dx in(-.5,.5) for dy in(-.5,.5)];obj('noz',b.mesh(True),mat('noz','#2b2420',.5,.8,haze=0),par=RK)
    FR=[];G['FR']=FR;st=mat('frame','#5c2f22',.6,.5,haze=0);b=B()
    for k in range(4):
        a=k*1.5708;c,q=math.cos(a),math.sin(a)
        for e in(-.7,.7):b.rod((c*8-q*e,3000+q*8+c*e,-2),(c*3-q*e,3000+q*3+c*e,17),.16,8)
        for i in range(9):u=i/9;x=mix(8,3,u);z=mix(-2,17,u);b.rod((c*x-q*.7,3000+q*x+c*.7,z),(c*(x-.55)+q*.7,3000+q*(x-.55)-c*.7,z+2.1),.08,6)
    FR.append(obj('frm',b.mesh(),st));FR.append(obj('pad',B().box(0,3000,-3,70,70,2).mesh(),mat('pad','#3a3a38',.8,scale=.3,bump=.4,haze=0)));FR.append(obj('gd',me([(-900,2000,-4.2),(900,2000,-4.2),(900,4600,-4.2),(-900,4600,-4.2)],[(0,1,2,3)]),mat('steppe','#2c2a22',1,scale=.05,haze=0)))
    for x,y in((-24,2984),(26,2990),(-16,3022)):
        b=B();[b.rod((x+dx,y+dy,-2),(x+dx*.4,y+dy*.4,24),.1,6) for dx in(-1,1) for dy in(-1,1)];[b.rod((x-1+.06*i,y-1,-2+i*2),(x+1-.06*i,y-1,i*2),.05,6) for i in range(12)];FR.append(obj('tw',b.mesh(),st));l=bpy.data.lights.new('sp','SPOT');l.energy=190000;l.spot_size=.75;l.color=(1,.86,.66);o=bpy.data.objects.new('sp',l);S_=b3.S;S_.collection.objects.link(o);o.location=(x,y,25);o.rotation_euler=(V((0,3000,19))-V((x,y,25))).to_track_quat('-Z','Y').to_euler();FR.append(o)
    fm,G['fire'],_=emat('fire','#ffb050',40);b=B();[b.loft([sq(math.cos(a)*2.3,math.sin(a)*2.3,z,r,r,2,16) for z,r in((-1,.35),(-3,.55),(-8,.5),(-15,.06))]) for a in[k*1.5708+.785 for k in range(4)]];b.loft([sq(0,0,z,r,r,2,16) for z,r in((0,.6),(-6,.8),(-19,.05))]);G['flame']=obj('fl',b.mesh(True),fm,par=RK)
    l=bpy.data.lights.new('fl','POINT');l.energy=0;l.color=(1,.55,.22);l.shadow_soft_size=3;G['fll']=bpy.data.objects.new('fll',l);b3.S.collection.objects.link(G['fll']);G['fll'].parent=RK;G['fll'].location=(0,0,-8);FR.append(G['fll'])
    # smoke of the start
    def sm(n,L,b,g):b.inputs['Alpha'].default_value=.5
    G['smoke']=[]
    for k in range(60):a=R(0,6.28);d=R(4,40);o=obj('sm',sphere(1,20),mat('smoke','#b9aca0',1,bump=1,bs=.35,haze=0,build=sm));G['smoke'].append((o,a,d,R(3,8)))
    # burning trail
    m,en,a=emat('burn','#ff7a22',3.2,.75);b=B();b.loft([sq(0,0,z,r,r,2,20) for z,r in((-.42,.05),(-.25,.3),(0,.4),(1,.3),(5,.13),(20,.01))]);G['burn']=obj('burn',b.mesh(True),m);m,_,_=emat('burn2','#fff0d0',14);G['burnc']=obj('b2',sphere(.3,24),m,par=G['burn']);G['sparks']=[]
    for k in range(40):m_=m if k%3 else emat(f'sk{k}','#ff8a30',20)[0];G['sparks'].append((obj('sk',sphere(.05,8),m_,par=G['burn']),R(-.5,.5),R(-.5,.5),R(0,1),R(5,16)))
    # window of a capsule (next part)
    C=[];G['C']=C;dk=mat('hull','#3a4046',.45,.9,scale=3,bump=.1,haze=0);b=B();n=64
    b.v=[(x*6,8000,z*4) for x,z in((-1,-1),(1,-1),(1,1),(-1,1))];b.f=[];C.append(obj('hullp',(lambda b:b.loft([[(r*math.cos(t),y,r*math.sin(t)) for t in[k/n*6.28319 for k in range(n)]] for r,y in((9,8000),(.62,8000),(.6,7999.93),(.5,7999.9),(.48,8000.1))],False).mesh())(B()),dk));b=B();[b.rod((.78*math.cos(a),8000.05,.78*math.sin(a)),(.78*math.cos(a),7999.94,.78*math.sin(a)),.045,6) for a in[k/12*6.283 for k in range(12)]];C.append(obj('bo',b.mesh(),al));m,G['win'],_=emat('win','#ffb066',1.2);C.append(obj('wi',me([(-3,8001.5,-3),(3,8001.5,-3),(3,8001.5,3),(-3,8001.5,3)],[(0,1,2,3)]),m))
    gl=mat('glass_','#101418',.02,0,bump=0,haze=0);l=bpy.data.lights.new('wl','AREA');l.energy=1500;l.size=3;l.color=(.4,.72,1);o=bpy.data.objects.new('wl',l);b3.S.collection.objects.link(o);o.location=(-4,7996,4);o.rotation_euler=(V((0,8000,0))-V((-4,7996,4))).to_track_quat('-Z','Y').to_euler();C.append(o)
    G['all']=[G['E'],G['S'],*[r[0] for r in G['rings']],G['orbit'],G['dot'],G['RK'],*FR,*[q[0] for q in G['smoke']],G['burn'],*C];return G
def sunat(d):
    d=V(d).normalized();G['sun'].rotation_euler=d.to_track_quat('Z','Y').to_euler();G['sdir'].inputs[1].default_value=d;G['sdir2'].inputs[1].default_value=d
def beep(x):return max(0,1-((x*1.25)%1)*2.2)
def state(t):
    b=0
    while b<len(D)-1 and t>=ST[b+1]:b+=1
    x=t-ST[b];k=x/D[b];e=ease(k);on=[];E,S=G['E'],G['S'];R0=G['R0'];H=R0+17;E.location=(0,0,-H);E.rotation_euler=(.35,0,1.2+t*.004);S.location=(0,0,0);S.rotation_euler=(.25,.15*t,2.4+.22*t);S.scale=(1,1,1);lb=beep(t);G['lamp'].default_value=120*lb;lerp=lambda a,c,q:tuple(mix(i,j,q) for i,j in zip(a,c));RG=False
    if b==0:on=[E,S];sunat((.9,.55,-.32));cam(lerp((-1.5,-9,1.1),(-.6,-4.2,.35),e),(.0,0,mix(-.4,0,e)),30);RG=x>1.4
    elif b==1:on=[E,S];sunat((-.5,-.55,.55));cam((mix(1.9,1.2,e),mix(-1.9,-2.3,e),mix(.25,.7,e)),(0,.35,0),32);RG=False
    elif b==2:on=[E,S];sunat((-.3,.5,.3));cam(lerp((0,-4.2,.9),(0,-2.6,1.6),e),(0,2,-.2),26)
    elif b==3:on=[E];E.location=(0,0,0);E.rotation_euler=(.35,0,1.0+t*.02);sunat((.75,.5,.35));cam((0,mix(-2500,-2250,e),120),(0,0,120),40)
    elif b==4:
        on=[G['RK'],*G['FR']];sunat((.2,.6,-.9));u=max(0,(k-.45)/.55);h=70*u*u;G['RK'].location=(0,3000,h);f=ease((k-.3)/.1);G['fire'].default_value=9*f*(.8+.2*math.sin(t*50));G['flame'].scale=(f or .001,f or .001,max(.001,f*(1+.1*math.sin(t*37))));G['fll'].data.energy=2.2e5*f*(.85+.15*math.sin(t*41))
        if f>0:
            for o,a,d,r in G['smoke']:on.append(o);q=ease((x-D[b]*.3)/3);o.location=(math.cos(a)*d*q,3000+math.sin(a)*d*q,-2+r*.35*q);o.scale=[max(.01,r*q)]*3
        cam(lerp((26,2950,1.5),(20,2944,2.5),e),(0,3000,mix(12,18,e)+h*.5),30)
    elif b==5:on=[S];sunat((-.4,-.6,.6));S.rotation_euler=(.15,.0,2.6+.3*x);cam(lerp((0,-3.1,.35),(0,-2.5,.2),e),(0,.0,0),34)
    elif b==6:
        on=[E,G['orbit'],G['dot']];E.location=(0,0,0);E.rotation_euler=(.35,0,1.8+.05*x);sunat((-.7,-.55,.35));a=-2.0+6.28319*e;r=R0*1.13;G['dot'].location=(r*math.cos(a),r*math.sin(a)*.42,r*math.sin(a)*.907);cam((mix(-300,260,e),-2250,520),(0,0,0),38)
    elif b==7:on=[E,S];sunat((.95,.2,-.12));cam(lerp((-2.6,-3.4,1.2),(-1.6,-3.9,1.5),e),(.3,1,-.5),28);RG=True
    elif b==8:on=[E,S];sunat((.9,.5,mix(-.05,-.5,ease(k*1.3))));q=ease((k-.45)/.2);G['lamp'].default_value*=1-q;RG=q<.5;cam(lerp((1.3,-2.6,.3),(1.9,-3.4,.5),e),(0,0,0),30)
    elif b==9:on=[E,S];sunat((.2,.95,-.16));G['lamp'].default_value=0;S.location=(mix(-3,2.4,k),1,mix(-.3,.5,k));cam((0,-7,.9),(0,2,.1),34)
    elif b==10:
        on=[E,G['burn']];sunat((.2,.8,-.55));q=k;G['burn'].location=(mix(-9,8,q),12,mix(4.2,-2.2,q));d=V((17,0,-6.4)).normalized();G['burn'].rotation_euler=(-d).to_track_quat('Z','Y').to_euler();z=ease(k*4)*(1-ease((k-.82)/.16));G['burn'].scale=[max(.001,z)*(1+.06*math.sin(t*40))]*3
        for o,a_,c,p,l in G['sparks']:u=(p+x*1.6)%1;o.location=(a_*u*3,c*u*3,u*l);o.scale=[1.6*(1-u)]*3
        cam(lerp((0,-9,2.2),(1,-8,1.8),e),(mix(-1.5,1.5,e),12,0),32)
    elif b==11:on=[E,S];sunat((0,.97,mix(-.2,-.02,e)));G['lamp'].default_value=0;cam((mix(-.9,.5,e),-3.4,.25),(0,2,.15),30)
    else:on=G['C'];G['win'].default_value=1.1+.5*math.sin(t*2.3)*math.sin(t*5.1);sunat((-.5,-.6,-.9));cam((mix(.5,.1,e),mix(7994.6,7996.6,e),mix(.25,.05,e)),(0,8000,0),34)
    if RG:
        for i,(o,en,a) in enumerate(G['rings']):u=((t*1.25-i*.18)%1);on.append(o);o.location=S.location;o.scale=[.35+u*2.6]*3;c=b3.S.camera.location;o.rotation_euler=(V(c)-V(S.location)).to_track_quat('Y','Z').to_euler();a.default_value=.3*(1-u)**2
    s=set(on)
    for o in G['all']:show(o,o in s)
    G['sun'].hide_render=b in(12,);return b
if __name__=='__main__':
    import time;out,a,z=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);st=int(sys.argv[4]) if len(sys.argv)>4 else 1;build(int(sys.argv[5]) if len(sys.argv)>5 else 1280,int(sys.argv[6]) if len(sys.argv)>6 else 24);os.makedirs(out,exist_ok=True)
    F=[int(float(f)*FPS) for f in os.environ['AT'].split()] if os.environ.get('AT') else [int((s+d*q)*FPS) for s,d in zip(ST,D) for q in(.3,.8)] if os.environ.get('ALL') else range(a,z,st)
    for f in F:
        t=time.time();b=state(f/FPS);b3.S.render.filepath=f'{out}/{f:05d}.jpg';bpy.ops.render.render(write_still=True);print('F',f,b,round(time.time()-t,1),flush=True)
