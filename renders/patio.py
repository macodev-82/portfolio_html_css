import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib import *
mode=sys.argv[1]; W,H,S=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); out=sys.argv[5]; cam=sys.argv[6] if len(sys.argv)>6 else 'main'
dirty=mode=='dirty'; night=mode=='night'
s=reset(); s.cycles.max_bounces=6; s.cycles.diffuse_bounces=3; s.cycles.transparent_max_bounces=6
if dirty: s.cycles.max_bounces=4; s.cycles.diffuse_bounces=2; s.cycles.adaptive_threshold=.07
R=np.random.default_rng(7); random.seed(7)
TAU=2*math.pi
# ---------- helpers ----------
def foliage(name,stops,trans=.35,rough=.42,vary=.0,tip=None,gloss=.35):
    """Leaf surface: its own tone per plant, light goes through it."""
    m=N(name); oi=m.n('ShaderNodeObjectInfo'); c=m.ramp(oi.outputs['Random'],[(p,hexc(h)) for p,h in stops])
    if tip:
        g=m.n('ShaderNodeSeparateXYZ',{0:m.coord('Object')}); f=m.n('ShaderNodeMapRange',{'Value':g.outputs[2],'From Min':0,'From Max':tip[1]}); c=m.mix(f,m.mix(1,c,(.42,.45,.38,1),'MULTIPLY'),m.mix(tip[2],c,hexc(tip[0])))
    m.p(Base_Color=c,Roughness=rough,Specular_IOR_Level=gloss)
    t=m.n('ShaderNodeBsdfTranslucent'); m.set(t,'Color',m.mix(1,c,(1.25,1.35,.75,1),'MULTIPLY')); x=m.n('ShaderNodeMixShader',{0:trans}); m.t.links.new(m.b.outputs[0],x.inputs[1]); m.t.links.new(t.outputs[0],x.inputs[2]); m.t.links.new(x.outputs[0],m.out.inputs[0]); return m.m
def mesh(name,vs,fs,mats,mi=None,smooth=True):
    o=obj(name,[tuple(v) for v in vs],fs,None,smooth); mats=mats if isinstance(mats,list) else [mats]
    for m in mats: o.data.materials.append(m)
    if mi is not None: o.data.polygons.foreach_set('material_index',mi)
    return o
def scatter(src,P,rot,sc):
    """Thousands of copies that share one shape, so the memory stays small."""
    src.hide_render=True; src.location=(0,0,-50)
    me=D.meshes.new('pts'); me.from_pydata([tuple(p) for p in P],[],[])
    a=me.attributes.new('rot','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',np.asarray(rot,dtype=np.float32).ravel()); b=me.attributes.new('sc','FLOAT','POINT'); b.data.foreach_set('value',np.asarray(sc,dtype=np.float32))
    o=D.objects.new('scatter',me); C.scene.collection.objects.link(o); g=D.node_groups.new('g','GeometryNodeTree')
    g.interface.new_socket('G',in_out='INPUT',socket_type='NodeSocketGeometry'); g.interface.new_socket('G',in_out='OUTPUT',socket_type='NodeSocketGeometry')
    i=g.nodes.new('NodeGroupInput'); u=g.nodes.new('NodeGroupOutput'); ins=g.nodes.new('GeometryNodeInstanceOnPoints'); ob=g.nodes.new('GeometryNodeObjectInfo'); ob.inputs['Object'].default_value=src; ob.transform_space='ORIGINAL'
    r=g.nodes.new('GeometryNodeInputNamedAttribute'); r.data_type='FLOAT_VECTOR'; r.inputs['Name'].default_value='rot'; c=g.nodes.new('GeometryNodeInputNamedAttribute'); c.data_type='FLOAT'; c.inputs['Name'].default_value='sc'
    act=lambda n:next(x for x in n.outputs if x.enabled and x.name=='Attribute')
    L=g.links.new; L(i.outputs[0],ins.inputs['Points']); L(next(x for x in ob.outputs if x.name=='Geometry'),ins.inputs['Instance']); L(act(r),ins.inputs['Rotation']); L(act(c),ins.inputs['Scale']); L(ins.outputs[0],u.inputs[0])
    o.modifiers.new('g','NODES').node_group=g; return o
def spread(srcs,P,rot,sc):
    k=R.integers(0,len(srcs),len(P)); P=np.asarray(P);rot=np.asarray(rot);sc=np.asarray(sc)
    for i,q in enumerate(srcs):
        if (k==i).any(): scatter(q,P[k==i],rot[k==i],sc[k==i])
def blades(name,n,rad,hmin,hmax,w,lean,mat,seg=4,curl=.6):
    vs=[];fs=[]
    for _ in range(n):
        a=R.uniform(0,TAU); r=rad*math.sqrt(R.uniform()); x,y=r*math.cos(a),r*math.sin(a); h=R.uniform(hmin,hmax); d=R.uniform(0,TAU); L=R.uniform(.2,1)*lean*h; c=curl*R.uniform(.3,1); fx,fy=math.cos(d),math.sin(d); b=len(vs); ww=w*R.uniform(.7,1.2)
        for i in range(seg+1):
            t=i/seg; wd=ww*(1-t**2.2)/2+.0002; q=L*(t+c*t*t); z=h*(t-.35*c*lean*t*t)
            for sgn in(-1,1): vs.append((x+fx*q-fy*wd*sgn,y+fy*q+fx*wd*sgn,z))
        for i in range(seg): fs.append((b+2*i,b+2*i+1,b+2*i+3,b+2*i+2))
    return mesh(name,vs,fs,mat)
