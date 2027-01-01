import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib import *
mode=sys.argv[1]; W,H,S=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); out=sys.argv[5]; cam=sys.argv[6] if len(sys.argv)>6 else 'main'
dirty=mode=='dirty'
reset(); random.seed(5)
# counter top at z=0, wall at y=0, room towards -y
green=plain('green','#2b4a47' if not dirty else '#37483f',.42); brass=plain('brass','#b08d4c',.2 if not dirty else .42,1); steel=plain('steel','#b9bec0',.22 if not dirty else .45,1)
white=plain('white','#ece9e1',.25,Coat_Weight=.5); stone=plain('stone','#c8bda7',.6); teal=plain('teal','#2c5b5c',.28,Coat_Weight=.6)
oak=wood('oak','#7a5332','#a87a4e','#c79b6c',.42,(1.2,14,14)); dark=plain('dark','#1c211f',.6)
# marble
m=N('marble'); v=m.coord('Object',(1,1,1)); n1=m.noise(1.3,9,.62,v,1.6); vein=m.n('ShaderNodeMath',{0:m.n('ShaderNodeMath',{0:n1,1:.5},operation='SUBTRACT')},operation='ABSOLUTE')
col=m.ramp(vein,[(0,hexc('#8d8f8c')),(.018,hexc('#c9c8c2')),(.07,hexc('#e6e4dd')),(1,hexc('#ebe9e3'))]); rough=.14
if dirty:
    sp=m.n('ShaderNodeTexVoronoi',{'Vector':v,'Scale':9}); nz=m.noise(5,8,.7,v); f=m.ramp(nz,[(.5,(0,0,0)),(.72,(.7,.7,.7))]); col=m.mix(f,col,hexc('#8a6c45')); crumbs=m.ramp(m.noise(55,2,.5,v),[(.66,(0,0,0)),(.7,(.8,.8,.8))]); col=m.mix(crumbs,col,hexc('#5d4226')); rough=.45
m.p(Base_Color=col,Roughness=rough,Coat_Weight=.4 if not dirty else 0); marble=m.m
SX,SY,SW,SD=.28,-.33,.74,.42   # sink
T=.04
box((SX-SW/2+2.6,.66,T),((-2.6+SX-SW/2)/2,-.33,-T/2),marble,.004); box((2.6-SX-SW/2,.66,T),((2.6+SX+SW/2)/2,-.33,-T/2),marble,.004)
box((SW,.12-.0,T),(SX,-.06,-T/2),marble,.004)
# farmhouse sink
d=.23; zt=-.012
for s_,l_ in(((SW,.03,d),(SX,SY-SD/2-.05,zt-d/2)),((SW,.03,d),(SX,SY+SD/2-.02,zt-d/2)),((.03,SD+.06,d),(SX-SW/2+.015,SY-.035,zt-d/2)),((.03,SD+.06,d),(SX+SW/2-.015,SY-.035,zt-d/2)),((SW,SD+.06,.02),(SX,SY-.035,zt-d))): box(s_,l_,white,.012,seg=4)
cyl(.045,.01,(SX,SY,zt-d+.014),steel)
# cabinets below
for x0,x1 in((-2.6,-1.9),(-1.9,-1.2),(-1.2,-.65),(-.65,SX-SW/2-.0),(SX+SW/2,1.3),(1.3,2.0),(2.0,2.6)):
    w=x1-x0-.006; xc=(x0+x1)/2; box((w,.02,.68),(xc,-.625,-T-.35),green,.003)
    for sx,sz,x,z in((w-.14,.07,0,.305),(w-.14,.07,0,-.305),(.07,.68,w/2-.035,0),(.07,.68,-w/2+.035,0)): box((sx,.012,sz),(xc+x,-.638,-T-.35+z),green,.003)
    tube([(xc-.06,-.645,-T-.09),(xc-.06,-.67,-T-.09),(xc+.06,-.67,-T-.09),(xc+.06,-.645,-T-.09)],.006,brass)
