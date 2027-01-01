import bpy, math, random
from mathutils import Vector, Matrix, noise
import numpy as np
C=bpy.context; D=bpy.data
def hexc(h,a=1):
    h=h.lstrip('#'); v=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in v)+(a,)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=C.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'
    s.cycles.use_denoising=True
    try: s.cycles.denoiser='OPENIMAGEDENOISE'
    except Exception as e: print(e)
    s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.03
    s.cycles.max_bounces=8; s.cycles.diffuse_bounces=5; s.cycles.glossy_bounces=4; s.cycles.transmission_bounces=6; s.cycles.transparent_max_bounces=8
    s.cycles.sample_clamp_indirect=6; s.cycles.caustics_reflective=False; s.cycles.caustics_refractive=False
    s.view_settings.view_transform='AgX'
    try: s.view_settings.look='AgX - Medium High Contrast'
    except Exception as e: print(e)
    return s
class N:
    """Small helper to build materials."""
    def __init__(s,name):
        s.m=D.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.b=next(n for n in s.t.nodes if n.type=='BSDF_PRINCIPLED'); s.out=next(n for n in s.t.nodes if n.type=='OUTPUT_MATERIAL')
    def n(s,kind,inputs=None,**kw):
        x=s.t.nodes.new(kind)
        for k,v in kw.items(): setattr(x,k,v)
        for k,v in (inputs or {}).items(): s.set(x,k,v)
        return x
    def set(s,x,k,v):
        i=x.inputs[k]
        if hasattr(v,'bl_idname') or hasattr(v,'is_linked'): s.t.links.new(v if hasattr(v,'is_linked') else v.outputs[0],i)
        else: i.default_value=v
    def p(s,**kw):
        for k,v in kw.items(): s.set(s.b,k.replace('_',' '),v)
        return s
    def ramp(s,fac,stops,interp='LINEAR'):
        r=s.n('ShaderNodeValToRGB',{'Fac':fac}); e=r.color_ramp; e.interpolation=interp
        while len(e.elements)<len(stops): e.elements.new(.5)
        for el,(p,c) in zip(e.elements,stops): el.position=p; el.color=c if len(c)==4 else (*c,1)
        return r
    def coord(s,kind='Object',scale=(1,1,1),rot=(0,0,0)):
        tc=s.n('ShaderNodeTexCoord'); return s.n('ShaderNodeMapping',{'Vector':tc.outputs[kind],'Scale':scale,'Rotation':rot})
    def noise(s,scale=5,detail=4,rough=.5,vec=None,dist=0):
        x=s.n('ShaderNodeTexNoise',{'Scale':scale,'Detail':detail,'Roughness':rough,'Distortion':dist})
        if vec is not None: s.set(x,'Vector',vec)
        return x
    def mix(s,f,a,b,mode='MIX'):
        x=s.n('ShaderNodeMix',data_type='RGBA',blend_type=mode); s.set(x,0,f); ins=[i for i in x.inputs if i.type=='RGBA']
        for i,v in zip(ins,(a,b)):
            if hasattr(v,'is_linked'): s.t.links.new(v,i)
            elif hasattr(v,'bl_idname'): s.t.links.new(next((o for o in v.outputs if o.type=='RGBA' and o.enabled),v.outputs[0]),i)
            else: i.default_value=v
        return next(o for o in x.outputs if o.type=='RGBA')
    def bump(s,h,strength=.2,dist=.01):
        x=s.n('ShaderNodeBump',{'Height':h,'Strength':strength,'Distance':dist}); s.set(s.b,'Normal',x); return s
def plain(name,col,rough=.5,metal=0,**kw):
    m=N(name); m.p(Base_Color=hexc(col) if isinstance(col,str) else col,Roughness=rough,Metallic=metal,**kw); return m.m
