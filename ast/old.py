"""old.py: a poem cut in stone and a kural on palm leaves, each with and without the letters (the film reveals line by line)"""
from fin import *
def nodes(m):return m.node_tree.nodes,m.node_tree.links,m.node_tree.nodes['Principled BSDF']
def noise(N,L,sc,det,co=None):
    n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=det
    if co:L.new(co,n.inputs[0])
    return n.outputs[0]
def ramp(N,L,f,stops):
    r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements
    while len(e)<len(stops):e.new(.5)
    for q,(p,c) in zip(e,stops):q.position=p;q.color=(*c,1)
    L.new(f,r.inputs[0]);return r.outputs[0]
def math2(N,L,op,a,b):
    m=N.new('ShaderNodeMath');m.operation=op
    for i,v in enumerate((a,b)):
        if isinstance(v,(int,float)):m.inputs[i].default_value=v
        else:L.new(v,m.inputs[i])
    return m.outputs[0]
def img(N,L,f,uv):i=N.new('ShaderNodeTexImage');i.image=bpy.data.images.load(f);i.image.colorspace_settings.name='Non-Color';i.extension='EXTEND';L.new(uv,i.inputs[0]);return i.outputs[0]
def mixc(N,L,f,a,b,mode='MIX'):
    m=N.new('ShaderNodeMix');m.data_type='RGBA';m.blend_type=mode
    for k,v in ((0,f),(6,a),(7,b)):
        if isinstance(v,(int,float)):m.inputs[k].default_value=v
        elif isinstance(v,tuple):m.inputs[k].default_value=(*v,1)
        else:L.new(v,m.inputs[k])
    return m.outputs[2]
def stone(txt):
    world('reading_room',40,.10);m=bpy.data.materials.new('st');m.use_nodes=True;N,L,p=nodes(m);t=N.new('ShaderNodeTexCoord');o=t.outputs['Object'];uv=t.outputs['UV']
    a=noise(N,L,2.2,12,o);b=noise(N,L,38,10,o);c=noise(N,L,190,6,o);T=img(N,L,A+f'tx/{txt}.png',uv)
    col=ramp(N,L,a,[(.3,(.17,.145,.12)),(.55,(.30,.26,.215)),(.75,(.40,.355,.30))]);col=mixc(N,L,.55,col,ramp(N,L,c,[(.35,(.45,.42,.40)),(.65,(1.25,1.2,1.12))]),'MULTIPLY')
    dark=math2(N,L,'SUBTRACT',1.0,T);col=mixc(N,L,math2(N,L,'MULTIPLY',dark,.86),col,(.055,.045,.036));L.new(col,p.inputs['Base Color']);p.inputs['Roughness'].default_value=.93
    h=math2(N,L,'ADD',math2(N,L,'MULTIPLY',b,.35),math2(N,L,'MULTIPLY',c,.16));h=math2(N,L,'ADD',h,math2(N,L,'MULTIPLY',a,.5));h=math2(N,L,'ADD',h,math2(N,L,'MULTIPLY',T,1.15))
    bu=N.new('ShaderNodeBump');bu.inputs['Strength'].default_value=1;bu.inputs['Distance'].default_value=.022;L.new(h,bu.inputs['Height']);L.new(bu.outputs[0],p.inputs['Normal'])
    plane(3.2,2.4,(0,0,1.2),m,(90,0,0))
    # rough surround
    r=m.copy();RN,RL,rp=nodes(r)
    for n in list(RN):
        if n.type=='TEX_IMAGE':n.image=bpy.data.images.load(A+'tx/stone_no.png')
    for x,z,w,h2 in((-2.35,1.2,1.5,2.6),(2.35,1.2,1.5,2.6),(0,2.72,6.2,.62),(0,-.32,6.2,.62)):box((w,.16,h2),(x,-.05,z),r,bev=.05)
    light((-2.6,-1.05,2.7),(.2,0,1.2),150,.22,(1,.72,.45));light((2.8,-2.6,.4),(0,0,1.2),9,1.2,(.55,.68,1))
    camera((-.35,-4.75,1.12),(0,0,1.2),38.5)
