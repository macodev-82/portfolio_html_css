import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from equipo import *
what=sys.argv[1]; W,H,S=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); out=sys.argv[5]; arg=sys.argv[6] if len(sys.argv)>6 else ''
s=reset(); random.seed(3)
def studio():
    world('#aebfca',.55); area((-2.2,-2.4,2.6),(0,0,.5),(1.6,1.6),150,'#fff4e6'); area((2.8,-1.2,1.6),(0,0,.5),(.7,2.2),95,'#cfe6ff'); area((.4,2.6,2.0),(0,0,.6),(2.4,.6),120,'#ffffff'); area((0,-.6,3.6),(0,0,.5),(1.5,1.5),70)
if what=='parts':
    # arg: first-last of total
    s.render.film_transparent=True; studio(); G=condenser(); base={o:o.location.copy() for g in G.values() for o in g}; rot={o:o.rotation_euler.copy() for o in G['fan']}
    a,b,n=map(int,arg.split('-')); ease=lambda t:0 if t<=0 else 1 if t>=1 else t*t*(3-2*t); up=Vector((0,0,1)); cam=camera((1.7,-2.5,1.75),(0,0,.47),62)
    for i in range(a,b):
        t=i/(n-1); k1=ease(t/.27); k2=ease((t-.25)/.27); k3=ease((t-.5)/.25); k4=ease((t-.76)/.22)
        off={'top':k1*.62+k2*1.6,'fan':k1*.3+k2*1.6,'shell':k2*1.55,'lid':k2*1.55,'coil':k3*1.45,'base':0,'comp':0,'box':k2*0}
        for g,objs in G.items():
            for o in objs: o.location=base[o]+up*off.get(g,0)
        sp=t*7.5
        for o in G['fan']:
            M=Matrix.Rotation(sp,3,'Z'); o.location=M@base[o]+up*off['fan']; e=rot[o]; o.rotation_euler=(e.x,e.y,e.z+sp)
        an=math.radians(-58+14*min(1,t/.5)+30*k3-64*k4); r=3.15-.75*k3-.4*k4; tz=.5-.18*k3+.1*k4; tx=.03*k3+.09*k4; cam.location=(r*math.cos(an)+tx,r*math.sin(an),1.72-.55*k4-.25*k3); cam.rotation_euler=(Vector((tx,-.25*k4,tz))-cam.location).to_track_quat('-Z','Y').to_euler()
        render(f'{out}{i:02d}.png',W,H,S,.15)
elif what=='gauges':
    world('#9fb9c6',.8); G=condenser(); box((6,6,.1),(0,0,-.07),plain('gr','#6f7a78',.9),0); gauges(-.1,-.47,.5,.16,-.52,.1)
    box((5,.1,4),(0,2.2,1.6),plain('wl','#8fa3a8',.9),0); area((-1.8,-2.2,2.4),(0,-.4,.5),(1.2,1.2),150,'#fff0dc'); area((1.9,-1.4,1.2),(0,-.3,.5),(.6,1.8),60,'#cfe6ff')
    camera((-.42,-1.72,.86),(-.075,-.45,.53),62,5.6,(-.1,-.49,.58)); render(out,W,H,S,.2)