box((SW-.01,.02,.45),(SX,-.625,-.47),green,.003); box((5.2,.56,.85),(0,-.34,-T-.72),dark,0)
# tiles: each one slightly different, like handmade ones
tm=N('tile'); at=tm.n('ShaderNodeVertexColor',layer_name='tone'); sep=tm.n('ShaderNodeSeparateColor',{0:at.outputs[0]}); tc=tm.ramp(sep.outputs[0],[(0,hexc('#a9bcb4')),(.5,hexc('#bccac2')),(1,hexc('#cdd6cf'))]); r_=.12
if dirty:
    gr=tm.noise(3.2,7,.7,tm.coord('Object')); tc=tm.mix(tm.ramp(gr,[(.45,(0,0,0)),(.75,(.75,.75,.75))]),tc,hexc('#86745a')); sp=tm.noise(44,2,.5,tm.coord('Object')); zz=tm.n('ShaderNodeSeparateXYZ',{0:tm.coord('Object')}); low=tm.n('ShaderNodeMapRange',{'Value':zz.outputs[2],'From Min':.08,'From Max':.5,'To Min':1,'To Max':0}); low.clamp=True; pat=tm.ramp(tm.noise(2.4,3,.5,tm.coord('Object')),[(.48,(0,0,0)),(.6,(1,1,1))]); sm=tm.n('ShaderNodeMath',{0:tm.n('ShaderNodeMath',{0:tm.ramp(sp,[(.64,(0,0,0)),(.67,(.85,.85,.85))]),1:low},operation='MULTIPLY'),1:pat},operation='MULTIPLY'); tc=tm.mix(sm,tc,hexc('#7a3b20')); r_=.42
tm.p(Base_Color=tc,Roughness=r_,Coat_Weight=.6 if not dirty else 0,Coat_Roughness=.06); tm.bump(tm.noise(9,2,.5,tm.coord('Object')),.10 if not dirty else .05,.01)
vs=[];fs=[];cl=[]; tw,th,g=.2,.0665,.0022
for r in range(0,20):
    x=-2.6-(r%2)*tw/2
    while x<2.6:
        z=.0+r*th; tx,tz=random.uniform(-.0016,.0016),random.uniform(-.0012,.0012); i=len(vs); b=.0035
        for (ix,iz,y) in((g,g,0),(tw-g,g,0),(tw-g,th-g,0),(g,th-g,0),(g+b,g+b,-.007),(tw-g-b,g+b,-.007),(tw-g-b,th-g-b,-.007),(g+b,th-g-b,-.007)): vs.append((x+ix,y+(tx*(ix/tw-.5)*2+tz*(iz/th-.5)*2 if y else 0),z+iz))
        fs+=[(i+4,i+5,i+6,i+7)]+[(i+a,i+(a+1)%4,i+4+(a+1)%4,i+4+a) for a in range(4)]; cl+=[(random.random(),0,0,1)]*5; x+=tw