def leafshape(vs,fs,org,yaw,pitch,L,wd,bend=.6,fold=.2,n=8,m=4,roll=0,peak=.55):
    M=Matrix.Rotation(yaw,3,'Z')@Matrix.Rotation(-pitch,3,'Y')@Matrix.Rotation(roll,3,'X'); b=len(vs); org=Vector(org)
    for i in range(n+1):
        t=i/n; e=math.log(.5)/math.log(peak); ww=wd*max(0,math.sin(math.pi*t**e))**.75/2+.0004; a=bend*t
        x=L*t*math.cos(a*.6); z=-L*t*math.sin(a*.6)
        for j in range(m+1): u=-1+2*j/m; vs.append(org+M@Vector((x,u*ww,z+abs(u)*ww*fold)))
    for i in range(n):
        for j in range(m): q=b+i*(m+1)+j; fs.append((q,q+1,q+m+2,q+m+1))
# ---------- surfaces ----------
stu=N('stucco'); nn=stu.noise(1.3,6,.6,stu.coord('Object')); base=stu.mix(nn,hexc('#cfc8b8'),hexc('#d9d3c5'))
if dirty:
    gz=stu.n('ShaderNodeSeparateXYZ',{0:stu.coord('Object',(3,3,.5))}); base=stu.mix(stu.ramp(stu.noise(2.2,7,.7,stu.coord('Object',(2.6,2.6,.5))),[(.42,(0,0,0)),(.75,(.6,.6,.6))]),base,hexc('#6d6a58'))
stu.p(Base_Color=base,Roughness=.9); stu.bump(stu.noise(70,4,.6,stu.coord('Object')),.25,.004)
stone=N('stone'); v=stone.coord('Object'); oi=stone.n('ShaderNodeObjectInfo'); c=stone.mix(stone.noise(4,8,.65,v),hexc('#8d8879'),hexc('#b3ad9c')); c=stone.mix(stone.n('ShaderNodeMath',{0:oi.outputs['Random'],1:.35},operation='MULTIPLY'),c,hexc('#7f7b6d'))
if dirty: c=stone.mix(stone.ramp(stone.noise(3,7,.7,v),[(.4,(0,0,0)),(.66,(.85,.85,.85))]),c,hexc('#42452f'))
stone.p(Base_Color=c,Roughness=.82); stone.bump(stone.noise(40,6,.7,v),.35,.006)
soil=N('soil'); sv=soil.coord('Object'); soil.p(Base_Color=soil.ramp(soil.noise(30,6,.7,sv),[(.3,hexc('#1d130c')),(.7,hexc('#4a3322'))]),Roughness=.95); soil.bump(soil.noise(45,6,.75,sv),.9,.03)
under=N('under'); under.p(Base_Color=under.ramp(under.noise(6,5,.6,under.coord('Object')),[(.3,hexc('#2b4016' if not dirty else '#3b3219')),(.7,hexc('#3d5a20' if not dirty else '#6a5a30'))]),Roughness=1)
wd=wood('soffit','#5d3d22','#8a5f37','#a87a4c',.45,(1.2,14,14),dust=.35 if dirty else 0); teak=wood('teak','#6a4526','#936439','#b2834f',.5,(1.4,16,16),dust=.5 if dirty else 0)
black=plain('frame','#14181a',.35,.3); cush=fabric('cush','#c8c5b4' if not dirty else '#857f69'); pot=plain('pot','#3b4742',.55); bark=N('bark'); bv=bark.coord('Object'); wv=bark.n('ShaderNodeTexWave',{'Vector':bv,'Scale':2.6,'Distortion':1.5,'Detail':3},bands_direction='Z'); bark.p(Base_Color=bark.mix(wv.outputs[1],hexc('#857d6b'),hexc('#a39a86')),Roughness=.9); bark.bump(wv.outputs[1],.35,.02)
gl_=N('glass'); ly=gl_.n('ShaderNodeLayerWeight',{'Blend':.32}); tr_=gl_.n('ShaderNodeBsdfTransparent',{'Color':(.62,.7,.68,1)}); go_=gl_.n('ShaderNodeBsdfGlossy',{'Color':(.9,.95,.95,1),'Roughness':.02}); mg=gl_.n('ShaderNodeMixShader',{0:gl_.n('ShaderNodeMath',{0:ly.outputs[1],1:.16},operation='ADD',use_clamp=True),1:tr_,2:go_}); gl_.t.links.new(mg.outputs[0],gl_.out.inputs[0]); glass=gl_.m; roomw=plain('roomw','#cbbd9f',.9)
Gs=[(0,'#31501f'),(.5,'#436826'),(1,'#57792f')] if not dirty else [(0,'#4f6a2a'),(.5,'#748038'),(.8,'#a3975a'),(1,'#5c7a30')]
lawnA=foliage('lawnA',Gs,.35,.5); lawnB=foliage('lawnB',[(0,'#5b7e38'),(.5,'#769847'),(1,'#8fab57')],.38,.5)
dry=foliage('dry',[(0,'#8a7443'),(.5,'#a8925c'),(1,'#6e5a33')],.3,.7); weed=foliage('weed',[(0,'#3c5a1f'),(1,'#7f9440')],.35,.5)
clusia=foliage('clusia',[(0,'#1d4020'),(.6,'#2f5e2a'),(1,'#4e8338')] if not dirty else [(0,'#33401d'),(.6,'#58602c'),(.9,'#7a6d36'),(1,'#7d5c30')],.26,.38,gloss=.35)
trop=foliage('trop',[(0,'#1f4a24'),(1,'#3f7a34')] if not dirty else [(0,'#4b5526'),(.7,'#77723a'),(1,'#8a6d3c')],.32,.3,gloss=.5)
palmg=foliage('palmg',[(0,'#2b5624'),(1,'#4f7f33')] if not dirty else [(0,'#4a5c2a'),(1,'#7a7d3f')],.34,.38); lir=foliage('lir',[(0,'#23491f'),(1,'#4d7d35')],.3,.4)
agave=foliage('agave',[(0,'#56786a'),(1,'#7d9c86')],.08,.5); boug=foliage('boug',[(0,'#a91454'),(.5,'#d42a73'),(1,'#ec5a98')],.45,.6); shaft=plain('shaft','#5f8a3f',.35)
canopy=foliage('canopy',[(0,'#1f3f1d'),(1,'#466f30')] if not dirty else [(0,'#39451f'),(1,'#5f6b33')],.3,.5)
# ---------- ground ----------
LX0,LX1,LY0,LY1=-4.2,2.9,-9.0,6.0
box((60,60,.02),(0,5,-.06),under.m,0); box((LX1-LX0,LY1-LY0,.05),((LX0+LX1)/2,(LY0+LY1)/2,-.02),under.m,0)
def bed(x0,x1,y0,y1,h=.07):
    n=int((y1-y0)/.09); m=int((x1-x0)/.09); vs=[];fs=[]
    for i in range(n+1):
        for j in range(m+1): x=x0+(x1-x0)*j/m;y=y0+(y1-y0)*i/n; e=min(j,m-j)/m*2; vs.append((x,y,h*min(1,e*5)+.035*noise.noise(Vector((x*3,y*3,0)))+.02*noise.noise(Vector((x*11,y*11,0)))))
    for i in range(n):
        for j in range(m): q=i*(m+1)+j; fs.append((q,q+1,q+m+2,q+m+1))
    mesh('bed',vs,fs,soil.m)
