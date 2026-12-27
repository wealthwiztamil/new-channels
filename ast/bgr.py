from lib import *
s=reset();world('autoshop_01',150,.75);plane(14,14,(0,0,-1.02),mat('fl',(.05,.05,.055),.35,bump=.1,bs=8));camera((.95,-6.3,1.75),(.62,0,1.0),36);s.render.resolution_x=1920;s.render.resolution_y=1080;s.cycles.samples=16;s.render.filepath=A+'out/shop.png';bpy.ops.render.render(write_still=True)
