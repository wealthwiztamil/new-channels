"""film.py <out folder> <first frame> <last frame> [step] [width] [samples]: draws the bridge film; durations of the 14 lines from dur.json"""
import sys,os,json,math;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from b3 import *;import b3,bridge
HERE=os.path.dirname(os.path.abspath(__file__));D=json.load(open(HERE+'/dur.json'));ST=[sum(D[:i]) for i in range(len(D)+1)];FPS=24
def setup(G):
    G['all']=[*G['back'],*G['front'],G['soil'],G['firm'],G['bad'],G['mud'],G['rig'],G['kelly'],G['auger'],G['hole'],G['dirt'],G['cage'],G['conc'],G['hose'],G['form'],*G['drop'],G['cv'],G['lm'],G['hang'],*G['yard'],*G['wgt'],*G['cars'],G['train'],G['tr2'],*[o for o,_,_ in G['farm']]]
    for d in('pier','span','para','cap'):G['all']+=G[d].values()
    for d in('top','piles'):[G['all'].extend(x) for x in G[d].values()]
def lerp(a,b,k):return tuple(mix(x,y,k) for x,y in zip(a,b))
def state(G,t):
    b=0
    while b<len(D)-1 and t>=ST[b+1]:b+=1
    x=t-ST[b];d=D[b];k=x/d;e=ease(k);ZD,P,CUT,Wy=G['ZD'],G['P'],G['CUT'],G['Wy']
    on=set();A=lambda *L:[on.update(l if isinstance(l,(list,tuple)) else [l]) for l in L];br=lambda a,z,top=False,para=True:([A(G['span'][i],*( [G['para'][i]] if para else [])) for i in range(a,z)],[A(G['top'][i]) for i in range(a,z) if top]);pi=lambda a,z:A([G['pier'][i] for i in range(a,z)])
    for o in G['train'],:o.location=(-900,2.3*-1,ZD+.35)
    road=set(G['road']);pr=set(G['pr']);gl=G['gl'].inputs[1]
    for i in G['pier']:G['pier'][i].location[2]=0;G['pier'][i].scale[2]=1
    if b==0:   # the answer first: the train above the rice; then the same field before anything was built
        A(G['back'],G['front'],[o for o,_,_ in G['farm']])
        if k<.36:
            q=k/.36;A(G['train']);pi(-14,40);br(-14,39,True);on-=pr;G['train'].location=(mix(-62,70,q),-2.3,ZD+.35);cam(lerp((17,-30,2.6),(13,-27,3.4),q),lerp((-6,0,11),(0,0,11.5),q),26)
        else:q=ease((k-.36)/.64);cam(lerp((-3,-37,2.3),(3,-58,21),q),lerp((0,-14,1.2),(0,20,0),q),30)
    elif b==1:
        A(G['back'],G['soil'],G['bad'],G['tr2']);on-=road;go=ease(x/(d*.38));s=ease((k-.45)/.35)*1.0;G['tr2'].location=(mix(-48,0,go),0,.66-3.5*s);G['tr2'].rotation_euler=(.2*s,.06*s,0)
        for o,v0 in G['badm']:
            m=o.data;c=[]
            for X,Y,Z in v0:c+=[X,Y,Z-3.5*s*math.exp(-(X/11)**4)+.0]
            m.vertices.foreach_set('co',c);m.update()
        if s>.03:A(G['mud']);G['mud'].scale=(1,1,.05+1.15*s)
        cam(lerp((26,-40,11),(17,-28,8.5),ease(k*1.15)),lerp((-2,0,-2),(4.5,0,-.4),e),35)
    elif b==2:
        A(G['back'],G['soil'],G['firm']);on-=road;q=ease((k-.1)/.62);cam((mix(9,3,q),-62,mix(8,-34,q)),(0,0,mix(0,-38,q)),35);gl.default_value=.2*ease((k-.62)/.12)*(.65+.35*math.sin(x*7))
    elif b==3:
        A(G['back'],G['soil'],G['rig'],G['kelly'],G['auger'],G['hole'],G['dirt'],G['firm']);on-=road;q=cl((k-.08)/.82);z=-44*q;G['auger'].location[2]=z;G['auger'].rotation_euler[2]=-x*9;G['kelly'].location[2]=z+3;G['kelly'].rotation_euler[2]=-x*9;G['hole'].scale[2]=max(.01,-z);G['dirt'].scale=[max(.05,min(1.2,q*1.6))]*3;f=ease((k-.02)/.9);cam((mix(13,7,f),mix(-34,-66,f),mix(9,-14,f)),(mix(1,0,f),0,mix(5,-20,f)),35);gl.default_value=.25*ease((k-.85)/.1)
    elif b==4:
        A(G['back'],G['soil'],G['hole'],G['cage']);on-=road;G['hole'].scale[2]=44;q=ease(k/.46);G['cage'].location[2]=mix(3,-43.8,q);u=cl((k-.5)/.46)
        if u>0:A(G['conc'],G['hose']);G['conc'].scale[2]=max(.01,43*u);G['hose'].location[2]=mix(-42,-4,u)
        cam((7,mix(-60,-58,e),mix(4,-22,q) if u<=0 else mix(-22,-10,ease(u))),(0,0,mix(2,-24,q) if u<=0 else mix(-24,-14,ease(u))),35)
    elif b==5:
        A(G['back'],G['soil'],G['piles'][0],G['piles'][1],G['piles'][-1],G['firm']);on-=road
        for i,o in enumerate(G['piles'][0]):o.scale[2]=1 if i==4 else max(.01,ease((x-.05*i)/.5))
        for j in(1,-1):
            for o in G['piles'][j]:o.scale[2]=max(.01,ease((x-.9)/.8))
        if x>.5:A(G['cap'][0])
        if x>1.3:A(G['cap'][1],G['cap'][-1])
        q=ease((x-.8)/1.5)
        for j,dl in((0,0),(1,.8),(-1,.8)):
            q=ease((x-.8-dl)/1.4)
            if q>0:A(G['pier'][j]);G['pier'][j].scale[2]=max(.01,q)
            if j==0 and 0<q<1:A(G['form']);G['form'].location[2]=max(0,q*G['H']-2.4)
        g=(k-.5)/.45
        if g>0:
            A(G['drop'])
            for i,o in enumerate(G['drop']):u=(g*2.2-i*.14)%1.1;o.location=((-2.7,0,2.7)[i%3],CUT-1.1,mix(G['H'],-44,cl(u/1)))
        gl.default_value=.22*ease((k-.5)/.1);f=ease(k);cam((mix(10,16,f),mix(-60,-78,f),mix(-6,-4,f)),(0,0,mix(-8,-15,f)),35)
    elif b==6:
        A(G['back'],G['front'],G['yard']);pi(-8,30);br(-8,-3);on-=pr;a=mix(-.55,-.2,e);r=150;cam((45+r*math.sin(a),150+r*math.cos(a)*.95,mix(40,50,e)),(4,104,4),28);G['gc'][0].location[0]=30+8*e;G['gc'][1].location[0]=66+8*e;G['ygir'].location[0]=48+8*e
    elif b==7:
        A(G['wgt']);q=ease((k-.5)/.32);n=int(900*cl((k-.56)/.3))
        for i in range(n):on.add(G['cars'][i]);G['cars'][i].location[2]=.0
        cam(lerp((mix(-19,-13,ease(k*2)),Wy-19,2.6),(-26,Wy-38,27),q),lerp((0,Wy,4.2),(4,Wy+40,0),q),30)
    elif b==8:
        A(G['back'],G['front'],G['cv'],G['load'],G['lm']);pi(-14,12);br(-14,0);on-=pr;X=mix(-150,-62,k);G['cv'].location=(X,0,ZD);G['lm'].location=(-.2,0,ZD);cam((X+mix(34,-6,e),mix(-34,-52,e),ZD+mix(7,20,e)),(X+4,0,ZD+1),35)
        for i,(t_,c) in enumerate(G['trol']):t_.location[0]=(-28,-2)[i];c.scale[2]=1.5
    elif b==9:
        A(G['back'],G['front'],G['lm'],G['hang']);pi(-14,12);br(-14,0);on-=pr;G['lm'].location=(-.2,0,ZD);u=ease(k/.5);v=ease((k-.52)/.4);gx=mix(-17,16,u);gz=ZD+mix(5.2,0,v) if u>=1 or v>0 else ZD+5.2;G['hang'].location=(gx,0,gz)
        for i,(t_,c) in enumerate(G['trol']):t_.location[0]=gx+.2+(-12,12)[i];c.scale[2]=ZD+12.4-gz
        if k<.2:A(G['cv']);on.discard(G['load']);G['cv'].location=(-17-22*ease(k/.2)*0-17*0,0,ZD)
        cam(lerp((52,-58,ZD+16),(38,-44,ZD+5),e),(6,0,ZD+1),33)
    elif b==10:
        q=ease(k/.34);n=0 if k<.36 else min(11,1+int((k-.36)/.64*11));fr=0 if k<.36 else ((k-.36)/.64*11)%1;X=q*P if k<.36 else (1+n)*P if fr>.3 or n==0 else (n+ease(fr/.3))*P
        A(G['back'],G['front'],G['lm']);pi(-14,38);br(-14,1+n);on-=pr;G['lm'].location=(min(X,12*P)-.2,0,ZD)
        for i,(t_,c) in enumerate(G['trol']):t_.location[0]=(-28,-2)[i];c.scale[2]=1.5
        f=ease((k-.3)/.4);Xs=q*P if k<.36 else P*(1+(k-.36)/.64*11);cam((Xs+mix(36,-62,f),mix(-50,-105,f),ZD+mix(9,40,f)),(Xs+mix(4,-16,f),0,ZD+mix(2,0,f)),33)
    elif b==11:
        A(G['back'],G['front']);pi(-14,40);br(-14,39,True);on-=pr;cam((mix(-120,150,k),mix(-120,-105,e),mix(70,52,e)),(mix(60,420,k),20,0),32)
    elif b==12:
        A(G['back'],G['front'],G['train'],[o for o,_,_ in G['farm']]);pi(-14,40);br(-14,39,True);on-=pr;G['train'].location=(mix(-25,215,k),-2.3,ZD+.35)
        cam(lerp((-4,-52,2.2),(5,-46,4.2),e),lerp((0,0,9),(4,0,7),e),30)
    else:   # from the farmers up to the train and the long line
        A(G['back'],G['front'],G['train'],[o for o,_,_ in G['farm']]);pi(-14,40);br(-14,39,True);on-=pr;G['train'].location=(mix(-20,330,k),-2.3,ZD+.35);q=ease((k-.12)/.8);cam((mix(-4,-46,q),mix(-36,-34,q),mix(1.9,31,q)),(mix(1,95,q),mix(-10,2,q),mix(2.2,7,q)),30)
    for o,u,ph in G['farm']:u.rotation_euler[0]=-.85+.3*math.sin(t*2+ph)
    for o in G['all']:
        v=o not in on
        if o.hide_render!=v:show(o,not v)
    return b,k
if __name__=='__main__':
    out,a,z=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);st=int(sys.argv[4]) if len(sys.argv)>4 else 1;w=int(sys.argv[5]) if len(sys.argv)>5 else 720;sm=int(sys.argv[6]) if len(sys.argv)>6 else 20
    G=bridge.build(w,w*16//9,sm);setup(G);os.makedirs(out,exist_ok=True);import time
    F=[int(float(f)*FPS) for f in os.environ['AT'].split()] if os.environ.get('AT') else ([f for i in map(int,os.environ['BEATS'].split(',')) for f in range(round(ST[i]*FPS),round(ST[i+1]*FPS))][a:z:st] if os.environ.get('BEATS') else range(a,z,st))
    for f in F:
        p=f'{out}/{f:05d}.jpg'
        if os.path.exists(p):continue
        t=time.time();b=state(G,f/FPS);b3.S.render.filepath=p;bpy.ops.render.render(write_still=True);print('F',f,b[0],round(time.time()-t,1),flush=True)