me=D.meshes.new('tiles'); me.from_pydata(vs,[],fs); a_=me.color_attributes.new('tone','FLOAT_COLOR','CORNER'); a_.data.foreach_set('color',[c for f in cl for _ in range(4) for c in f]); o=D.objects.new('tiles',me); C.scene.collection.objects.link(o); me.materials.append(tm.m)
box((5.4,.1,3),(0,.052,.9),plain('grout','#8f9a92' if not dirty else '#4d463a',.9),0)
# shelf
shz=.78
box((2.1,.22,.035),(-.05,-.115,shz),oak,.004)
for x in(-.85,.75): box((.02,.008,.17),(x,-.004,shz-.1),brass,.002); box((.02,.2,.008),(x,-.1,shz-.021),brass,.002)
def bowl(r,h,loc,mat,rot=(0,0,0)): return lathe([(.0001,0),(r*.45,0),(r*.8,h*.35),(r,h),(r*.965,h),(r*.76,h*.42),(r*.4,h*.12),(.0001,h*.1)],loc,mat,rot=rot)
def plate(r,loc,mat,rot=(0,0,0)): return lathe([(.0001,0),(r*.6,0),(r*.72,.008),(r,.02),(r*.985,.023),(r*.7,.013),(r*.58,.006),(.0001,.006)],loc,mat,rot=rot)
def mug(loc,mat,rz=0,rot=None):
    o=lathe([(.0001,0),(.036,0),(.041,.01),(.042,.085),(.039,.087),(.037,.083),(.036,.012),(.0001,.01)],loc,mat,rot=rot or (0,0,rz))
    if not rot: tube([(loc[0]+math.cos(rz)*.04,loc[1]+math.sin(rz)*.04,loc[2]+.066),(loc[0]+math.cos(rz)*.07,loc[1]+math.sin(rz)*.07,loc[2]+.058),(loc[0]+math.cos(rz)*.07,loc[1]+math.sin(rz)*.07,loc[2]+.03),(loc[0]+math.cos(rz)*.04,loc[1]+math.sin(rz)*.04,loc[2]+.02)],.0055,mat)
sz=shz+.0175
if not dirty:
    for i in range(5): plate(.115,(-.82,-.115,sz+i*.012),white if i%2 else stone)
    for i in range(3): bowl(.075-.002*i,.05,(-.55,-.115,sz+i*.02),teal)
    for i in range(4): mug((-.30+i*.115,-.11,sz),white if i%2 else stone,-.9)
    lathe([(.0001,0),(.06,0),(.075,.03),(.078,.13),(.05,.18),(.032,.2),(.034,.23),(.03,.23),(.028,.2),(.0001,.19)],(.33,-.11,sz),stone)
    cyl(.045,.15,(.58,-.11,sz+.075),teal); cyl(.047,.02,(.58,-.11,sz+.16),oak); cyl(.038,.11,(.7,-.11,sz+.055),stone); cyl(.04,.018,(.7,-.11,sz+.118),oak)
else:
    for i,(x,t) in enumerate(((-.8,.08),(-.52,0),(-.3,0),(-.13,0),(.1,0),(.36,0),(.6,.0))):
        (plate(.115,(x,-.115,sz+.0),stone,(0,t,0)) if i==0 else bowl(.07,.05,(x,-.1,sz),teal,(0,0,0)) if i in(1,5) else mug((x,-.1,sz),white if i%2 else stone,i*1.3))
    plate(.11,(-.81,-.11,sz+.03),white,(.05,-.12,0)); cyl(.045,.15,(.72,-.11,sz+.075),teal)
# faucet: a bridge tap with a high curve
def faucet(x,y):
    cyl(.026,.018,(x,y,.009),brass); cyl(.015,.1,(x,y,.06),brass); tube([(x,y,.1),(x,y,.27),(x,y-.045,.365),(x,y-.13,.37),(x,y-.185,.3),(x,y-.19,.235)],.0115,brass); cyl(.0145,.03,(x,y-.19,.225),brass)
    for s in(-1,1): X=x+s*.115; cyl(.022,.014,(X,y,.007),brass); cyl(.013,.06,(X,y,.04),brass); tube([(X-.034,y-.004,.082),(X,y,.074),(X+.034,y+.004,.082)],.0062,brass); tube([(X,y-.034,.08),(X,y,.074),(X,y+.034,.08)],.0062,brass)
faucet(SX,-.062)
green_l=leafmat('leafs','#1f4727','#55823f') if not dirty else leafmat('leafs','#55502a','#7d6c3a')
# plant in a pot on the right
px,py=1.06,-.2
lathe([(.0001,0),(.055,0),(.075,.02),(.085,.12),(.08,.125),(.07,.11),(.0001,.1)],(px,py,0),stone); cyl(.068,.01,(px,py,.1),plain('soil','#2b1f16',1))
random.seed(9)
for k in range(26 if not dirty else 13):
    a=random.uniform(0,6.28); L=random.uniform(.10,.2); up=random.uniform(.5,1) if not dirty else random.uniform(-.25,.5); b=Vector((px+.02*math.cos(a),py+.02*math.sin(a),.1)); e=b+Vector((math.cos(a)*L*.7,math.sin(a)*L*.55,L*up+.03)); tube([b,(b+e)/2+Vector((0,0,.03)),e],.0017,green_l); leaf(.055,.048,green_l,e,(random.uniform(-.4,.4),random.uniform(-.5,.3) if not dirty else 1,a),.5)