def leaf(txt):
    world('wooden_lounge',60,.22);table('dark_wooden_planks',1.4)
    def lm(tx,seed):
        m=bpy.data.materials.new('lf');m.use_nodes=True;N,L,p=nodes(m);t=N.new('ShaderNodeTexCoord');uv=t.outputs['UV'];q=N.new('ShaderNodeMapping');q.inputs['Scale'].default_value=(2.2,34,1);q.inputs['Location'].default_value=(seed*3.1,seed*7.7,0);L.new(uv,q.inputs[0]);f=noise(N,L,5,9,q.outputs[0]);s=N.new('ShaderNodeMapping');s.inputs['Scale'].default_value=(9,1.2,1);s.inputs['Location'].default_value=(seed,seed*2,0);L.new(uv,s.inputs[0]);st=noise(N,L,2.0,7,s.outputs[0])
        col=ramp(N,L,f,[(.3,(.36,.215,.085)),(.5,(.53,.35,.155)),(.72,(.66,.47,.235))]);col=mixc(N,L,.7,col,ramp(N,L,st,[(.32,(.50,.38,.28)),(.55,(1,1,1))]),'MULTIPLY')
        T=img(N,L,A+f'tx/{tx}.png',uv);col=mixc(N,L,math2(N,L,'MULTIPLY',math2(N,L,'SUBTRACT',1.0,T),.93),col,(.022,.012,.006));L.new(col,p.inputs['Base Color']);p.inputs['Roughness'].default_value=.62
        b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.55;b.inputs['Distance'].default_value=.0012;L.new(math2(N,L,'ADD',f,math2(N,L,'MULTIPLY',T,1.4)),b.inputs['Height']);L.new(b.outputs[0],p.inputs['Normal']);return m
    W,H=.62,.0682
    def strip(x,y,z,rot,mt,bend=.004,seed=0):
        bpy.ops.mesh.primitive_grid_add(x_subdivisions=80,y_subdivisions=8,size=1,location=(x,y,z));o=bpy.context.object;import random as R0;rr=R0.Random(seed);ph=rr.random()*6
        for v in o.data.vertices:
            X,Y=v.co.x,v.co.y;e=abs(X)*2;k=1-max(0,e-.955)*3.4;v.co=(X*W,Y*H*k,bend*math.sin(X*5+ph)+.0025*(1-(2*Y)**2)+.0006*math.sin(X*41+ph))
        o.rotation_euler[2]=math.radians(rot);o.data.materials.append(mt);sld=o.modifiers.new('s','SOLIDIFY');sld.thickness=.0011
        for f in o.data.polygons:f.use_smooth=True
        return o
    for i in range(7):strip(.004*math.sin(i*2.1),.012*math.cos(i*1.7),.004+i*.0042,(-1)**i*(.5+.3*i%2),lm('leaf_no',i+1),.0012,i)
    strip(0,0,.0365,0,lm(txt,11),.0006,20)
    for sx in(-.155,.155):
        x=sx*1.45;cyl((x,0,.0372),(x,0,.0381),.0042,mat('hole',(.01,.007,.004),.9));tube([(x,0,.037),(x+.002,-.012,.050),(x+.01,-.05,.030),(x+.02,-.085,.006),(x-.02,-.13,.0035),(x+.05,-.155,.0035)],.0016,rope())
    # stylus and lamp
    cyl((-.10,-.118,.0045),(.085,-.098,.0045),.0036,mat('irn',(.10,.09,.085),.45,.9,bump=.2,bs=90),.0009);cyl((-.10,-.118,.0045),(-.128,-.121,.0045),.0062,brass(),.004)
    lathe([(0,.0),(.034,0),(.038,.006),(.014,.014),(.011,.045),(.017,.052),(.045,.060),(.058,.076),(.056,.078),(.042,.064),(0,.060)],brass(),(.30,.135,0));lathe([(0,.066),(.047,.0665)],mat('oil',(.55,.33,.06),.05,trans=.5),(.30,.135,0))
    tube([(.30,.135,.067),(.272,.115,.074),(.254,.103,.081)],.0028,mat('wk',(.75,.70,.6),.9));fl=mat('fl',(1,.6,.2),.5,emit=(1,.50,.13),es=26);lathe([(0,0),(.0045,.006),(.0048,.012),(.0022,.024),(0,.033)],fl,(.2525,.102,.080))
    light((.25,.09,.125),(0,0,.03),1.5,.03,(1,.60,.27));light((-.55,-.25,.5),(0,0,.03),2.6,.35,(1,.80,.58));light((.1,.8,.5),(0,0,0),1.6,.5,(.55,.68,1))
    camera((0,-.52,.60),(.0,.022,.03),40,5.6,(0,0,.036))
S={'stone_txt':stone,'stone_no':stone,'leaf_txt':leaf,'leaf_no':leaf}
if __name__=='__main__':
    for n in sys.argv[1:]:reset();S[n](n);render('old_'+n,depth=False,exp=.25)
