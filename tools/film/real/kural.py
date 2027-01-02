"""kural.py <out> <first> <last> [step] [width] [samples]: the carved stone and the letter in the sand of a Kural film, 16:9. Times in kural-dur.json; only the lines in STONE are drawn here, the others are paintings (kural_join.py)."""
import sys,os,json,math;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from b3 import *;import b3
HERE=os.path.dirname(os.path.abspath(__file__));D=json.load(open(HERE+'/kural-dur.json'));ST=[sum(D[:i]) for i in range(len(D)+1)];FPS=24;STONE=(2,3,4,7,8);G={}
def build(w,samples):
    s=start(w,w*9//16,samples,sun=(20,-60),strength=.025,haze='#000000');sun=next(o for o in s.objects if o.type=='LIGHT');sun.data.energy=1.1;sun.data.color=(1,.72,.45);sun.rotation_euler=(math.radians(20),math.radians(-72),0);G['sun']=sun
    l=bpy.data.lights.new('t','POINT');l.energy=900;l.color=(1,.55,.22);l.shadow_soft_size=.5;G['torch']=bpy.data.objects.new('t',l);s.collection.objects.link(G['torch'])
    def carve(names,base,sand=False):
        def f(n,L,b,g):
            tc=n.new('ShaderNodeTexCoord');acc=None;G.setdefault('k',{})
            for nm in names:
                im=n.new('ShaderNodeTexImage');im.image=bpy.data.images.load(f'{HERE}/tex/{nm}.png');im.image.colorspace_settings.name='Non-Color';im.extension='CLIP';L(tc.outputs['UV'],im.inputs[0]);sx=n.new('ShaderNodeSeparateXYZ');L(tc.outputs['UV'],sx.inputs[0]);mr=n.new('ShaderNodeMapRange');L(sx.outputs[0],mr.inputs['Value']);mr.inputs['To Min'].default_value=1;mr.inputs['To Max'].default_value=0;m=n.new('ShaderNodeMath');m.operation='MULTIPLY';L(im.outputs[0],m.inputs[0]);L(mr.outputs[0],m.inputs[1]);G['k'][nm]=mr
                if acc is None:acc=m
                else:a=n.new('ShaderNodeMath');a.operation='ADD';L(acc.outputs[0],a.inputs[0]);L(m.outputs[0],a.inputs[1]);acc=a
            n1=n.new('ShaderNodeTexNoise');n1.inputs['Scale'].default_value=1.1 if not sand else 2;n1.inputs['Detail'].default_value=12;n2=n.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=26 if not sand else 75;n2.inputs['Detail'].default_value=8;L(g.outputs['Position'],n1.inputs['Vector']);L(g.outputs['Position'],n2.inputs['Vector'])
            h=n.new('ShaderNodeMath');h.operation='MULTIPLY_ADD';h.inputs[1].default_value=-1.0;L(acc.outputs[0],h.inputs[0]);q=n.new('ShaderNodeMath');q.operation='MULTIPLY_ADD';q.inputs[1].default_value=.55 if not sand else .5;L(n1.outputs[0],q.inputs[0]);q2=n.new('ShaderNodeMath');q2.operation='MULTIPLY';q2.inputs[1].default_value=.22 if not sand else .2;L(n2.outputs[0],q2.inputs[0]);L(q2.outputs[0],q.inputs[2]);L(q.outputs[0],h.inputs[2]);bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=1;bp.inputs['Distance'].default_value=.17;L(h.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal'])
            mx=n.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;cr=n.new('ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].position=.3;e[1].position=.72;e[0].color,e[1].color=hexc(base[0]),hexc(base[1]);L(n1.outputs[0],cr.inputs[0]);c2=n.new('ShaderNodeMapRange');c2.inputs['To Min'].default_value=1;c2.inputs['To Max'].default_value=.38 if not sand else .6;L(acc.outputs[0],c2.inputs['Value']);L(cr.outputs[0],mx.inputs[6]);L(c2.outputs[0],mx.inputs[7]);L(mx.outputs[2],b.inputs['Base Color'])
            if 'k0' in names:
                im=n.new('ShaderNodeTexImage');im.image=bpy.data.images.load(f'{HERE}/tex/k0.png',check_existing=True);L(tc.outputs['UV'],im.inputs[0]);sx=n.new('ShaderNodeSeparateXYZ');L(tc.outputs['UV'],sx.inputs[0]);lt=n.new('ShaderNodeMath');lt.operation='LESS_THAN';lt.inputs[1].default_value=mix(W0[0][0],W0[0][1],.46);L(sx.outputs[0],lt.inputs[0]);G['first']=lt.inputs[1];mu=n.new('ShaderNodeMath');mu.operation='MULTIPLY';L(im.outputs[0],mu.inputs[0]);L(lt.outputs[0],mu.inputs[1]);ms=n.new('ShaderNodeMath');ms.operation='MULTIPLY';L(mu.outputs[0],ms.inputs[0]);ms.inputs[1].default_value=0;G['gold']=ms.inputs[1];b.inputs['Emission Color'].default_value=hexc('#ffae2b');L(ms.outputs[0],b.inputs['Emission Strength'])
        return f
    def plane(nm,names,base,z,sand=False,rot=True):
        m=me([(-16,0,-9),(16,0,-9),(16,0,9),(-16,0,9)],[(0,1,2,3)]);u=m.uv_layers.new(name='u');[setattr(u.data[i],'uv',q) for i,q in enumerate(((-.5,-.5),(1.5,-.5),(1.5,1.5),(-.5,1.5)))];o=obj(nm,m,mat(nm,bump=0,rough=.85,haze=0,build=carve(names,base,sand)),(0,0,z));return o
    G['st']=plane('stone',[f'k{i}' for i in range(7)],('#6d6257','#a79a88'),0);G['ti']=plane('titel',['ktitle'],('#6d6257','#a79a88'),40);G['sa']=plane('sand',['ka'],('#b98f5c','#e2bd86'),80,True)
    dm=mat('dust','#ffe2b0',1,bump=0,emit=2,haze=0);G['dust']=[(obj('d',B().ball(0,0,0,.006,n=6).mesh(),dm),R(-6,6),R(-4,-1),R(-3.5,3.5),R(.5,1.5),R(0,9)) for _ in range(45)]
    ck=mat('chip','#a79a88',.9,haze=0);G['chip']=[(obj('c',B().ball(0,0,0,R(.02,.05),n=5).mesh(),ck),R(-.5,.5),R(.4,1.4),R(0,1)) for _ in range(24)]
W0=json.load(open(HERE+'/tex/kwords.json'))
def state(t):
    b=0
    while b<len(D)-1 and t>=ST[b+1]:b+=1
    x=t-ST[b];k=x/D[b];e=ease(k);K=G['k'];hit=None;S=dict(st=b in(3,4,8),ti=b==2,sa=b==7)
    def rev(nm,u,a=0,z=1,soft=.03):p=mix(a-soft,z+soft,u);K[nm].inputs['From Min'].default_value=p-soft;K[nm].inputs['From Max'].default_value=p+soft;return p
    rev('ktitle',1 if b!=2 else ease(k/.55),.1,.9)
    for i,(a,z) in enumerate(W0):
        if b in(3,4):
            j=i if b==3 else i-4;n=4 if b==3 else 3;w=[z2-a2 for a2,z2 in(W0[:4] if b==3 else W0[4:])]
            if b==4 and i<4:u=1
            elif j<0 or j>=n:u=0
            else:c=sum(w[:j])/sum(w);d=w[j]/sum(w);u=cl((k/.84-c)/d)
        else:u=1
        p=rev(f'k{i}',u,a,z,.008)
        if 0<u<1:hit=(p*16-8,0,1.1 if i<4 else -1.1)
    g=0
    if b==8:g=ease((k-.25)/.25)*(1.6+.4*math.sin(t*6))
    G['gold'].default_value=g;G['torch'].data.energy=900*(.93+.07*math.sin(t*11)*math.sin(t*17))
    if b==2:G['torch'].location=(-5,-2.2,42.5);cam((mix(-.5,.4,e),mix(-12.5,-11.2,e),40-.3),(0,0,40),28)
    elif b==3:G['torch'].location=(-6.2,-2.0,2.8);cam((mix(-2.2,1.4,e),mix(-9.4,-9.9,e),.7),(mix(-1.8,1.2,e),0,mix(.8,.5,e)),27)
    elif b==4:G['torch'].location=(-6.2,-2.0,2.8);cam((mix(.9,0,e),mix(-9.9,-12.3,e),0),(mix(.7,0,e),0,0),27)
    elif b==8:G['torch'].location=(-6.6,-2.0,3.4);cam((mix(-4.6,0,ease((k-.45)/.5)),mix(-4.8,-12.4,ease((k-.45)/.5)),mix(1.1,0,e)),(mix(-4.7,0,ease((k-.45)/.5)),0,mix(1.15,0,e)),27)
    else:
        u=ease((k-.2)/.62);rev('ka',u,.3,.7,.02);G['torch'].location=(-6.5,-2.4,84);cam((mix(.8,0,e),mix(-9,-10.6,e),78.2),(0,0,80),27)
        if 0<u<1:hit=((mix(.3,.7,u))*16-8,0,80+math.sin(u*9)*1.8)
    for n,o in(('st',G['st']),('ti',G['ti']),('sa',G['sa'])):show(o,S[n])
    z0={2:40,7:80}.get(b,0)
    for o,X,Y,Z,v,ph in G['dust']:o.location=(X+.5*math.sin(t*.4*v+ph),Y,z0+((Z+3.5+t*.12*v)%7)-3.5)
    for o,a,c,p in G['chip']:
        u=(p+t*1.7)%1;show(o,hit is not None and b!=7)
        if hit:o.location=(hit[0]+a*u,-.1-c*u,hit[2]+.7*u-3*u*u)
    return b
if __name__=='__main__':
    import time;out,a,z=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);st=int(sys.argv[4]) if len(sys.argv)>4 else 1;build(int(sys.argv[5]) if len(sys.argv)>5 else 1280,int(sys.argv[6]) if len(sys.argv)>6 else 24);os.makedirs(out,exist_ok=True);AL=[f for b in STONE for f in range(round(ST[b]*FPS),round(ST[b+1]*FPS))]
    F=[int((ST[b]+D[b]*q)*FPS) for b in STONE for q in(.35,.85)] if os.environ.get('ALL') else AL[a:z:st]
    if a<0:print(len(AL));sys.exit()
    for f in F:
        t=time.time();b=state(f/FPS);b3.S.render.filepath=f'{out}/{f:05d}.jpg';bpy.ops.render.render(write_still=True);print('F',f,b,round(time.time()-t,1),flush=True)