if not dirty:
    # bowl of lemons, board, soap, folded towel
    bowl(.14,.085,(-.78,-.3,0),teal); lem=N('lemon'); lem.p(Base_Color=hexc('#e0b62c'),Roughness=.42,Subsurface_Weight=.1,Subsurface_Scale=.01); lem.bump(lem.noise(90,2,.5,lem.coord('Object')),.25,.002)
    for i,(x,y,z,a,b_) in enumerate(((-.84,-.32,.085,.3,.4),(-.74,-.25,.085,1.4,.2),(-.73,-.35,.09,2.3,.5),(-.79,-.29,.135,.9,1.0),(-.83,-.24,.09,2.9,.3))):
        vs=[(.0001,-.046),(.008,-.043),(.02,-.033),(.03,-.014),(.032,.004),(.027,.022),(.016,.036),(.007,.042),(.0001,.046)]; lathe(vs,(x,y,z),lem.m,40,(math.pi/2,b_,a))
    R=(math.radians(-9),0,0)
    box((.36,.022,.5),(-1.28,-.06,.25),oak,.01,rot=R); box((.25,.02,.36),(-1.1,-.1,.18),plain('board2','#5b3c26',.5),.009,rot=R)
    amber=N('amber'); amber.p(Base_Color=hexc('#7a3d12'),Roughness=.1,Transmission_Weight=.75,IOR=1.45)
    for x,h,mt in((-.27,.15,amber.m),(-.185,.15,stone)):
        lathe([(.0001,0),(.031,0),(.034,.006),(.034,h-.03),(.028,h-.012),(.013,h),(.013,h+.014),(.0001,h+.014)],(x,-.12,0),mt); cyl(.0145,.018,(x,-.12,h+.02),dark); tube([(x,-.12,h+.03),(x,-.12,h+.06),(x,-.155,h+.062)],.0042,dark)
        box((.045,.001,.05),(x,-.1545,h*.48),plain('label'+str(x),'#e5dfd0' if mt!=stone else '#33504f',.7),0)
    tw_=fabric('towel','#d8d3c4',300,.4); tw2=fabric('towel2','#49716c',300,.4)
    for i in range(8): soft((.25-.004*(i%3),.18-.006*(i%2),.0135),(.84+.003*math.sin(i*2),-.36+.002*math.cos(i*3),.0065+i*.0118),(tw2 if i in(3,4) else tw_),(0,0,.02*math.sin(i*1.7)),power=5,seed=i,wob=.0035)