bed(-6.2,LX0,LY0,8.5); bed(3.95,5.75,LY0,6.0)
# mulch pieces
chipm=foliage('chips',[(0,'#22160e'),(.6,'#3f2b1d'),(1,'#5f452d')],.0,.9,gloss=.1); chip=box((.06,.018,.008),(0,0,0),chipm,.002,seg=1)
n=15000; side=R.random(n)<.5; px=np.where(side,R.uniform(-6.1,-4.25,n),R.uniform(4.0,5.7,n)); py=R.uniform(-5.5,6,n); scatter(chip,np.c_[px,py,np.full(n,.085)+R.uniform(0,.025,n)],np.c_[R.uniform(-.4,.4,n),R.uniform(-.4,.4,n),R.uniform(0,TAU,n)],R.uniform(.5,1.4,n))
# ---------- lawn ----------
mow=.59
def strip(x): return np.floor((x-LX0)/mow).astype(int)%2
if not dirty:
    near=[blades(f'tA{i}',30,.045,.026,.046,.0062,.5,lawnA) for i in range(4)]; nearB=[blades(f'tB{i}',30,.045,.026,.046,.0062,.5,lawnB) for i in range(4)]
    dens=620; ny=int((LX1-LX0)*(LY1+6.5)*dens); x=R.uniform(LX0+.02,LX1-.015,ny); y=-6.5+(LY1+6.5)*R.random(ny)
    keep=R.random(ny)<np.clip(1.15-(y+6.5)/22,.45,1); x,y=x[keep],y[keep]; st=strip(x)
    for which,src in((0,near),(1,nearB)):
        q=st==which; k=q.sum(); lean=.55 if which else -.5
        spread(src,np.c_[x[q],y[q],np.zeros(k)],np.c_[np.full(k,-lean)+R.normal(0,.13,k),R.normal(0,.13,k),np.zeros(k)+R.normal(0,.25,k)+R.integers(0,4,k)*0],R.uniform(.85,1.2,k)*(1+.25*(y[q]+6.5)/12))
