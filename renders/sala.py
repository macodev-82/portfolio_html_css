import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib import *
mode=sys.argv[1]; W,H,S=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); out=sys.argv[5]; cam=sys.argv[6] if len(sys.argv)>6 else 'main'
dirty=mode=='dirty'; empty=mode=='empty'
reset()
# --- materials
wm=N('wall'); nn=wm.noise(2.2,5,.6,wm.coord('Object')); base=wm.mix(nn,hexc('#c9cec8'),hexc('#d2d6d0'))
if dirty: base=wm.mix(wm.ramp(wm.noise(1.1,6,.65,wm.coord('Object')),[(.4,(0,0,0)),(.78,(.34,.34,.34))]),base,hexc('#8f897a'))
wm.p(Base_Color=base,Roughness=.85); wm.bump(wm.noise(140,3,.5,wm.coord('Object')),.05,.002); wall=wm.m
trim=plain('trim','#dfe2dd' if not dirty else '#bdbbb0',.45)
floor=wood('oak','#7a5332','#a87a4e','#c79b6c',.36,tone=True,dust=.72 if dirty else 0)
walnut=wood('walnut','#2f1d12','#51341f','#6d4a2e',.38,(1.4,16,16),dust=.55 if dirty else 0)
linen=fabric('linen','#c9c3b4' if not dirty else '#aca592'); teal=fabric('teal','#1f5a5c'); sage=fabric('sage','#8fa79c'); sand=fabric('sand','#d9c9a6'); ochre=fabric('ochre','#b98a3c')
brass=plain('brass','#b08d4c',.24,1); black=plain('black','#15191a',.4); cer=plain('ceramic','#e3ddd0',.55); cer2=plain('ceramic2','#2c4f50',.28,Coat_Weight=.6)
green=leafmat('leafs','#1e4226','#4a7a3c') if not dirty else leafmat('leafs','#4b4a26','#74693a')
# --- room
X0,X1,Y0,Y1,Z=-3.3,3.5,-4.8,3.0,2.95
planks(X0,X1,Y0,Y1,.145,1.5,floor,axis='y'); box((X1-X0+.6,Y1-Y0+.6,.02),((X0+X1)/2,(Y0+Y1)/2,-.016),plain('gap','#2a1b10',.9),0)
box((X1-X0+.4,.12,Z),((X0+X1)/2,Y1+.06,Z/2),wall,0)
box((.12,Y1-Y0,Z),(X1+.06,(Y0+Y1)/2,Z/2),wall,0); box((X1-X0+.4,Y1-Y0,.1),((X0+X1)/2,(Y0+Y1)/2,Z+.05),plain('ceil','#dcdedb',.9),0)
box((X1-X0,.12,Z),((X0+X1)/2,Y0-.06,Z/2),wall,0)
# left wall with two tall windows
wins=[(-2.6,-.35),(.25,2.3)]; zt=2.62; zb=.12; prev=Y0
for a,b in wins: box((.14,a-prev,Z),(X0-.07,(a+prev)/2,Z/2),wall,0); box((.14,b-a,Z-zt),(X0-.07,(a+b)/2,(Z+zt)/2),wall,0); box((.14,b-a,zb),(X0-.07,(a+b)/2,zb/2),wall,0); prev=b
box((.14,Y1-prev,Z),(X0-.07,(Y1+prev)/2,Z/2),wall,0)
glass=N('glass'); glass.t.links.new(glass.mix(0,(1,1,1,1),(1,1,1,1)),glass.b.inputs['Base Color'])
for a,b in wins:
    for y in (a+.03,(a+b)/2,b-.03): box((.07,.055,zt-zb),(X0-.06,y,(zt+zb)/2),black,.006)
    for z in (zb+.03,zt-.03,1.75): box((.07,b-a,.05),(X0-.06,(a+b)/2,z),black,.006)