def fabric(name,col,scale=260,strength=.25,var=.12,sheen=.35):
    m=N(name); c=hexc(col); d=tuple(x*(1-var*2.2) for x in c[:3])+(1,)
    v=m.coord('Object'); big=m.noise(3,3,.5,v); fine=m.noise(scale,2,.6,v)
    w1=m.n('ShaderNodeTexWave',{'Vector':v,'Scale':scale*.55,'Distortion':.6}); 
    col2=m.mix(big,c,d); col3=m.mix(.25,col2,m.mix(fine,d,c))
    m.p(Base_Color=col3,Roughness=.95,Sheen_Weight=sheen,Sheen_Roughness=.5); m.bump(fine,strength,.004); return m.m
def obj(name,verts,faces,mat=None,smooth=True,loc=(0,0,0),rot=(0,0,0)):
    me=D.meshes.new(name); me.from_pydata(verts,[],faces); me.update()
    o=D.objects.new(name,me); C.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=rot
    if mat: me.materials.append(mat)
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
def box(size,loc,mat,bevel=.01,rot=(0,0,0),seg=3,sub=0,name='box'):
    x,y,z=[s/2 for s in size]; v=[(a*x,b*y,c*z) for a in(-1,1) for b in(-1,1) for c in(-1,1)]
    o=obj(name,v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],mat,bevel>0,loc,rot)
    if bevel:
        b=o.modifiers.new('b','BEVEL'); b.width=min(bevel,min(x,y,z)*.98); b.segments=seg; b.limit_method='NONE'
        w=o.modifiers.new('wn','WEIGHTED_NORMAL')
    return o
def soft(size,loc,mat,rot=(0,0,0),puff=.12,n=26,power=4,wob=.012,seed=0,name='soft'):
    """An upholstered block: a superellipsoid with slight hand-made unevenness."""
    sx,sy,sz=[s/2 for s in size]; vs=[];fs=[]; nu,nv=n*3,n*2
    def sp(c,e): return math.copysign(abs(c)**e,c)
    e=2/power
    for i in range(nv+1):
        ph=-math.pi/2+math.pi*i/nv
        for j in range(nu):
            th=2*math.pi*j/nu
            p=Vector((sx*sp(math.cos(ph),e)*sp(math.cos(th),e),sy*sp(math.cos(ph),e)*sp(math.sin(th),e),sz*sp(math.sin(ph),e)))
            q=noise.noise(Vector((p.x*3+seed*7.1,p.y*3,p.z*3)))+.5*noise.noise(Vector((p.x*8,p.y*8+seed*3,p.z*8)))
            p+=Vector((p.x/sx,p.y/sy,p.z/sz)).normalized()*q*wob if p.length else Vector()
            vs.append(p)
    for i in range(nv):
        for j in range(nu): fs.append((i*nu+j,i*nu+(j+1)%nu,(i+1)*nu+(j+1)%nu,(i+1)*nu+j))
    return obj(name,vs,fs,mat,True,loc,rot)
def pillow(w,h,t,loc,mat,rot=(0,0,0),seed=0,n=44):
    vs=[];fs=[]
    for side in(1,-1):
        for i in range(n+1):
            for j in range(n+1):
                u=-1+2*i/n; v=-1+2*j/n
                f=max(0,(1-abs(u)**2.6))**.55*max(0,(1-abs(v)**2.6))**.55
                pin=1-.07*(1-abs(v)**2)*abs(u)**4; pin2=1-.07*(1-abs(u)**2)*abs(v)**4
                wr=.07*noise.noise(Vector((u*2.6+seed*5,v*2.6,side)))+.025*noise.noise(Vector((u*7,v*7+seed*3,side)))
                vs.append((u*w/2*pin,side*t/2*f*(1+wr),v*h/2*pin2))
    k=(n+1)**2
    for s in range(2):
        for i in range(n):
            for j in range(n):
                a=s*k+i*(n+1)+j; q=(a,a+1,a+n+2,a+n+1); fs.append(q if s else q[::-1])
    o=obj('pillow',vs,fs,mat,True,loc,rot); w_=o.modifiers.new('w','WELD'); w_.merge_threshold=.0005; return o
def lathe(profile,loc,mat,n=64,rot=(0,0,0),name='lathe'):
    vs=[];fs=[]
    for r,z in profile:
        for j in range(n): a=2*math.pi*j/n; vs.append((r*math.cos(a),r*math.sin(a),z))
    for i in range(len(profile)-1):
        for j in range(n): fs.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    o=obj(name,vs,fs,mat,True,loc,rot); s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=1; return o
