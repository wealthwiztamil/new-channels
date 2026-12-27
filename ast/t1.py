from lib import *
import os
s=reset();world('comfy_cafe',120,1.0)
model('WoodenTable_01',(0,0,-.8),0)
bpy.context.view_layer.update()
model('tea_set_01',(0,0,0),20)
camera((.9,-1.1,.55),(0,0,.1),60,2.2)
render('t1')
