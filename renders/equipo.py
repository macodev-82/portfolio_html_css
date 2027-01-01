"""The outdoor unit, piece by piece. Every piece belongs to a group, so it can be taken apart."""
from lib import *
def twist(r0,r1,w0,w1,p0,p1,n=14,m=10):
    vs=[];fs=[]
    for i in range(n+1):
        t=i/n; r=r0+(r1-r0)*t; w=(w0+(w1-w0)*t)*(1-.35*max(0,t-.8)/.2); a=p0+(p1-p0)*t
        for j in range(m+1): u=-.5+j/m; th=u*w/r+.35*t*t; vs.append((r*math.cos(th),r*math.sin(th),u*w*math.sin(a)+.02*(1-4*u*u)))
    for i in range(n):
        for j in range(m): q=i*(m+1)+j; fs.append((q,q+1,q+m+2,q+m+1))
    return vs,fs
def condenser(at=(0,0,0),rz=0,old=False):
    """Returns {group: [objects]}; the unit stands on z=0 and is .76 wide and .84 tall."""
    G={k:[] for k in('base','comp','coil','shell','fan','top','box','lid')}; before=set(D.objects)
    def put(g):
        nonlocal before
        new=[o for o in D.objects if o not in before]; G[g]+=new; before=set(D.objects)
    W=.76; h=W/2
    paint=N('paint'); nn=paint.noise(160,2,.5,paint.coord('Object')); paint.p(Base_Color=hexc('#b9b8ad'),Roughness=.42,Metallic=.0,Coat_Weight=.25,Coat_Roughness=.3); paint.bump(nn,.06,.002); paint=paint.m
    dark=plain('dark','#14181b',.5,.2); copper=plain('copper','#d98a55',.22,1); steel=plain('steel2','#a9b0b4',.28,1); blackp=plain('blackp','#1a1d20',.36,0,Coat_Weight=.4); rub=plain('rub','#22262a',.8); alu=plain('alu','#c3c9cc',.35,1)
    fins=N('fins'); v=fins.coord('Object',(1,1,0)); wv=fins.n('ShaderNodeTexWave',{'Vector':v,'Scale':26,'Distortion':0},bands_direction='DIAGONAL'); fins.p(Base_Color=fins.ramp(wv.outputs[1],[(.25,hexc('#2c3438')),(.6,hexc('#b9c2c6'))]),Roughness=.4,Metallic=.7); fins.bump(wv.outputs[1],1,.006); fins=fins.m
    # base pan
    box((W+.02,W+.02,.05),(0,0,.025),paint,.018); box((W-.06,W-.06,.01),(0,0,.052),dark,.004)
    for x in(-.28,.28):
        for y in(-.28,.28): cyl(.03,.02,(x,y,-.008),rub)
    put('base')
    # compressor with its pipes
    lathe([(.0001,0),(.088,0),(.1,.012),(.1,.05),(.094,.06),(.094,.27),(.1,.28),(.1,.3),(.092,.335),(.066,.365),(.03,.378),(.0001,.38)],(-.04,.02,.075),blackp,72)
    for k in range(3): a=k*2.094+.4; box((.05,.045,.012),(-.04+.115*math.cos(a),.02+.115*math.sin(a),.072),steel,.004,rot=(0,0,a)); cyl(.012,.03,(-.04+.125*math.cos(a),.02+.125*math.sin(a),.082),rub)
    box((.06,.05,.075),(.055,-.045,.33),rub,.012,rot=(0,0,-.7)); box((.1,.002,.06),(-.04,-.0745,.2),plain('tag','#d8d6cb',.5),0)
    tube([(-.04,.02,.45),(-.04,.02,.52),(-.12,.07,.55),(-.2,.14,.5),(-.22,.17,.3),(-.22,.17,.14),(-.16,.24,.11),(.1,.26,.11),(.24,.22,.13)],.0095,copper)
    tube([(.05,.06,.14),(.11,.1,.14),(.15,.13,.2),(.15,.13,.44),(.19,.16,.5),(.25,.18,.44),(.26,.18,.16)],.015,copper)
    cyl(.032,.17,(.15,.13,.3),blackp); cyl(.021,.11,(-.22,.17,.24),copper,bevel=.01)
    for y in(.16,.235): cyl(.013,.05,(.33,y,.13),copper,rot=(0,math.radians(90),0)); cyl(.02,.022,(.365,y,.13),steel,rot=(0,math.radians(90),0))
    put('comp')
    # coil: wraps three sides and a half, with the copper bends at the open end
    c=.315; z0,z1=.07,.72; t=.045; zc=(z0+z1)/2; zh=z1-z0
    box((t,2*c,zh),(-c,0,zc),fins,.004); box((2*c,t,zh),(0,c,zc),fins,.004); box((t,2*c,zh),(c,0,zc),fins,.004); box((c*1.05,t,zh),(-c*.475,-c,zc),fins,.004)
    for sx,sy in((-1,1),(1,1),(-1,-1)): cyl(t/2+.004,zh,(sx*c,sy*c,zc),fins,bevel=.002)
    for k in range(13):
        z=z0+.03+k*(zh-.06)/12
        if k<12 and k%2==0: dz=(zh-.06)/12; tube([(.0,-c,z),(.03,-c,z),(.045,-c,z+dz/2),(.03,-c,z+dz),(.0,-c,z+dz)],.0062,copper)
    tube([(.02,-c+.012,z0+.03),(.06,-c+.06,z0+.03),(.07,-c+.1,z0+.08),(.07,-c+.1,z1-.1),(.04,-c+.04,z1-.04),(.0,-c+.01,z1-.04)],.0075,copper)
    put('coil')
    # cabinet: posts and louvers
    zt=.8
    for sx in(-1,1):
        for sy in(-1,1): box((.045,.045,zt-.05),(sx*(h-.018),sy*(h-.018),.05+(zt-.05)/2),paint,.014)
    for s in range(4):
        a=s*math.pi/2; n_=21
        for k in range(n_):
            z=.1+k*(zt-.16)/(n_-1); L=W-.07; x0=0
            if s==3 and True: L=W-.07-.2; x0=-.1   # room for the control panel on the front right
            p=Matrix.Rotation(a,3,'Z')@Vector((h-.012,(x0 if s!=3 else -.1),z)); box((.004,L,.037),p,paint,.0015,rot=(0,math.radians(34),a),seg=1)
        for z in(.066,zt-.016): box((.03,W-.05,.032),Matrix.Rotation(a,3,'Z')@Vector((h-.014,0,z)),paint,.006,rot=(0,0,a))
    put('shell')
    # control panel (front right corner): box stays with the base, the lid comes off
    bx,by=h-.135,-(h-.045); box((.2,.008,.66),(bx,by+.05,.43),paint,.002); box((.008,.07,.66),(bx-.1,by+.018,.43),paint,.002); box((.008,.07,.66),(bx+.1,by+.018,.43),paint,.002)
    cyl(.034,.13,(bx-.045,by+.01,.56),alu,bevel=.008); cyl(.033,.006,(bx-.045,by+.01,.628),blackp)
    for a in(-.014,0,.014): box((.005,.002,.016),(bx-.045+a,by+.01,.638),steel,0)
    box((.064,.05,.075),(bx+.045,by+.018,.56),blackp,.006); box((.05,.006,.03),(bx+.045,by-.008,.56),plain('ivory','#cfc7b0',.5),.003)
    for a in(-.02,0,.02):
        for z in(.533,.588): cyl(.006,.006,(bx+.045+a,by-.01,z),steel,rot=(math.radians(90),0,0),bevel=.001)
    box((.12,.012,.05),(bx,by+.034,.36),plain('board','#20503c',.5),.002)
    for a in range(5): box((.012,.014,.02),(bx-.045+a*.022,by+.022,.36),rub if a%2 else plain('relay','#d8d6cb',.5),.002)
    WC={'r':'#b3261e','b':'#1f5fa8','y':'#d9a520','k':'#15181a','w':'#d7d5cc'}
    for i,(c_,pts) in enumerate((('r',[(-.045,.645),(-.03,.69),(.02,.685),(.025,.595)]),('y',[(-.032,.645),(-.01,.67),(.035,.665),(.045,.595)]),('b',[(.025,.525),(.02,.47),(-.03,.45),(-.035,.385)]),('k',[(.065,.525),(.07,.44),(.04,.41),(.03,.385)]),('r',[(.045,.525),(.05,.46),(.0,.43),(-.005,.385)]),('w',[(.02,.335),(.02,.27),(-.03,.24),(-.05,.12)]),('k',[(-.03,.335),(-.03,.28),(.03,.24),(.04,.12)]))):
        tube([(bx+x,by-.004-.004*(i%3),z) for x,z in pts],.0042,plain('w'+str(i),WC[c_],.45))
    put('box')
    box((.208,.012,.69),(bx,-(h-.008),.43),paint,.004)
    for z in(.13,.73): cyl(.006,.006,(bx,-(h+.0),z),steel,rot=(math.radians(90),0,0),bevel=.001)
    for k in range(6): box((.1,.004,.006),(bx,-(h-.001),.2+k*.018),dark,.001)
    put('lid')
    # fan and motor
    for k in range(3):
        vs,fs=twist(.045,.27,.14,.3,.62,.36); o=obj('blade',vs,fs,alu,True,(0,0,.735),(0,0,k*2.094)); o.modifiers.new('s','SOLIDIFY').thickness=.003
    cyl(.055,.045,(0,0,.735),steel,bevel=.008); cyl(.07,.1,(0,0,.655),blackp,bevel=.014); cyl(.012,.12,(0,0,.72),steel)
    put('fan')
    # top panel with the round guard
    n=96; R=.305; vs=[];fs=[]; H=h+.008
    for j in range(n):
        a=TAU_*j/n; c_,s_=math.cos(a),math.sin(a); k=H/max(abs(c_),abs(s_)); 
        rc=.05; px,py=c_*k,s_*k
        vs+=[(R*c_,R*s_,.835),((R+.012)*c_,(R+.012)*s_,.845),(px*.985,py*.985,.838),(px,py,.826),(px,py,.788),(px*.985,py*.985,.79),(R*c_,R*s_,.81)]
    for j in range(n):
        q=(j+1)%n
        for i in range(7): fs.append((j*7+i,q*7+i,q*7+(i+1)%7,j*7+(i+1)%7))
    obj('cap',vs,fs,paint,False)
    for r in(.06,.095,.13,.165,.2,.235,.27,.3): tube([(r*math.cos(TAU_*i/16),r*math.sin(TAU_*i/16),.85+.012*(1-(r/.3)**2)) for i in range(16)],.0028,dark,cyclic=True)
    for k in range(8): a=TAU_*k/8+.2; tube([(.02*math.cos(a),.02*math.sin(a),.864),(.16*math.cos(a),.16*math.sin(a),.86),(.305*math.cos(a),.305*math.sin(a),.846)],.0034,dark)
    cyl(.045,.008,(0,0,.866),dark)
    put('top')
    M=Matrix.Translation(at)@Matrix.Rotation(rz,4,'Z')
    C.view_layer.update()
    for g in G.values():
        for o in g: o.matrix_world=M@o.matrix_world
    return G