def cyl(r,h,loc,mat,rot=(0,0,0),bevel=.004,n=48,r2=None):
    r2=r if r2 is None else r2; b=min(bevel,r*.5,r2*.5)
    return lathe([(.0001,-h/2),(r-b,-h/2),(r-b*.3,-h/2+b*.3),(r,-h/2+b),(r2,h/2-b),(r2-b*.3,h/2-b*.3),(r2-b,h/2),(.0001,h/2)],loc,mat,n,rot,'cyl')
def tube(points,r,mat,taper=None,cyclic=False,res=12):
    c=D.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=5; c.resolution_u=res; c.use_fill_caps=True
    s=c.splines.new('BEZIER'); s.bezier_points.add(len(points)-1); s.use_cyclic_u=cyclic
    for i,(b,p) in enumerate(zip(s.bezier_points,points)): b.co=p; b.handle_left_type=b.handle_right_type='AUTO'; b.radius=taper[i] if taper else 1
    o=D.objects.new('t',c); C.scene.collection.objects.link(o); c.materials.append(mat); return o
def leaf(l,w,mat,loc,rot,bend=.5,fold=.25,n=12):
    vs=[];fs=[];m=6
    for i in range(n+1):
        t=i/n; wd=w*(math.sin(math.pi*min(1,t**.75))**.8)+.0005; a=bend*t
        x=l*t*math.cos(a); z=-l*t*math.sin(a)*.8
        for j in range(m+1):
            u=-1+2*j/m; vs.append((x,u*wd/2,z+abs(u)*wd*fold+.01*l*math.sin(9*t+u)))
    for i in range(n):
        for j in range(m): a=i*(m+1)+j; fs.append((a,a+1,a+m+2,a+m+1))
    return obj('leaf',vs,fs,mat,True,loc,rot)
def leafmat(name,a,b):
    m=N(name); oi=m.n('ShaderNodeObjectInfo'); r=m.ramp(oi.outputs['Random'],[(0,hexc(a)),(1,hexc(b))]); m.p(Base_Color=r,Roughness=.38,Subsurface_Weight=.15,Subsurface_Scale=.02)
    return m.m
def planks(x0,x1,y0,y1,w,l,mat,z=0,seed=1,gap=.0016,axis='y'):
    """A real floor: one piece of geometry per board, each with its own tone."""
    random.seed(seed); vs=[];fs=[];cols=[]
    a0,a1,b0,b1=(x0,x1,y0,y1) if axis=='y' else (y0,y1,x0,x1); a=a0
    while a<a1:
        b=b0-random.random()*l
        while b<b1:
            L=l*random.uniform(.75,1.2); i=len(vs); g=gap; t=random.random()
            for dz,ins in((0,0),(-.0018,-.0016)):
                for p,q in((a+g-ins*0,b+g),(a+w-g,b+g),(a+w-g,b+L-g),(a+g,b+L-g)):
                    vs.append((p,q,z+dz) if axis=='y' else (q,p,z+dz))
            fs.append((i,i+1,i+2,i+3) if axis=='y' else (i+3,i+2,i+1,i)); cols.append((t,random.random(),random.random(),1)); b+=L
        a+=w
    me=D.meshes.new('floor'); me.from_pydata(vs,[],fs); at=me.color_attributes.new('tone','FLOAT_COLOR','CORNER')
    at.data.foreach_set('color',[c for f in cols for _ in range(4) for c in f]); o=D.objects.new('floor',me); C.scene.collection.objects.link(o); me.materials.append(mat); return o