else:
    grease=plain('food','#8a4a22',.35); dull=plain('dull','#bdb7a7',.45); dull2=plain('dull2','#3c5654',.5)
    random.seed(3)
    for i in range(8): plate(.115,(-.66+random.uniform(-.012,.012),-.3+random.uniform(-.012,.012),.004+i*.017),dull if i%2 else dull2,(random.uniform(-.05,.05),random.uniform(-.05,.05),0))
    bowl(.085,.06,(-.66,-.3,.15),dull,(.1,.12,0)); mug((-.645,-.3,.175),dull2,1,(.25,.3,0))
    for i in range(3): bowl(.1-.006*i,.07,(-1.02+.01*i,-.3,i*.03),dull2 if i%2 else dull,(.03*i,-.05*i,0))
    # pan
    lathe([(.0001,0),(.1,0),(.13,.045),(.134,.046),(.127,.043),(.098,.008),(.0001,.007)],(-.3,-.44,.002),dark); tube([(-.19,-.5,.045),(-.1,-.55,.06),(.0,-.6,.064)],.011,dark); cyl(.09,.006,(-.3,-.44,.013),grease)
    # dishes in the sink
    for i in range(5): plate(.115,(SX-.12+i*.055,SY-.02,-.13+.01*i),dull if i%2 else dull2,(random.uniform(-.2,.2),.95-.1*i,.2))
    lathe([(.0001,0),(.11,0),(.115,.01),(.115,.13),(.112,.13),(.108,.012),(.0001,.01)],(SX+.17,SY,-.16),steel,rot=(.25,-.35,0)); mug((SX+.02,SY-.1,-.06),dull,.3,(1.1,.3,0))
    lathe([(.0001,0),(.03,0),(.036,.1),(.034,.1),(.028,.004),(.0001,.003)],(-.05,-.2,0),dull); mug((-.43,-.14,0),dull2,-2); mug((.8,-.42,.04),dull,0,(0,math.pi/2,.5))
    # bottle, sponge, cloth, cutlery, peel
    lathe([(.0001,0),(.035,0),(.037,.01),(.037,.16),(.014,.21),(.014,.27),(.0001,.27)],(-.89,-.1,0),plain('bottle','#2e4a30',.2)); lathe([(.0001,0),(.03,0),(.032,.01),(.032,.14),(.012,.18),(.012,.2),(.0001,.2)],(.8,-.12,.033),plain('bottle2','#b9b29a',.4),rot=(0,math.radians(90),.9))
    soft((.1,.065,.03),(-.1,-.48,.015),plain('sponge','#a98b32',1),(0,0,.5),power=7,wob=.004); rag=fabric('rag','#8a8371',200,.4); cloth(3,(.98,-.47,.0),rag,1,.46)
    for i in range(6): x,y,a=random.uniform(-1.2,-.1),random.uniform(-.58,-.45),random.uniform(0,3); tube([(x,y,.005),(x+.08*math.cos(a),y+.08*math.sin(a),.009),(x+.17*math.cos(a),y+.17*math.sin(a),.005)],.004,steel,[.7,.6,1.6])
    for i in range(70): x,y=random.gauss(-.5,.5),random.uniform(-.6,-.05); (x<SX-SW/2-.02) and soft((random.uniform(.006,.016),random.uniform(.005,.012),.006),(x,y,.003),grease,(0,0,i),n=4,wob=0)
    box((.24,.24,.04),(-1.35,-.2,.02),plain('card','#8b6740',.9),.003,rot=(0,0,.3)); box((.24,.24,.006),(-1.34,-.07,.15),plain('card2','#8b6740',.9),.003,rot=(math.radians(98),0,.3))
# light: a large window on the left and the room behind
sun((38,-58,0),5.2 if not dirty else 1.9,2.2,'#ffe7c6' if not dirty else '#dcd9cc')
world('#d5e0e2' if not dirty else '#b4b3a8',.55 if not dirty else .5)
area((-3.1,-1.4,1.3),(0,-.2,.2),(1.6,2.0),105 if not dirty else 62,'#e6eff2' if not dirty else '#cfcfc0'); area((1.8,-3.2,1.9),(0,-.1,.3),(2.5,1.6),42 if not dirty else 30,'#f6ead6' if not dirty else '#d2cbb8')
# something for the metal and the tiles to reflect
box((.02,2.4,2.2),(-3.6,-1.6,.9),plain('win','#000000',1,Emission_Color=hexc('#dfeaee'),Emission_Strength=2.2 if not dirty else 1),0); box((8,.05,4),(0,-5,1),plain('back','#9a9d94',.9),0)
if cam=='main': camera((-.06,-2.35,.62),(-.06,0,.335),36)
elif cam=='detail': camera((-.62,-1.05,.33),(.2,-.1,.17),42,3.2,(.26,-.15,.2))
render(out,W,H,S,(.05 if not dirty else .2))