else:
    tall=[blades(f'tT{i}',34,.07,.10,.34,.007,.75,lawnA,6,1.1) for i in range(5)]; thatch=[blades(f'tD{i}',26,.08,.05,.2,.006,1.1,dry,5,1.1) for i in range(3)]
    ny=int((LX1-LX0+.9)*(LY1+6.5)*330); x=R.uniform(LX0-.35,LX1+.55,ny); y=R.uniform(-6.5,LY1+.3,ny)
    f=np.array([noise.noise(Vector((a*.7,b*.7,0)))+.5*noise.noise(Vector((a*2.1,b*2.1,4))) for a,b in zip(x,y)]); edge=(x>LX1)|(x<LX0); q=(f>-.28)&(~edge|(R.random(ny)<.55)); k=q.sum()
    spread(tall,np.c_[x[q],y[q],np.zeros(k)],np.c_[R.normal(0,.22,k),R.normal(0,.22,k),R.uniform(0,TAU,k)],np.clip(.75+f[q]*.95+R.normal(0,.15,k),.35,1.75))
    q=R.random(ny)<np.where(f<-.05,.9,.25); k=q.sum(); spread(thatch,np.c_[x[q],y[q],np.zeros(k)],np.c_[R.normal(0,.2,k),R.normal(0,.2,k),R.uniform(0,TAU,k)],R.uniform(.6,1.3,k))
    # broad-leaf weeds and seed heads
    ws=[]
    for i in range(3):
        vs=[];fs=[]
        for k in range(11): leafshape(vs,fs,(0,0,.02+.02*k),k*2.4,R.uniform(.5,1.2),R.uniform(.16,.34),R.uniform(.05,.09),1.2)
        ws.append(mesh('weed',vs,fs,weed))
    k=260; spread(ws,np.c_[R.uniform(LX0,LX1,k),R.uniform(-5.8,6,k),np.zeros(k)],np.c_[np.zeros((k,2)),R.uniform(0,TAU,k)],R.uniform(.45,1.05,k))
    vs=[];fs=[]
    for i in range(9):
        a=R.uniform(0,TAU);l=R.uniform(.1,.25);h=R.uniform(.5,.8)
        for j in range(7): t=j/6; rr=.0018 if t<.75 else .008; c=(l*t*t*math.cos(a),l*t*t*math.sin(a),h*t); b=len(vs); vs+=[(c[0]+rr,c[1],c[2]),(c[0]-rr,c[1]+rr,c[2]),(c[0]-rr,c[1]-rr,c[2])]; fs+=[(b-3+u,b-3+(u+1)%3,b+(u+1)%3,b+u) for u in range(3)] if j else []
    sh=mesh('seed',vs,fs,dry); k=420; scatter(sh,np.c_[R.uniform(LX0,LX1,k),R.uniform(-5.6,6,k),np.zeros(k)],np.c_[R.normal(0,.1,(k,2)),R.uniform(0,TAU,k)],R.uniform(.5,1.1,k))
# ---------- stepping path ----------
y=-7.6; i=0
while y<5.9:
    L=.86+.05*math.sin(i*2.1); box((.86,L,.07),(3.43+.012*math.sin(i*5),y+L/2,.012+.004*math.sin(i*3)),stone.m,.016,rot=(0,0,.008*math.sin(i*7))); y+=L+.085; i+=1
box((1.06,LY1-LY0,.05),(3.43,(LY0+LY1)/2,-.018),soil.m,0)
gt=blades('joint',18,.03,.02,.05,.005,.6,lir if not dirty else lawnA); k=2600; yy=R.uniform(-7,6,k); e=R.random(k)<.5; scatter(gt,np.c_[np.where(e,R.uniform(2.92,2.99,k),R.uniform(3.88,3.95,k)),yy,np.zeros(k)],np.c_[np.zeros((k,2)),R.uniform(0,TAU,k)],R.uniform(.7,1.3,k)*(3 if dirty else 1))
if dirty: k=900; scatter(blades('joint2',20,.05,.06,.2,.006,.9,lawnA),np.c_[R.uniform(2.95,3.95,k),np.round(R.uniform(-7,6,k)/.94)*.94+R.normal(0,.03,k)-.06,np.full(k,.02)],np.c_[np.zeros((k,2)),R.uniform(0,TAU,k)],R.uniform(.5,1.3,k))
# ---------- garden wall ----------
box((.2,16,2.15),(5.9,-1.6,1.07),stu.m,.02); box((.3,16,.07),(5.9,-1.6,2.18),stone.m,.01)
# ---------- terrace and house ----------
ty0,ty1,hx0,hx1,hy=6.0,8.9,-3.6,6.4,8.9
for a in range(9):
    for b in range(3): box((1.17,.94,.1),(hx0+.6+a*1.2,ty0+.49+b*.97,.03),stone.m,.01)
box((hx1-hx0+.8,ty1-ty0,.08),((hx0+hx1)/2+.3,(ty0+ty1)/2,-.01),soil.m,0)
Hh=2.95; gl=(-2.5,3.3)
for a,b in((hx0,gl[0]),(gl[1],hx1)): box((b-a,.24,Hh),((a+b)/2,hy+.14,Hh/2),stu.m,.0)
box((gl[1]-gl[0],.24,Hh-2.5),((gl[0]+gl[1])/2,hy+.14,(Hh+2.5)/2),stu.m,0)
box((7,.1,3),(.4,hy+4,1.5),roomw,0); box((.1,4,3),(-3.1,hy+2,1.5),roomw,0); box((.1,4,3),(3.9,hy+2,1.5),roomw,0); box((7,4,.05),(.4,hy+2.1,.02),teak,0); box((7,4,.05),(.4,hy+2.2,2.72),roomw,0)
box((2.4,.9,.5),(-.3,hy+2.6,.35),cush,.1); box((2.4,.25,.9),(-.3,hy+3.05,.5),cush,.1); box((1.7,.03,1.1),(-.2,hy+3.92,1.75),plain('art','#33604f',.7),0)
area((.4,hy+1.9,2.62),(.4,hy+1.9,0),(3,2),{'clean':60,'dirty':5,'night':210}[mode],'#ffcf94')
dr=plain('drapes','#d6cdb8' if not dirty else '#8c8570',.95)
for c0 in(-2.25,3.05):
    for k in range(9): cyl(.045,2.4,(c0-.24+k*.06,hy+.3,1.25),dr,n=12)