elif what=='filter':
    old=arg=='old'; world('#b9c6cd',.7); area((-1.6,-1.2,2),(0,0,.1),(1.2,1.2),60,'#fff1df'); area((1.6,-1,1.2),(0,0,.1),(.6,1.6),26,'#cfe6ff')
    tb=wood('tab','#5d4530','#80603f','#9a7a53',.5,(1.2,10,10)); box((4,4,.04),(0,0,-.02),tb,0)
    card=N('card'); cn=card.noise(30,4,.6,card.coord('Object')); card.p(Base_Color=card.mix(cn,hexc('#a9875c' if not old else '#7f6a4c'),hexc('#bb9a6e' if not old else '#8f7a5a')),Roughness=.85); cardm=card.m
    L=.62; w=.045
    for sx in(-1,1): box((w,L,.045),(sx*(L/2-w/2),0,.03),cardm,.003); box((L-2*w,w,.045),(0,sx*(L/2-w/2),.0298),cardm,.003)
    med=N('media'); mv=med.coord('Object'); base=med.mix(med.noise(220,2,.6,mv),hexc('#cdd6d8'),hexc('#e3e8e7'))
    if old:
        d1=med.noise(5,7,.68,mv); d2=med.noise(60,4,.7,mv); base=med.mix(med.ramp(d1,[(.2,(.72,.72,.72)),(.6,(1,1,1))]),base,med.mix(d2,hexc('#4a4336'),hexc('#8a7d66')))
    med.p(Base_Color=base,Roughness=1,Sheen_Weight=.3); med.bump(med.noise(260 if not old else 90,3,.7,mv),.3 if not old else .9,.003 if not old else .008)
    vs=[];fs=[]; n=27; a=L/2-w-.002; rows=90
    for i in range(n*2+1):
        x=-a+2*a*i/(2*n)
        for j in range(rows+1):
            y=-a+2*a*j/rows; dz=(.006*noise.noise(Vector((x*30,y*18,0)))+.004*noise.noise(Vector((x*80,y*80,0)))) if old else 0; vs.append((x+(.0015*noise.noise(Vector((i*.7,y*6,2))) ),y,(.048 if i%2 else .016)+dz))
    for i in range(n*2):
        for j in range(rows): q=i*(rows+1)+j; fs.append((q,q+1,q+rows+2,q+rows+1))
    obj('pleats',vs,fs,med.m,False)
    wire=plain('wire','#c2c7c9' if not old else '#6b665b',.35,1)
    for k in range(1,6): y=-a+2*a*k/6; tube([(-a,y,.051),(0,y,.0512),(a,y,.051)],.0013,wire)
    for k in range(1,6): x=-a+2*a*k/6; tube([(x,-a,.0515),(x,0,.0517),(x,a,.0515)],.0013,wire)
    if old:
        fz=plain('fuzz','#5d564a',1); 
        for k in range(900):
            x,y=random.uniform(-a,a),random.uniform(-a,a); r=random.uniform(.002,.008); g=random.uniform(0,6.3); tube([(x,y,.05),(x+r*math.cos(g),y+r*math.sin(g),.056+random.uniform(0,.006)),(x+2*r*math.cos(g+.8),y+2*r*math.sin(g+.8),.05)],.00045,fz,res=3)
    camera((.0,-.44,.98),(0,-.01,.02),58); render(out,W,H,S,.1)