TAU_=2*math.pi
def gauges(x,y,z,lx,ly,lz):
    """The technician's pressure gauges, facing -y, with the hoses going to (lx,ly,lz)."""
    brass=plain('gbrass','#b8924c',.25,1); face=plain('gface','#e4e5df',.4); ink=plain('gink','#15191c',.5); glass=plain('gglass','#ffffff',.02,0,Transmission_Weight=1,IOR=1.1)
    cols={'b':plain('gblue','#1c5fa6',.38),'r':plain('gred','#b3241d',.38),'y':plain('gyel','#d8a31c',.38)}; F=(math.radians(90),0,0)
    box((.25,.036,.042),(x,y,z),brass,.008); box((.1,.008,.03),(x,y-.02,z),ink,.003)
    for sx,c in((-1,'b'),(1,'r')):
        gx=x+sx*.072; gz=z+.1; cyl(.062,.034,(gx,y,gz),cols[c],F,bevel=.007); cyl(.055,.002,(gx,y-.0172,gz),face,F,bevel=.0005); cyl(.011,.05,(gx,y,z+.035),brass)
        for k in range(31):
            a=math.radians(225-270*k/30); L=.012 if k%5==0 else .006; r=.049-L/2; box((L,.0008,.0016 if k%5==0 else .0009),(gx+r*math.cos(a),y-.0186,gz+r*math.sin(a)),ink,0,rot=(0,-a,0))
        for k0,k1,cc in((6,13,'b'),(20,27,'r')):
            tube([(gx+.0335*math.cos(math.radians(225-9*k)),y-.0186,gz+.0335*math.sin(math.radians(225-9*k))) for k in range(k0,k1)],.0013,cols[cc])
        a=math.radians(225-9*(10 if c=='b' else 19)); box((.048,.001,.0024),(gx+.017*math.cos(a),y-.0196,gz+.017*math.sin(a)),cols['r'],0,rot=(0,-a,0)); cyl(.006,.003,(gx,y-.02,gz),ink,F,bevel=.001)
        lathe([(.0001,0),(.019,0),(.021,.006),(.021,.018),(.017,.024),(.0001,.024)],(x+sx*.125,y,z),cols[c],rot=(0,math.radians(sx*90),0)); cyl(.007,.02,(x+sx*.12,y,z),brass,(0,math.radians(90),0))
    for dx,c,pts in((-.08,'b',[(-.1,-.05,-.16),(-.02,-.1,-.34),(.18,-.06,-.44)]),(.08,'r',[(.1,-.05,-.14),(.2,-.1,-.3),(.3,-.06,-.38)]),(0,'y',[(0,-.05,-.2),(-.1,-.12,-.42),(-.28,-.2,-.56),(-.5,-.25,-.6)])):
        cyl(.009,.03,(x+dx,y,z-.034),brass); p=[(x+dx,y,z-.045)]+[(x+a,y+b,z+c_) for a,b,c_ in pts]+([(lx,ly+(0 if c=='b' else .075),lz)] if c!='y' else []); tube(p,.0075,cols[c])