box((hx1-hx0+.9,4.2,.2),((hx0+hx1)/2+.1,hy+.15-.35,Hh+.13),stu.m,.015); box((hx1-hx0+.75,1.75,.03),((hx0+hx1)/2+.1,hy-1.05,Hh+.015),wd,.004)
for k in range(13): box((hx1-hx0+.75,.006,.006),((hx0+hx1)/2+.1,hy-1.85+k*.14,Hh-.002),black,0)
box((gl[1]-gl[0],.004,2.46),((gl[0]+gl[1])/2,hy-.0,1.27),glass,0)
for x in(-2.5,-1.05,.4,1.85,3.3): box((.06,.09,2.5),(x,hy-.02,1.27),black,.004)
for z in(.05,2.5): box((gl[1]-gl[0]+.06,.09,.06),((gl[0]+gl[1])/2,hy-.02,z),black,.004)
if not dirty and not night:
    cm=plain('drapes','#b9b5a6',.9)
for x in(-3.3,6.1): box((.16,.16,Hh),(x,7.25,Hh/2),stu.m,.01)
# lounge chairs and table
def chair(cx,cy,rz):
    M=Matrix.Translation((cx,cy,.08))@Matrix.Rotation(rz,4,'Z')
    def put(o): o.matrix_world=M@Matrix.Translation(o.location)@o.rotation_euler.to_matrix().to_4x4(); return o
    for x in(-.34,.34):
        put(box((.05,.72,.05),(x,0,.3),teak,.008)); put(box((.05,.05,.6),(x,-.34,.3),teak,.008)); put(box((.05,.05,.3),(x,.34,.15),teak,.008)); put(box((.07,.74,.03),(x,0,.6),teak,.008))
    put(box((.68,.7,.03),(0,0,.3),teak,.005)); put(soft((.64,.66,.15),(0,-.02,.39),cush,power=5,wob=.006,seed=3)); put(soft((.64,.16,.5),(0,.3,.66),cush,rot=(math.radians(-16),0,0),power=5,wob=.006,seed=5))
if not dirty:
    chair(-1.55,7.2,math.pi+.0-.35+math.pi); chair(.0,7.35,math.pi+.3+math.pi); cyl(.3,.04,(-.78,6.95,.5),teak); cyl(.03,.42,(-.78,6.95,.29),black); cyl(.18,.02,(-.78,6.95,.09),black)
else:
    chair(-1.75,7.35,.9); chair(.3,7.5,-1.1)
def potted(x,y,h,r,src,sc,rot=(0,0,0)):
    lathe([(.0001,0),(r*.72,0),(r*.78,.02),(r,h-.03),(r,h),(r-.03,h),(r-.05,h-.06),(.0001,h-.06)],(x,y,.08),pot,rot=rot)
    if src: scatter(src,[(x,y,.08+h-.06)],[(0,0,R.uniform(0,6))],[sc])
# ---------- outdoor air unit (only for its own pictures) ----------
unit=cam in('unit','gauges')
if unit:
    from equipo import condenser,gauges
    box((1.02,1.02,.1),(4.86,-.62,.06),stone.m,.015); condenser((4.86,-.62,.118),math.radians(-90))
# ---------- plants ----------
def rosette():
    vs=[];fs=[]
    for k in range(7): leafshape(vs,fs,(0,0,0),k*2.4,.35+.12*k,.062+.01*(k%3),.042,.5,.15,5,2,peak=.66)
    return mesh('cl',vs,fs,clusia)
ros=[rosette() for _ in range(3)]
def hedge(x0,x1,y0,y1,z1,n):
    cx,cy=(x0+x1)/2,(y0+y1)/2; core=box((x1-x0-.16,y1-y0-.16,z1-.1),(cx,cy,z1/2),under.m,.05)
    A=[(y1-y0)*z1,(x1-x0)*(y1-y0),(x1-x0)*z1]; k=R.choice(3,n,p=np.array(A)/sum(A)); u,w=R.random(n),R.random(n); P=np.zeros((n,3)); ro=np.zeros((n,3)); amp=.05 if not dirty else .24
    face=x1 if x1<0 else x0; sg=1 if x1<0 else -1
    for i in range(n):
        if k[i]==0: p=(face,y0+(y1-y0)*u[i],z1*w[i]); nrm=Vector((sg,0,.25))
        elif k[i]==1: p=(x0+(x1-x0)*u[i],y0+(y1-y0)*w[i],z1); nrm=Vector((0,0,1))
        else: p=(x0+(x1-x0)*u[i],y0,z1*w[i]); nrm=Vector((0,-1,.2))
        d=amp*(noise.noise(Vector(p)*(2.2 if not dirty else 1.3))+.5*noise.noise(Vector(p)*6))+R.uniform(-.06,.015)+(max(0,R.normal(-.1,.16)) if dirty else 0)
        nrm=(nrm.normalized()+Vector(R.normal(0,.38,3))).normalized(); P[i]=Vector(p)+nrm*d; e=nrm.to_track_quat('Z','Y').to_euler(); ro[i]=(e.x,e.y,e.z)
    spread(ros,P,ro,R.uniform(.8,1.35,n))