gm=N('garden'); gz=gm.n('ShaderNodeSeparateXYZ',{0:gm.coord('Generated')}); gn=gm.noise(6,3,.5,gm.coord('Generated',(1,2.2,1))); gs=gm.n('ShaderNodeMath',{0:gz.outputs[2],1:gm.n('ShaderNodeMath',{0:gn,1:.5},operation='MULTIPLY')},operation='ADD')
gc=gm.ramp(gs,[(.3,hexc('#5f7a52')),(.52,hexc('#7f9a6c')),(.62,hexc('#a9bda0')),(.74,hexc('#cfe0e6')),(1,hexc('#dbe8ee'))]); em=gm.n('ShaderNodeEmission',{0:gc,1:1.55 if not dirty else .75}); gm.t.links.new(em.outputs[0],gm.out.inputs[0])
g_=box((.02,16,6),(X0-4,-.5,2),gm.m,0); g_.visible_shadow=False; g_.visible_diffuse=False
# mouldings on the back wall
def frame(x0,x1,z0,z1,y=Y1-.008):
    for (sx,sz,x,z) in ((x1-x0,.03,(x0+x1)/2,z0),(x1-x0,.03,(x0+x1)/2,z1),(.03,z1-z0,x0,(z0+z1)/2),(.03,z1-z0,x1,(z0+z1)/2)): box((sx+.03 if sx>.03 else sx,.022,sz),(x,y,z),wallp,.008)
wallp=wall
for x0,x1 in((-3.0,-1.75),(-1.5,1.9),(2.15,3.25)): frame(x0,x1,1.02,2.62); frame(x0,x1,.24,.82)
box((X1-X0,.03,.035),((X0+X1)/2,Y1-.012,.92),wall,.01); box((X1-X0,.022,.13),((X0+X1)/2,Y1-.011,.065),trim,.008); box((.022,Y1-Y0,.13),(X1-.011,(Y0+Y1)/2,.065),trim,.008)
box((X1-X0,.07,.09),((X0+X1)/2,Y1-.035,Z-.045),trim,.03)
# curtains
cm=N('sheer'); tr=cm.n('ShaderNodeBsdfTranslucent',{'Color':hexc('#e6e4da')}); df=cm.n('ShaderNodeBsdfDiffuse',{'Color':hexc('#dedbd0')}); mx=cm.n('ShaderNodeMixShader',{0:.55,1:df,2:tr}); tp=cm.n('ShaderNodeBsdfTransparent'); mx2=cm.n('ShaderNodeMixShader',{0:.22,1:mx,2:tp}); cm.t.links.new(mx2.outputs[0],cm.out.inputs[0])
def curtain(y0,y1,seed):
    vs=[];fs=[];n=160;m=14
    for i in range(n+1):
        t=i/n
        for j in range(m+1):
            h=j/m; A=.045*(1+.5*(1-h)); x=X0+.14+A*math.sin(t*math.pi*2*((y1-y0)/.13))+.02*noise.noise(Vector((t*5+seed,h*2,0))); vs.append((x,y0+(y1-y0)*t+.015*math.sin(h*4+t*9),.02+h*2.72))
    for i in range(n):
        for j in range(m): a=i*(m+1)+j; fs.append((a,a+1,a+m+2,a+m+1))
    obj('curtain',vs,fs,cm.m)