else:
    hot=what=='hot'; detail=arg=='split'
    X0,X1,Y0,Y1,Z=-3.9,3.4,-4.6,1.6,2.85
    wl=N('wall'); wn=wl.noise(1.8,5,.6,wl.coord('Object')); wl.p(Base_Color=wl.mix(wn,hexc('#bfc4c4'),hexc('#cbcfce')),Roughness=.92); wl.bump(wl.noise(60,5,.65,wl.coord('Object')),.12,.004); wall=wl.m
    trim=plain('trim','#d3d6d4',.5); black=plain('frame','#171c20',.38,.2)
    floor=wood('oak','#8b6a49','#b08a62','#c9a67d',.42,tone=True); planks(X0,X1,Y0,Y1+.1,.17,1.9,floor,axis='x'); box((X1-X0+1,Y1-Y0+1,.02),((X0+X1)/2,(Y0+Y1)/2,-.016),plain('gap','#3a2a1c',.9),0)
    wx0,wx1,wz=-3.35,-.75,2.5
    for a,b in((X0-.2,wx0),(wx1,X1+.2)): box((b-a,.14,Z),((a+b)/2,Y1+.07,Z/2),wall,0)
    box((wx1-wx0,.14,Z-wz),((wx0+wx1)/2,Y1+.07,(Z+wz)/2),wall,0)
    for x in(X0-.06,X1+.06): box((.12,Y1-Y0,Z),(x,(Y0+Y1)/2,Z/2),wall,0)
    box((X1-X0+.4,Y1-Y0+.3,.1),((X0+X1)/2,(Y0+Y1)/2,Z+.05),plain('ceil','#d2d6d6',.95),0); box((X1-X0,.12,Z),((X0+X1)/2,Y0-.06,Z/2),wall,0)
    for x in(wx0+.03,(wx0+wx1)/2,wx1-.03): box((.055,.07,wz),(x,Y1+.05,wz/2),black,.005)
    for z in(.03,wz-.03): box((wx1-wx0,.07,.055),((wx0+wx1)/2,Y1+.05,z),black,.005)
    box((X1-wx1,.02,.1),((X1+wx1)/2,Y1-.01,.05),trim,.004)
    # outside: the yard picture, as a lit backdrop
    im=D.images.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'out/savia-patio-listo.png')); bd=N('out'); tx=bd.n('ShaderNodeTexImage',{'Vector':bd.coord('UV')}); tx.image=im; col=bd.mix(1,tx.outputs[0],(1.25,.78,.42,1) if hot else (.78,.95,1.12,1),'MULTIPLY'); em=bd.n('ShaderNodeEmission',{0:col,1:2.3 if hot else 1.05}); bd.t.links.new(em.outputs[0],bd.out.inputs[0])
    o=obj('bd',[(-6.7,7.5,-1.9),(2.03,7.5,-1.9),(2.03,7.5,4.1),(-6.7,7.5,4.1)],[(0,1,2,3)],bd.m,False); uv=o.data.uv_layers.new(); 
    for i,c_ in enumerate(((0,0),(1,0),(1,1),(0,1))): uv.data[i].uv=c_
    o.visible_shadow=False; o.visible_diffuse=False
    # sheer curtains
    cm=N('sheer'); tr=cm.n('ShaderNodeBsdfTranslucent',{'Color':hexc('#dfe3e1')}); df=cm.n('ShaderNodeBsdfDiffuse',{'Color':hexc('#d5dad8')}); mx=cm.n('ShaderNodeMixShader',{0:.55,1:df,2:tr}); tp=cm.n('ShaderNodeBsdfTransparent'); mx2=cm.n('ShaderNodeMixShader',{0:.24,1:mx,2:tp}); cm.t.links.new(mx2.outputs[0],cm.out.inputs[0])
    def curtain(x0,x1,seed,flare):
        vs=[];fs=[];n=190;m=22
        for i in range(n+1):
            t=i/n
            for j in range(m+1):
                h=j/m; A=.04*(1+.7*(1-h)); w_=(1-h)**1.6*flare; vs.append((x0+(x1-x0)*t+w_*.5*(1-t)*.0+.014*math.sin(h*4+t*9),Y1-.16-w_*(.5+.5*math.sin(t*2.6+seed))+A*math.sin(t*math.pi*2*((x1-x0)/.12))+.02*noise.noise(Vector((t*5+seed,h*2,0))),.02+h*2.66))
        for i in range(n):
            for j in range(m): q=i*(m+1)+j; fs.append((q,q+1,q+m+2,q+m+1))
        obj('curtain',vs,fs,cm.m)
    curtain(-3.72,-2.85,0,.05); curtain(-1.25,-.42,2,.42)
    tube([(-3.8,Y1-.16,2.7),(-2,Y1-.16,2.7),(-.3,Y1-.16,2.7)],.013,black)
    # slatted headboard wall
    slat=wood('slat','#4d3524','#6f4f36','#8a6748',.5,(14,14,1.1)); bxc=1.22
    box((3.5,.02,1.28),(bxc,Y1-.01,.64),plain('back','#22190f',.9),0)
    for k in range(59): box((.036,.03,1.28),(bxc-1.72+k*.0594,Y1-.035,.64),slat,.004)
    box((3.5,.06,.03),(bxc,Y1-.03,1.295),slat,.004)
    # bed
    lin=fabric('lin','#cdd3d4',240,.25,.05); blue=fabric('blue','#4f7488',240,.3,.08); deep=fabric('deep','#274656',200,.3,.08); sand=fabric('sand','#b9a88c',200,.3,.1)
    bw,bl=1.9,2.1; by=Y1-.12-bl/2; box((bw+.1,bl+.06,.2),(bxc,by,.2),slat,.02); soft((bw,bl,.3),(bxc,by,.42),lin,power=9,wob=.004,seed=2)
    # duvet: falls over the sides
    vs=[];fs=[];n=110;m=90
    for i in range(n+1):
        for j in range(m+1):
            u=-1+2*i/n; t_=j/m; x=u*1.17; y=by+bl/2-.62-t_*1.98; ex=max(0,abs(x)-bw/2-.01); ey=max(0,(by-bl/2-.01)-y); q=Vector((x,y,0)); z=.6+.022*noise.noise(q*3.1)+.012*noise.noise(q*8)+.012*math.sin(x*5+y*3)
            if ex>0: z-=ex*1.55; x=math.copysign(bw/2+.03+ex*.1+.018*math.sin(y*14+x),x)
            if ey>0: z-=ey*1.5; y=by-bl/2-.03-ey*.12-.016*math.sin(x*13)
            vs.append((bxc+x,y,max(.1,z)))
    for i in range(n):
        for j in range(m): q=i*(m+1)+j; fs.append((q,q+1,q+m+2,q+m+1))
    o=obj('duvet',vs,fs,blue); o.modifiers.new('s','SOLIDIFY').thickness=.035; ss=o.modifiers.new('ss','SUBSURF'); ss.levels=ss.render_levels=1
    vs=[];fs=[]
    for i in range(n+1):
        for j in range(13):
            u=-1+2*i/n; x=u*1.12; y=by+bl/2-.6-j*.026; ex=max(0,abs(x)-bw/2-.01); z=.645+.012*noise.noise(Vector((x*3,y*3,2)))
            if ex>0: z-=ex*1.5; x=math.copysign(bw/2+.05+ex*.1,x)
            vs.append((bxc+x,y,max(.1,z)))
    for i in range(n):
        for j in range(12): q=i*13+j; fs.append((q,q+1,q+14,q+13))
    o=obj('fold',vs,fs,lin); o.modifiers.new('s','SOLIDIFY').thickness=.03
    for k,(x,z,mt,w_,ry) in enumerate(((-.48,.78,lin,.72,2),(.48,.78,lin,.72,-3),(-.36,.76,deep,.52,-5),(.42,.75,sand,.5,6))): pillow(w_,.48 if k<2 else .42,.2,(bxc+x,by+bl/2-.2-(.17 if k>1 else 0),z),mt,(math.radians(-20),math.radians(ry),0),seed=k)
    # night tables, lamp, glass of water
    brass=plain('brass','#a98a50',.28,1); cer=plain('cer','#c7ccca',.5)
    for sx in(-1,1): tx_=bxc+sx*1.33; box((.46,.4,.34),(tx_,Y1-.28,.33),slat,.01); box((.42,.012,.13),(tx_,Y1-.486,.41),slat,.006); box((.42,.012,.13),(tx_,Y1-.486,.26),slat,.006); box((.1,.012,.008),(tx_,Y1-.497,.455),brass,.002); box((.1,.012,.008),(tx_,Y1-.497,.305),brass,.002)
    lx=bxc+1.33; lathe([(.0001,0),(.07,0),(.085,.03),(.08,.12),(.045,.2),(.02,.23),(.0001,.23)],(lx,Y1-.28,.5),cer); sh=N('shade'); sh.p(Base_Color=hexc('#d9d3c2'),Roughness=.9); o=lathe([(.16,0),(.125,.2)],(lx,Y1-.28,.74),sh.m); o.modifiers.new('so','SOLIDIFY').thickness=.003
    gx=bxc-1.33; gl=plain('glassy','#ffffff',.02,0,Transmission_Weight=1,IOR=1.45); lathe([(.0001,.004),(.028,.004),(.033,.13),(.036,.13),(.031,0),(.0001,0)],(gx+.08,Y1-.34,.5),gl); cyl(.0285,.085,(gx+.08,Y1-.34,.55),plain('water','#dff0f5',.0,0,Transmission_Weight=1,IOR=1.33),bevel=.001)
    for i,(c_,w_) in enumerate((('#274656',.2),('#b9a88c',.18))): box((w_,.14,.026),(gx-.09,Y1-.27,.514+i*.027),plain(f'b{i}',c_,.6),.002,rot=(0,0,.15*i-.1))
    # armchair corner, rug, plant
    rug=fabric('rug','#9fabad',80,.6,.12); box((3.1,2.3,.016),(.75,-.95,.009),rug,.005)
    M=Matrix.Translation((-2.55,.2,0))@Matrix.Rotation(math.radians(38),4,'Z')
    def put(o): C.view_layer.update(); o.matrix_world=M@o.matrix_world
    put(soft((.74,.72,.2),(0,0,.38),sand,power=4.6,seed=50)); put(soft((.76,.2,.62),(0,.33,.64),sand,rot=(math.radians(-12),0,0),power=4.4,seed=51))
    for sx in(-1,1): put(soft((.14,.7,.26),(sx*.41,.02,.47),sand,power=4.5,seed=52+sx))
    for x in(-.3,.3):
        for y in(-.28,.28): put(cyl(.014,.28,(x,y,.14),slat,r2=.02))
    px,py=-3.3,.35; 
    # wall unit over the bed
    split(bxc,Y1,2.18,True,not hot)
    # light
    if hot:
        l=sun((0,0,0),15,.8,'#ff9a45'); l.rotation_euler=(Vector((0,0,0))-Vector((-.52,.62,.36))).to_track_quat('-Z','Y').to_euler(); world('#e0905a',.62); area(((wx0+wx1)/2,Y1+.35,1.3),((wx0+wx1)/2+.8,-2,.7),(2.5,2.4),150,'#ffab66'); area((.5,-4.3,2.2),(.6,1,1),(3.5,1.5),42,'#ffb27a')
    else:
        l=sun((0,0,0),2.6,2.2,'#f2f6ff'); l.rotation_euler=(Vector((0,0,0))-Vector((-.52,.62,.36))).to_track_quat('-Z','Y').to_euler(); world('#a9c8dc',.95); area(((wx0+wx1)/2,Y1+.35,1.3),((wx0+wx1)/2+.8,-2,.7),(2.5,2.4),120,'#cfe7fb'); area((.5,-4.3,2.2),(.6,1,1),(3.5,1.5),62,'#dcebf5')
    if detail: camera((.1,-1.15,1.72),(1.2,1.5,2.24),84,6,(1.1,1.42,2.2))
    else: camera((-.25,-4.35,1.32),(-.25,1.6,1.32),25.5,shift=(0,-.005))
    render(out,W,H,S,(.62 if hot else .95))