hedge(-6.15,-5.35,-5.5,8.2,1.95,26000)
# edging plants
tuft=[blades(f'lir{i}',46,.06,.2,.34,.008,1.0,lir if not dirty else dry,7,1.2) for i in range(3)]
ys=np.arange(-5.2,8,.34 if not dirty else .8); k=len(ys); spread(tuft,np.c_[-4.5+R.normal(0,.03,k),ys,np.full(k,.05)],np.c_[np.zeros((k,2)),R.uniform(0,TAU,k)],R.uniform(.85,1.15,k))
ys=np.arange(-5.2,5.8,.34 if not dirty else .9); k=len(ys); spread(tuft,np.c_[4.22+R.normal(0,.03,k),ys,np.full(k,.05)],np.c_[np.zeros((k,2)),R.uniform(0,TAU,k)],R.uniform(.85,1.15,k))
def agv():
    vs=[];fs=[]
    for k in range(34): t=k/34; leafshape(vs,fs,(0,0,.04+.06*t),k*2.39996,.25+1.15*t,.5-.14*t,.105,-.25,.55,9,4,peak=.42)
    o=mesh('agave',vs,fs,agave); o.modifiers.new('so','SOLIDIFY').thickness=.008; return o
ag=agv()
if unit: scatter(ag,[(4.85,1.5,.06),(4.85,4.1,.06),(4.9,-2.2,.06)],[(0,0,i) for i in range(3)],[1.1,.95,.9])
elif not dirty: scatter(ag,[(4.85,-1.15,.06),(4.9,1.5,.06),(4.85,4.1,.06),(-4.95,-2.4,.06),(-4.95,1.2,.06),(-4.95,4.7,.06)],[(0,0,i) for i in range(6)],[1,1.1,.95,.85,.95,.9])
else: scatter(ag,[(4.85,1.5,.06),(-4.95,1.2,.06)],[(.2,0,1),(0,.2,2)],[.8,.7])
def strel(n,hh):
    vs=[];fs=[]
    for k in range(n):
        a=k*2.4+R.uniform(-.3,.3); h=hh*R.uniform(.5,1); lean=R.uniform(.1,.42) if not dirty else R.uniform(.25,.8); tip=Vector((math.cos(a)*lean*h,math.sin(a)*lean*h,h)); b=len(vs)
        for i in range(6):
            t=i/5; c=Vector((tip.x*t*t,tip.y*t*t,h*t)); r=.016*(1-.5*t)
            for j in range(5): an=TAU*j/5; vs.append((c.x+r*math.cos(an),c.y+r*math.sin(an),c.z))
        for i in range(5):
            for j in range(5): fs.append((b+i*5+j,b+i*5+(j+1)%5,b+(i+1)*5+(j+1)%5,b+(i+1)*5+j))
        leafshape(vs,fs,tip,a,R.uniform(.55,1.15),hh*R.uniform(.42,.55),hh*.25,1.1 if not dirty else 2.1,.35,14,6,peak=.45)
    return mesh('strel',vs,fs,trop)
sts=[strel(15,1.25),strel(17,1.5),strel(13,1.1)]
P=[(5.25,-3.1,.05),(5.3,.2 if not unit else .75,.05),(5.3,2.9,.05),(5.25,5.3,.05),(-4.95,6.9,.05),(-4.95,-4.3,.05)]; spread(sts,P,[(0,0,i*1.7) for i in range(6)],[1,1.1,1,1.25,1.3,.9])
potted(2.35,6.5,.46,.25,sts[0] if not dirty else None,.8,(0,0,0) if not dirty else (0,1.5,.5)); potted(-3.0,8.25,.52,.28,sts[1],.85)
# bougainvillea over the wall
def bract():
    vs=[];fs=[]
    for c in range(5):
        o=Vector(R.normal(0,.035,3)); y0=R.uniform(0,6)
        for k in range(3): leafshape(vs,fs,o,y0+k*2.1,R.uniform(.3,.9),.04,.03,.3,.3,4,2)
    return mesh('br',vs,fs,boug)
def sprig():
    vs=[];fs=[]
    for c in range(7): leafshape(vs,fs,R.normal(0,.04,3),R.uniform(0,6),R.uniform(-.2,.9),.055,.034,.4,.2,4,2)
    return mesh('sp',vs,fs,clusia)
brs=[bract() for _ in range(3)]; sps=[sprig() for _ in range(3)]
def mound(cx,cy,cz,rx,ry,rz,n,f):
    P=[];ro=[]
    while len(P)<n:
        d=Vector(R.normal(0,1,3)).normalized()
        if d.x>.35 and cx>0: continue
        q=1+.24*noise.noise(d*2.3+Vector((cy,0,0)))+.12*noise.noise(d*6+Vector((cy,1,0))); k=R.uniform(.72,1.05)*q; p=Vector((cx+d.x*rx*k,cy+d.y*ry*k,cz+d.z*rz*k-.25*abs(d.y)))
        if p.z<.25: continue
        e=(d+Vector(R.normal(0,.5,3))).to_track_quat('Z','Y').to_euler(); P.append(p); ro.append((e.x,e.y,e.z))
    P=np.array([tuple(p) for p in P]); ro=np.array(ro); m=R.random(n)<f
    if m.any(): spread(brs,P[m],ro[m],R.uniform(.9,1.6,m.sum()))
    spread(sps,P[~m],ro[~m],R.uniform(.9,1.6,(~m).sum()))
if not dirty:
    for cy,sz,n in((-2.1,1.0,7000),(1.55,1.15,9000),(4.5,1.0,7000)): mound(5.7,cy,2.0,.6*sz,1.25*sz,.62*sz,n,.66)
else:
    for cy,sz,n in((-2.1,1.25,3000),(1.55,1.5,4200),(4.5,1.2,3000)): mound(5.7,cy,2.1,.8*sz,1.3*sz,.8*sz,n,.05)