for i,(a,b) in enumerate(((-3.0,-2.35),(-.55,.5),(2.05,2.72))): curtain(a,b,i)
tube([(X0+.14,-3.2,2.76),(X0+.14,0,2.76),(X0+.14,2.9,2.76)],.014,brass)
# --- furniture
if not empty:
    sx,sy=.25,2.32
    rug=fabric('rug','#b9c0b6' if not dirty else '#958f7f',90,.6,.16)
    if dirty:
        m=D.materials['rug']; 
    box((3.7,2.5,.018),(.15,.55,.01),rug,.006)
    for dy in(-1.19,1.19): box((3.7,.05,.02),(.15,.55+dy,.0115),teal if not dirty else sage,.005)
    box((2.5,.92,.2),(sx,sy,.25),linen,.05,seg=5)
    for s in(-1,1): soft((.24,.98,.56),(sx+s*1.3,sy,.36),linen,power=6,seed=s+3,wob=.006)
    soft((2.5,.24,.62),(sx,sy+.38,.56),linen,power=6,seed=9,wob=.006)
    for i in(-1,0,1):
        o=i*.79
        soft((.8,.78,.2),(sx+o,sy-.07,.43),linen,power=5,seed=i+20,wob=.014,rot=(0,0,(.05*i if dirty else 0)))
        soft((.76,.22,.5),(sx+o+(.03*i if dirty else 0),sy+.22,.72-(.05 if dirty and i==0 else 0)),linen,rot=(math.radians(-14 if not dirty else -14-8*i),math.radians(0 if not dirty else 9*i+4),0),power=4.2,seed=i+30,wob=.02)
    for x in(-1.25,1.25):
        for y in(-.36,.36): cyl(.022,.16,(sx+x,sy+y,.08),walnut,r2=.03)
    P=[(-.98,-.12,.74,.5,teal,-16,10,14),(-.62,-.2,.68,.42,sand,-20,-8,-6),(1.0,-.1,.73,.5,sage,-16,-12,-12),(.68,-.2,.67,.4,ochre,-22,7,8)]
    if dirty: P=[(-.98,-.12,.66,.5,teal,-50,34,24),(-.3,-.3,.6,.42,sand,-80,-8,40),(.85,-.12,.7,.5,sage,-20,-38,-12)]
    for i,(x,y,z,w,mt,a,b,c) in enumerate(P): pillow(w,w,.19,(sx+x,sy+y,z),mt,[math.radians(v) for v in(a,b,c)],seed=i)
    if dirty: pillow(.42,.42,.18,(-1.55,.6,.1),ochre,[math.radians(v) for v in(82,10,30)],seed=8)
    # throw over the arm / on the floor
    def drape(path,width,mat,seed,amp=.012):
        vs=[];fs=[];n=len(path)*8;m=22; pts=[Vector(p) for p in path]
        def at(t):
            t=t*(len(pts)-1); i=min(int(t),len(pts)-2); f=t-i; p0,p1,p2,p3=pts[max(i-1,0)],pts[i],pts[i+1],pts[min(i+2,len(pts)-1)]; return .5*((2*p1)+(p2-p0)*f+(2*p0-5*p1+4*p2-p3)*f*f+(3*p1-p0-3*p2+p3)*f**3)
        for i in range(n+1):
            p=at(i/n)
            for j in range(m+1):
                u=j/m-.5; vs.append(p+Vector((0,u*width,0))+Vector((.3,0,1))*(amp*math.sin(u*34+i*.12+seed)+.02*noise.noise(Vector((i*.2,u*5,seed)))))
        for i in range(n):
            for j in range(m): a=i*(m+1)+j; fs.append((a,a+1,a+m+2,a+m+1))
        o=obj('throw',vs,fs,mat); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.012; s=o.modifiers.new('ss','SUBSURF'); s.levels=s.render_levels=1
    if not dirty: drape([(sx+.98,sy-.1,.57),(sx+1.12,sy-.1,.62),(sx+1.22,sy-.1,.67),(sx+1.34,sy-.1,.675),(sx+1.45,sy-.1,.6),(sx+1.455,sy-.1,.42),(sx+1.46,sy-.1,.22)],.52,teal,2)
    # coffee table
    tx,ty=.05,.72
    cyl(.56,.045,(tx,ty,.4),walnut,bevel=.014,n=96); cyl(.34,.03,(tx,ty,.13),walnut,bevel=.01,n=80)
    for k in range(3): a=k*2.094+.5; tube([(tx+.42*math.cos(a),ty+.42*math.sin(a),.38),(tx+.36*math.cos(a),ty+.36*math.sin(a),.2),(tx+.4*math.cos(a),ty+.4*math.sin(a),0)],.019,brass)
    vase=[(.0001,0),(.05,0),(.075,.02),(.1,.08),(.105,.13),(.085,.2),(.045,.25),(.036,.29),(.046,.32),(.04,.318),(.03,.29),(.0001,.28)]
    lathe(vase,(tx-.16,ty+.1,.425),cer2)
    random.seed(4)
    for k in range(7):
        a=random.uniform(0,6.28); L=random.uniform(.38,.62); tilt=random.uniform(.15,.5); b=Vector((tx-.16,ty+.1,.72)); e=b+Vector((math.cos(a)*L*tilt*(1.6 if dirty else 1),math.sin(a)*L*tilt,L*(.45 if dirty else 1))); md=(b+e)/2+Vector((0,0,.05)); tube([b,md,e],.003,walnut,[1,.8,.4])
        for q in range(9 if not dirty else 4):
            t=.25+.75*q/8; p=b.lerp(md,t*2) if t<.5 else md.lerp(e,t*2-1); leaf(random.uniform(.07,.1),.035,green,p,(random.uniform(-.5,.5),random.uniform(-.5,.3),random.uniform(0,6.28)),.4)
    if not dirty:
        for i,(c,w,d) in enumerate((('#23484a',.3,.22),('#cfc6b2',.27,.2))): box((w,d,.03),(tx+.2,ty-.12,.44+i*.031),plain(f'bk{i}',c,.6),.003,rot=(0,0,.25+.12*i))
        lathe([(.0001,0),(.03,0),(.06,.015),(.075,.045),(.07,.045),(.055,.02),(.0001,.012)],(tx+.2,ty-.12,.487),brass)
    # lamp
    lx,ly=2.35,2.35; cyl(.15,.025,(lx,ly,.0125),brass); cyl(.011,1.5,(lx,ly,.76),brass); sh=N('shade'); sh.p(Base_Color=hexc('#e9dfc8'),Roughness=.9,Emission_Color=hexc('#ffd9a0'),Emission_Strength=.0 if dirty else .9)
    o=lathe([(.24,0),(.17,.3)],(lx,ly,1.42),sh.m); o.modifiers.new('so','SOLIDIFY').thickness=.004
    # side table + plant
    px,py=-2.15,2.15; lathe([(.0001,0),(.15,0),(.2,.05),(.225,.2),(.22,.4),(.19,.42),(.185,.38),(.0001,.36)],(px,py,0),cer); cyl(.18,.02,(px,py,.36),plain('soil','#2b1f16',1)); random.seed(11)
    for k in range(6):
        a=k*1.05+.3; L=random.uniform(.75,1.35); b=Vector((px,py,.36)); e=b+Vector((math.cos(a)*.28*L*(1.7 if dirty else 1),math.sin(a)*.2*L,L*(.72 if dirty else 1))); md=(b+e)/2+Vector((-math.cos(a)*.04,0,.08)); tube([b,md,e],.011,walnut,[1,.8,.5])
        for q in range(11 if not dirty else 6):
            t=.35+.65*q/(10 if not dirty else 5); p=b.lerp(md,t*2) if t<.5 else md.lerp(e,t*2-1); leaf(random.uniform(.22,.34),random.uniform(.13,.18),green,p,(random.uniform(-.4,.4),random.uniform(-.75,-.1) if not dirty else random.uniform(.2,1),q*2.4+k),.75 if not dirty else 1.1)
    # art
    art=N('art'); g=art.n('ShaderNodeSeparateXYZ',{0:art.coord('Generated')}); nz=art.noise(3,6,.6,art.coord('Generated',(1,1,5)),.8); z=art.n('ShaderNodeMath',{0:g.outputs[2],1:art.n('ShaderNodeMath',{0:nz,1:.16},operation='MULTIPLY')},operation='ADD')
    art.p(Base_Color=art.ramp(z,[(.1,hexc('#0f3c44')),(.3,hexc('#1f6468')),(.42,hexc('#7ea9a2')),(.5,hexc('#dcd5bf')),(.62,hexc('#d6b67a')),(.95,hexc('#d9d9cf'))]),Roughness=.8); art.bump(nz,.3,.01)
    r=(0,math.radians(3.2 if dirty else 0),0); ax,az=.2,1.83
    for (sx_,sz_,x,z_) in ((1.62,.035,0,.49),(1.62,.035,0,-.49),(.035,1.0,.795,0),(.035,1.0,-.795,0)):
        v=Matrix.Rotation(r[1],3,'Y')@Vector((x,0,z_)); box((sx_,.045,sz_),(ax+v.x,Y1-.03,az+v.z),brass if not dirty else walnut,.004,rot=r)
    box((1.56,.02,.95),(ax,Y1-.03,az),art.m,0,rot=r)
    # armchair at the right front
    if cam in('main','phone'):
        cx,cy=2.35,.45; R=Matrix.Rotation(math.radians(118 if not dirty else 132),3,'Z')
        def q(v): return tuple(R@Vector(v)+Vector((cx,cy,0)))
        rz=math.radians(118 if not dirty else 132)-math.pi
        soft((.72,.7,.2),q((0,-.02,.4)),teal,rot=(0,0,rz),power=4.6,seed=50); soft((.74,.2,.66),q((0,-.33,.66)),teal,rot=(math.radians(-12),0,rz),power=4.4,seed=51)
        for s in(-1,1): soft((.15,.74,.3),q((s*.41,0,.46)),teal,rot=(0,0,rz),power=4.5,seed=52+s)
        for x in(-.33,.33):
            for y in(-.3,.3): cyl(.014,.3,q((x,y,.15)),walnut,r2=.02)