def wood(name,a,b,c,rough=.42,scale=(14,1.1,14),tone=False,dust=0,coat=.15):
    m=N(name); v=m.coord('Object',scale)
    vec=v
    if tone:
        at=m.n('ShaderNodeVertexColor',layer_name='tone'); off=m.n('ShaderNodeVectorMath',{1:(40,40,40)},operation='MULTIPLY'); m.set(off,0,at.outputs[0]); add=m.n('ShaderNodeVectorMath',operation='ADD'); m.set(add,0,v); m.set(add,1,off); vec=add
    g=m.noise(2.2,8,.62,vec,1.4); g2=m.noise(9,6,.7,vec,.6)
    r=m.ramp(g,[(.3,hexc(a)),(.5,hexc(b)),(.72,hexc(c))]); col=m.mix(.28,r,m.ramp(g2,[(.35,hexc(a)),(.7,hexc(c))]))
    if tone:
        sep=m.n('ShaderNodeSeparateColor',{0:at.outputs[0]}); col=m.mix(1,col,m.ramp(sep.outputs[0],[(0,(.7,.7,.71)),(1,(1.08,1.06,1.03))]),'MULTIPLY')
    rg=m.n('ShaderNodeMapRange',{'Value':g2,'To Min':rough-.07,'To Max':rough+.12})
    if dust:
        dn=m.noise(1.6,6,.65,m.coord('Object')); df=m.noise(60,3,.7,m.coord('Object')); f=m.n('ShaderNodeMath',{0:m.ramp(dn,[(.32,(0,0,0)),(.62,(1,1,1))]),1:dust},operation='MULTIPLY')
        col=m.mix(f,col,m.mix(df,hexc('#8d8272'),hexc('#a89c89'))); m.p(Base_Color=col,Roughness=m.n('ShaderNodeMath',{0:rg,1:f},operation='ADD',use_clamp=True))
    else: m.p(Base_Color=col,Roughness=rg,Coat_Weight=coat,Coat_Roughness=.25)
    m.bump(g2,.08,.003); return m.m
def sun(rot,energy,angle=.9,col='#fff1dc'):
    l=D.lights.new('sun','SUN'); l.energy=energy; l.angle=math.radians(angle); l.color=hexc(col)[:3]; o=D.objects.new('sun',l); o.rotation_euler=[math.radians(r) for r in rot]; C.scene.collection.objects.link(o); return o
def area(loc,target,size,energy,col='#ffffff',portal=False):
    l=D.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size,l.size_y=size; l.energy=energy; l.color=hexc(col)[:3]; o=D.objects.new('a',l); o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); C.scene.collection.objects.link(o); o.visible_camera=False; o.visible_glossy=False
    if portal: l.cycles.is_portal=True
    return o
def world(col,strength):
    w=D.worlds.new('w'); C.scene.world=w; w.use_nodes=True; b=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND'); b.inputs[0].default_value=hexc(col); b.inputs[1].default_value=strength; return w
def camera(loc,target,lens,fstop=None,focus=None,shift=(0,0)):
    c=D.cameras.new('c'); c.lens=lens; c.shift_x,c.shift_y=shift; o=D.objects.new('c',c); o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); C.scene.collection.objects.link(o); C.scene.camera=o
    if fstop: c.dof.use_dof=True; c.dof.aperture_fstop=fstop; c.dof.focus_distance=(Vector(focus or target)-Vector(loc)).length
    return o
def render(path,w,h,spp,exposure=0):
    s=C.scene; s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=100; s.cycles.samples=spp; s.view_settings.exposure=exposure; s.render.filepath=path; s.render.image_settings.file_format='PNG'; s.render.threads_mode='AUTO'
    import os
    if os.environ.get('B'): x0,x1,y0,y1=map(float,os.environ['B'].split(',')); s.render.use_border=True; s.render.use_crop_to_border=False; s.render.border_min_x,s.render.border_max_x,s.render.border_min_y,s.render.border_max_y=x0,x1,y0,y1
    bpy.ops.render.render(write_still=True)

def cloth(i,loc,mat,rz=0,scale=1,squash=1):
    d=np.load(f'cloth{i}.npz'); v=d['v'].copy(); v[:,:2]-=v[:,:2].mean(0); v*=scale; v[:,2]*=squash
    o=obj('cloth',[tuple(p) for p in v],[tuple(int(q) for q in f) for f in d['f']],mat,True,loc,(0,0,rz)); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.004; m=o.modifiers.new('ss','SUBSURF'); m.levels=m.render_levels=1; return o
