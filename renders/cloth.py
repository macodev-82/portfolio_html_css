import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib import *
import numpy as np
# Real cloth falling and crumpling, saved as shapes to reuse.
for seed,(w,h) in enumerate(((1.0,.8),(.9,.9),(1.2,.7),(.7,.5))):
    reset(); random.seed(seed+3)
    fl=box((6,6,.1),(0,0,-.05),None,0); fl.modifiers.new('c','COLLISION'); fl.collision.thickness_outer=.006; fl.collision.cloth_friction=30
    nx,ny=int(w*64),int(h*64); vs=[];fs=[]
    for i in range(nx+1):
        for j in range(ny+1):
            x=(i/nx-.5)*w; z=(j/ny)*h
            vs.append((x*.55+.05*noise.noise(Vector((x*4,z*4,seed))),.10*math.sin(x*17+seed)+.07*noise.noise(Vector((x*6,z*5,seed+9))),.05+z*.9))
    for i in range(nx):
        for j in range(ny): a=i*(ny+1)+j; fs.append((a,a+1,a+ny+2,a+ny+1))
    o=obj('cl',vs,fs,None); m=o.modifiers.new('cl','CLOTH'); s=m.settings; s.quality=7; s.mass=.25; s.tension_stiffness=12; s.compression_stiffness=12; s.shear_stiffness=4; s.bending_stiffness=.25; s.air_damping=1.5
    cs=m.collision_settings; cs.use_self_collision=True; cs.self_distance_min=.006; cs.distance_min=.006; cs.collision_quality=3
    C.scene.frame_end=70
    for f in range(1,71): C.scene.frame_set(f)
    e=o.evaluated_get(C.evaluated_depsgraph_get()); me=e.to_mesh(); co=np.zeros(len(me.vertices)*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); np.savez(f'cloth{seed}.npz',v=co,f=np.array(fs)); print('tela',seed,co.min(0).round(2),co.max(0).round(2),flush=True)
