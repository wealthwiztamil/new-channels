"""jest.py: puts the jester (shapes and movements from jester.json.gz) into the Blender scene"""
import gzip,json,os
from b3 import *;import b3
from mathutils import Matrix
Y=Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1)))
class Jester:
    def __init__(s,f):
        s.d=json.load(gzip.open(f,'rt'));s.o=[];s.root=empty();s.sh=[]
        for k,q in enumerate(s.d['shapes']):
            p=q['p'];v=[tuple(p[i:i+3]) for i in range(0,len(p),3)];ix=q['i'] or list(range(len(v)));m=me(v,[tuple(ix[i:i+3]) for i in range(0,len(ix),3)],True);nm=f"j{q['col']}{q['ro']}{q['me']}{bool(q['c'])}{q['b']}";skin=q['col'] in('#b9743f',)
            def col(n,L,b,g,a=q['c']):
                if a:x=n.new('ShaderNodeVertexColor');x.layer_name='c';L(x.outputs[0],b.inputs['Base Color'])
                if skin:b.inputs['Subsurface Weight'].default_value=.18;b.inputs['Subsurface Radius'].default_value=(.02,.008,.004)
            m.materials.append(mat(nm,q['col'],max(.18,q['ro']),q['me'],var=.05 if not q['b'] else 0,scale=9,bump=0 if skin or q['b'] or q['ro']<.3 else .12,bs=90,haze=0,build=col))
            if q['c']:
                a=m.color_attributes.new('c','FLOAT_COLOR','POINT')
                for i in range(len(v)):a.data[i].color=(*q['c'][i*3:i*3+3],1)
            o=obj('j',m,None,par=s.root);s.o.append(o)
            if q['b']:s.sh.append(o)
    def at(s,w,i,loc,rz=0):
        F=s.d[w];f=F[max(0,min(len(F)-1,i))];s.root.location=loc;s.root.rotation_euler=(0,0,rz)
        for o,a in zip(s.o,f['m']):o.matrix_local=Y@Matrix([[a[c*4+r] for c in range(4)] for r in range(4)])
        for o,p in zip(s.sh,f['s']):o.data.vertices.foreach_set('co',p);o.data.update()