if dirty:
    random.seed(21); paper=plain('paper','#c9c4b6',.9); card=plain('card','#9a7347',.9); cup=plain('cup','#b9b3a3',.5); coffee=plain('coffee','#3a2415',.3)
    def crumpled(r,loc,mat,seed,sq=.8,det=3.2):
        vs=[];fs=[];nu,nv=72,44
        for i in range(nv+1):
            ph=-math.pi/2+math.pi*i/nv
            for j in range(nu):
                th=2*math.pi*j/nu; d=Vector((math.cos(ph)*math.cos(th),math.cos(ph)*math.sin(th),math.sin(ph))); n_=abs(noise.noise(d*det+Vector((seed*9,0,0))))*1.1+.5*abs(noise.noise(d*det*2.3+Vector((0,seed*4,0)))); v=d*r*(.72+.62*n_); v.z*=sq; vs.append(v)
        for i in range(nv):
            for j in range(nu): fs.append((i*nu+j,i*nu+(j+1)%nu,(i+1)*nu+(j+1)%nu,(i+1)*nu+j))
        return obj('crumple',vs,fs,mat,True,loc)
    for i in range(7): crumpled(random.uniform(.03,.045),(random.uniform(-1.9,2.1),random.uniform(-1.5,1.5),.045),paper,i,.85,1.9)
    shirt=fabric('shirt','#7d93a6'); jeans=fabric('jeans','#34465c'); towel=fabric('towel','#b9b09c')
    cloth(0,(-1.0,-.5,.022),shirt,.6,1.05); cloth(1,(1.35,-.75,.022),towel,2,.95); cloth(2,(2.3,.5,.52),jeans,1,.62); cloth(3,(1.0,2.12,.55),shirt,.3,.95); cloth(2,(-2.1,.35,.004),jeans,2.4,.8)
    box((.36,.36,.045),(.2,.62,.445),card,.004,rot=(0,0,.4)); box((.36,.36,.008),(.06,.83,.6),card,.003,rot=(math.radians(100),0,.4))
    for x,y,z in((-.2,.5,.425),(.33,.98,.425),(-1.3,.2,.02)): lathe([(.0001,0),(.03,0),(.04,.09),(.037,.09),(.028,.01),(.0001,.01)],(x,y,z),cup)
    o=lathe([(.0001,0),(.03,0),(.04,.09),(.037,.09),(.028,.01),(.0001,.01)],(.7,-.35,.045),cup,rot=(0,math.radians(88),.6))
    for i in range(6): box((.21,.28,.006),(random.uniform(-1.4,1.7),random.uniform(-1.2,1.3),.025+i*.001),plain(f'mag{i}',random.choice(['#7c8f92','#a5563f','#b7ad98','#45605f']),.5),.002,rot=(0,0,random.uniform(0,6)))
    st=N('stain'); tx2=st.coord('Generated'); gr=st.n('ShaderNodeTexGradient',{'Vector':st.coord('Object',(4.2,4.2,4.2))},gradient_type='SPHERICAL'); nz=st.noise(7,6,.7,st.coord('Object')); al=st.n('ShaderNodeMath',{0:gr.outputs[1],1:nz},operation='MULTIPLY'); st.p(Base_Color=hexc('#6b5336'),Roughness=.8,Alpha=st.ramp(al,[(.08,(0,0,0)),(.34,(.5,.5,.5))]))
    for x,y,s in((-.45,-.3,1),(.95,.05,.8)): o=box((.5,.5,.0006),(x,y,.0225),st.m,0); o.scale=(s,s*.8,1); o.rotation_euler[2]=x*3
# --- light and camera
sun((0,-57,-18) if not empty else (0,-52,-24),7.5 if not dirty else 2.6,1.0,'#ffe9cb' if not dirty else '#d9d8cf')
world('#cfe0ea' if not dirty else '#a9aca6',1.5 if not dirty else 1.15)
for a,b in wins: area((X0-.2,(a+b)/2,1.4),(0,(a+b)/2,1.3),(b-a,2.4),85 if not dirty else 66,'#e2eef5' if not dirty else '#c6c6ba')
area((.6,-4.5,2.3),(0,2,1),(3.5,1.6),46 if not dirty else 34,'#f4ead9')
if cam=='main': camera((-.35,-4.65,1.3),(-.35,3,1.3),25.5,shift=(-.075,-.105))
elif cam=='phone': camera((.12,-4.65,1.3),(.12,3,1.3),43,shift=(.03,-.19))
elif cam=='detail': camera((-1.75,-.55,1.12),(.3,2.2,.74),42,2.8,(.0,1.9,.7))
elif cam=='empty': camera((2.5,-3.9,1.3),(-1.3,2.4,1.2),25)
render(out,W,H,S,(.35 if not dirty else .3))