# ---------- palms ----------
def frond(L,droop,seed,mat,gap=0):
    vs=[];fs=[]; rr=np.random.default_rng(seed); n=58; pts=[]
    for i in range(n+1):
        t=i/n; a=droop*t**1.5; pts.append((t,a))
    x=z=0; prev=0; cur=[]
    for t,a in pts: ds=L/n; x+=ds*math.cos(a-.35); z-=ds*math.sin(a-.35); cur.append(Vector((x,0,z)))
    b=len(vs)
    for i,c in enumerate(cur):
        r=.022*(1-i/n)+.003
        for j in range(5): an=TAU*j/5; vs.append((c.x,c.y+r*math.cos(an),c.z+r*math.sin(an)))
    for i in range(n):
        for j in range(5): fs.append((b+i*5+j,b+i*5+(j+1)%5,b+(i+1)*5+(j+1)%5,b+(i+1)*5+j))
    for i in range(6,n):
        t=i/n
        for sgn in(-1,1):
            if rr.random()<gap: continue
            l=L*.27*math.sin(math.pi*min(1,.18+t*.8))**.7*rr.uniform(.85,1.1); leafshape(vs,fs,cur[i],sgn*(1.25-.55*t+rr.uniform(-.1,.1)),-pts[i][1]*.6+rr.uniform(-.15,.35),l,.042,1.3+rr.uniform(0,.6),.5,6,2,peak=.35)
    return mesh('frond',vs,fs,mat)
frs=[frond(2.6,1.5,1,palmg),frond(2.7,1.9,2,palmg),frond(2.4,1.2,3,palmg)]; deads=[frond(1.9+.25*i,.9+.3*i,4+i,dry,.35) for i in range(3)] if dirty else None
def palm(x,y,h,sc=1,lean=.25,sd=0):
    rr=np.random.default_rng(sd); pts=[(x+lean*(k/5)**2,y,h*k/5) for k in range(6)]; tube(pts,.15*sc,bark.m,[1.35,1.0,.95,.95,.9,.85]); top=Vector(pts[-1]); tube([top-Vector((0,0,.05)),top+Vector((0,0,.5*sc)),top+Vector((0,0,1.0*sc))],.13*sc,shaft,[1.05,.95,.4])
    c=top+Vector((0,0,.92*sc)); n=17 if not dirty else 11; P=[];ro=[]
    for k in range(n): P.append(c); ro.append((0,-1.05+1.25*(k/n)+rr.uniform(-.08,.08),k*2.39996+rr.uniform(-.15,.15)))
    spread(frs,P,ro,rr.uniform(.9,1.08,n)*sc)
    if dirty: spread(deads,[c-Vector((0,0,rr.uniform(.3,.6))) for _ in range(6)],[(rr.normal(0,.3),rr.uniform(.55,1.15),k*1.05+rr.uniform(-.4,.4)) for k in range(6)],rr.uniform(.6,1.0,6)*sc)
palm(-4.75,3.1,3.5,1.0,.35,1); palm(-5.0,8.1,4.9,1.1,-.2,2); palm(7.4,6.5,5.4,1.15,-.3,3); palm(3.2,13,5.8,1.2,.4,4); palm(-9,11,5.2,1.1,.2,5)
if dirty:
    for (x,y,rz) in((-1.9,-1.2,.5),(1.4,1.2,2.3),(-.4,3.6,4.0),(3.1,-2.2,1.4)): scatter(frond(2.1,.8,int(rz*10),dry,.2),[(x,y,.3)],[(1.45,-.3,rz)],[.9])
    vs=[];fs=[]; leafshape(vs,fs,(0,0,0),0,0,.11,.05,.9,.5); fl=mesh('fl',vs,fs,dry); k=2400; x=R.uniform(-4,6,k); scatter(fl,np.c_[x,R.uniform(-6,8.8,k),np.where(x>2.9,.07,R.uniform(.05,.2,k))],np.c_[R.normal(0,.5,(k,2)),R.uniform(0,TAU,k)],R.uniform(.6,1.5,k))
# trees beyond the fence
def clump():
    vs=[];fs=[]
    for c in range(40): leafshape(vs,fs,R.normal(0,.13,3),R.uniform(0,6),R.uniform(-.6,1.1),.15,.07,.7,.2,4,2)
    return mesh('can',vs,fs,canopy)
cls=[clump() for _ in range(3)]
def tree(cx,cy,cz,r,n):
    P=[];ro=[]
    for _ in range(n):
        d=Vector(R.normal(0,1,3)).normalized(); d.z=abs(d.z)*.95-.12; q=r*(1+.38*noise.noise(d*1.9+Vector((cx,cy,0)))+.16*noise.noise(d*5+Vector((cx,0,0))))*R.uniform(.82,1.02); P.append((cx+d.x*q*1.25,cy+d.y*q,cz+d.z*q*.8)); e=d.to_track_quat('Z','Y').to_euler(); ro.append((e.x,e.y,e.z))
    spread(cls,P,ro,R.uniform(.9,1.9,n))
