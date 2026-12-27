from fin import *
from bpy_extras.object_utils import world_to_camera_view as w2
import json
reset();F['screen']();bpy.context.view_layer.update();s=bpy.context.scene;s.render.resolution_x,s.render.resolution_y=1920,1080
o=[o for o in bpy.data.objects if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('mon')][0]
P=[o.matrix_world@v.co for v in o.data.vertices];Q=[w2(s,s.camera,p) for p in P];Q=[(q.x*1920,(1-q.y)*1080) for q in Q];Q.sort(key=lambda q:q[1]);a=sorted(Q[:2]);b=sorted(Q[2:]);print('QUAD',json.dumps([a[0],a[1],b[1],b[0]]))