def split(x,y,z,open_=True,led=True):
    """Indoor wall unit: back at y, looking to -y."""
    w,hh,d=.92,.3,.205; white=plain('spl','#dcdfdd',.3,0,Coat_Weight=.5,Coat_Roughness=.12); gap=plain('splgap','#1b2023',.6); 
    prof=[(0,hh),(-d*.62,hh),(-d*.9,hh*.93),(-d,hh*.78),(-d*1.02,hh*.4),(-d*.9,hh*.16),(-d*.62,hh*.02),(0,0)]
    vs=[];fs=[];m=len(prof); xs=[-w/2,-w/2+.004,-w/2+.014,w/2-.014,w/2-.004,w/2]; sc=[.9,.97,1,1,.97,.9]
    for xx,s_ in zip(xs,sc):
        for py,pz in prof: vs.append((x+xx,y+py*s_,z+hh/2+(pz-hh/2)*s_))
    for i in range(len(xs)-1):
        for j in range(m-1): fs.append((i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1))
    fs+=[tuple(range(m))[::-1],tuple((len(xs)-1)*m+j for j in range(m))]
    o=obj('split',vs,fs,white,True); b=o.modifiers.new('b','BEVEL'); b.width=.007; b.segments=4; b.limit_method='ANGLE'; b.angle_limit=.4; o.modifiers.new('wn','WEIGHTED_NORMAL')
    box((w-.07,.1,.02),(x,y-d*.76,z+.032),gap,.006,rot=(math.radians(24),0,0))
    box((w-.075,.078,.006),(x,y-d*.88-(.02 if open_ else 0),z+(.005 if open_ else .03)),white,.003,rot=(math.radians(62 if open_ else 24),0,0))
    for k in range(9): box((.004,.07,.03),(x-w/2+.09+k*.0925,y-d*.66,z+.045),white,.001,rot=(math.radians(24),0,0))
    box((w-.02,.0016,.0022),(x,y-d*1.006,z+hh*.44),gap,0)
    if led:
        e=N('led'); e.p(Base_Color=hexc('#9fe8ff'),Emission_Color=hexc('#8fe3ff'),Emission_Strength=7); box((.022,.004,.0035),(x+w/2-.1,y-d*1.0,z+hh*.28),e.m,.001)