for a in((-10.5,7,1.2,3.1,1900),(-8.5,16,1.5,3.7,1900),(-2,21,1.4,3.9,1700),(9.8,12,1.4,3.6,1700),(9.6,1,.8,2.6,1300),(6,20,1.4,4,1500),(-7,-17,1,4.2,700),(0,-19,1,4.4,700),(7,-17,1,4.2,700)): tree(*a)
# ---------- light ----------
w=D.worlds.new('w'); C.scene.world=w; w.use_nodes=True; nt=w.node_tree; bg=next(n for n in nt.nodes if n.type=='BACKGROUND')
if night:
    gr=nt.nodes.new('ShaderNodeValToRGB'); tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'],sp.inputs[0]); nt.links.new(sp.outputs[2],gr.inputs[0]); e=gr.color_ramp.elements; e[0].position=0; e[0].color=hexc('#c77a5a'); e[1].position=.6; e[1].color=hexc('#14284a'); x=e.new(.16); x.color=hexc('#5b5c86'); nt.links.new(gr.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=1.15
    def spot(loc,tg,en,ang=70,col='#ffc98a'):
        l=D.lights.new('sp','SPOT'); l.energy=en; l.spot_size=math.radians(ang); l.spot_blend=.7; l.color=hexc(col)[:3]; l.shadow_soft_size=.05; o=D.objects.new('sp',l); o.location=loc; o.rotation_euler=(Vector(tg)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); C.scene.collection.objects.link(o)
    for p in((-3.95,2.3,.15,-4.5,3.1,4.6,900),(-4.3,7.0,.15,-5.1,8.1,6,1100),(4.1,.3,.15,5.8,1.5,2.5,190),(4.1,-3.2,.15,5.8,-2.1,2.5,190),(4.1,3.2,.15,5.8,4.5,2.5,190),(-4.35,-4.3,.12,-5.9,-4.0,1.6,90),(-4.35,-.7,.12,-5.9,-.4,1.6,90),(-4.35,2.6,.12,-5.9,2.9,1.6,90),(-4.35,6,.12,-5.9,6.2,1.6,90),(5.2,7.4,.15,6.9,6.5,6,700)): spot(p[:3],p[3:6],p[6],95,'#ffc98a' if p[0]<4 or p[0]>5 else '#ffe9d2')
    l=sun((0,0,0),.22,6,'#8fa8d8'); l.rotation_euler=(Vector((0,0,0))-Vector((-.3,-.5,.8))).to_track_quat('-Z','Y').to_euler()
    lamp=plain('lamp','#14181a',.4)
    for y in(-3.6,-1.2,1.2,3.6,5.6): cyl(.018,.42,(4.02,y,.25),lamp); cyl(.075,.02,(4.02,y,.47),lamp); spot((4.02,y,.45),(3.3,y,0),55,140)
    area((.4,8.5,2.85),(.4,7.2,0),(8,.3),130,'#ffc98a')
else:
    sk=nt.nodes.new('ShaderNodeTexSky')
    try: sk.sky_type='MULTIPLE_SCATTERING'
    except Exception: pass
    sk.sun_disc=False; sk.sun_elevation=math.radians(38 if not dirty else 50); sk.sun_rotation=math.radians(-75)
    for a,v in(('dust_density',.6),('aerosol_density',.6 if not dirty else 3)):
        try: setattr(sk,a,v)
        except Exception: pass
    nt.links.new(sk.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.22 if not dirty else .17
    if not dirty:
        tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.3,1.3,4.6); nt.links.new(tc.outputs['Generated'],mp.inputs[0]); nz=nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=2.3; nz.inputs['Detail'].default_value=9; nz.inputs['Roughness'].default_value=.58; nt.links.new(mp.outputs[0],nz.inputs['Vector']); rp=nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(nz.outputs[0],rp.inputs[0]); rp.color_ramp.elements[0].position=.5; rp.color_ramp.elements[1].position=.74; rp.color_ramp.elements[1].color=(.75,.75,.75,1)
        mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; ii=[i for i in mx.inputs if i.type=='RGBA']; nt.links.new(rp.outputs[0],mx.inputs[0]); nt.links.new(sk.outputs[0],ii[0]); ii[1].default_value=(8.6,8.1,7.4,1); nt.links.new(next(o for o in mx.outputs if o.type=='RGBA'),bg.inputs[0])
    if dirty:
        mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; ii=[i for i in mx.inputs if i.type=='RGBA']; mx.inputs[0].default_value=.88; nt.links.new(sk.outputs[0],ii[0]); ii[1].default_value=(5.2,5.35,5.3,1); nt.links.new(next(o for o in mx.outputs if o.type=='RGBA'),bg.inputs[0])
    l=sun((0,0,0),4.9 if not dirty else .9,.7 if not dirty else 12,'#ffe2b4' if not dirty else '#e9e6da'); l.rotation_euler=(Vector((0,0,0))-Vector((-.62,-.42,.72) if cam!='hedge' else (.75,-.35,.62))).to_track_quat('-Z','Y').to_euler()
if cam=='main': camera((-.45,-6.6,1.72),(-.45,6,1.72),24,shift=(.0,-.02))
elif cam=='path': camera((1.15,-4.6,1.5),(4.75,3.4,.78),30)
elif cam=='unit': camera((2.55,-2.35,1.3),(4.75,-.5,.66),36,8,(4.5,-.7,.6))
elif cam=='edge': camera((2.2,-2.9,.42),(3.3,1.6,.12),42,3.2,(2.95,-1.2,.05))
elif cam=='hedge': camera((-2.9,-2.2,1.45),(-5.5,1.5,1.0),38,4,(-5.1,.6,1))
elif cam=='palm': camera((-2.6,-.2,1.0),(-4.55,3.2,4.2),27)
elif cam=='bed': camera((3.1,-2.9,1.2),(5.3,1.4,.95),40,4,(4.85,-.9,.5))
render(out,W,H,S,(.2 if not dirty else .55) if not night else 1.0)
