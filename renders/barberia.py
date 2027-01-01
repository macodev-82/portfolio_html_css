import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
W,H,S=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); out=sys.argv[4]; cam=sys.argv[5]
reset(); random.seed(8)
# back wall at y=0, room towards -y, floor at z=0
wall=N('wall'); wall.p(Base_Color=wall.mix(wall.noise(2,5,.6,wall.coord('Object')),hexc('#22384f'),hexc('#2b4560')),Roughness=.8); wall.bump(wall.noise(120,3,.5,wall.coord('Object')),.06,.002)
brass=plain('brass','#b08d4c',.22,1); chrome=plain('chrome','#c9cdd0',.12,1); dark=plain('dark','#15181b',.45); white=plain('white','#e8e5dc',.3,Coat_Weight=.5)
walnut=wood('walnut','#2f1d12','#51341f','#6d4a2e',.38,(1.2,14,14)); walnutv=wood('walnutv','#2f1d12','#51341f','#6d4a2e',.38,(14,14,1.2))
lea=N('leather'); ln=lea.noise(150,3,.6,lea.coord('Object')); lea.p(Base_Color=lea.mix(lea.noise(3,4,.5,lea.coord('Object')),hexc('#7a3a1c'),hexc('#94502a')),Roughness=.42,Coat_Weight=.25,Coat_Roughness=.3); lea.bump(ln,.12,.002); leather=lea.m
box((8,.1,3.4),(0,.05,1.7),wall.m,0)
# wood panelling up to the counter
for i in range(40): box((.118,.022,1.02),(-2.4+i*.12,-.011,.51),walnutv,.006)
box((4.9,.05,.04),(0,-.025,1.04),walnut,.008)
# floor: black and white, slightly worn
for i in range(-9,10):
    for j in range(0,16): box((.298,.298,.02),(i*.3,-.15-j*.3,-.01),white if (i+j)%2 else dark,.002,seg=1)
box((9,7,.02),(0,-2.4,-.025),dark,0)
# round mirror with light around
MX,MZ=.0,1.72
o=lathe([(.0001,0),(.47,0),(.475,.004),(.47,.008),(.0001,.008)],(MX,-.05,MZ),plain('mirror','#dfe6ea',.02,1),96,(math.pi/2,0,0)); tube([(MX+.485*math.cos(a*math.pi/8),-.05,MZ+.485*math.sin(a*math.pi/8)) for a in range(16)],.016,brass,cyclic=True)
tube([(MX+.44*math.cos(a*math.pi/8),-.022,MZ+.44*math.sin(a*math.pi/8)) for a in range(16)],.012,plain('glow','#000000',1,Emission_Color=hexc('#ffd9a3'),Emission_Strength=16),cyclic=True)
# shelf and the barber's things
SZ=1.1; box((1.7,.26,.045),(0,-.14,SZ),walnut,.006); T=SZ+.0225
amber=N('amber'); amber.p(Base_Color=hexc('#8a4716'),Roughness=.08,Transmission_Weight=.7,IOR=1.45)
def bottle(x,y,r,h,mat,cap=dark,lab='#e5dfd0'):
    lathe([(.0001,0),(r*.94,0),(r,.006),(r,h*.72),(r*.8,h*.82),(r*.36,h*.9),(r*.36,h),(.0001,h)],(x,y,T),mat); cyl(r*.42,h*.16,(x,y,T+h*1.06),cap)
    l=lathe([(r*1.012,h*.16),(r*1.012,h*.56)],(x,y,T),plain('lab'+str(x),lab,.7));
bottle(.38,-.13,.038,.17,amber.m); bottle(.48,-.1,.032,.21,plain('grn','#2f5d4c',.15,Coat_Weight=.5),brass); bottle(.57,-.15,.04,.13,white,dark,'#22384f'); bottle(.67,-.11,.033,.18,amber.m,brass,'#c8323c')
# brush on its stand
def brush(x,y):
    lathe([(.0001,0),(.02,0),(.024,.01),(.018,.035),(.022,.055),(.016,.065),(.0001,.065)],(x,y,T),walnut); lathe([(.016,.063),(.024,.095),(.027,.115),(.02,.126),(.0001,.129)],(x,y,T),fabric('hair','#d8cdb4',600,.8))
brush(-.28,-.16)
lathe([(.0001,0),(.045,0),(.055,.012),(.06,.045),(.057,.045),(.05,.014),(.0001,.011)],(-.41,-.13,T),white)
# scissors and comb on a folded towel
for i in range(4): soft((.24,.16,.013),(-.66,-.14,T+.007+i*.0115),fabric('tw%d'%i,'#d8d3c4' if i!=2 else '#c8323c',300,.4),(0,0,.03*math.sin(i*2)),power=5,seed=i,wob=.003)
z=T+.056
for s in(-1,1):
    c=Vector((-.645,-.14,z)); d=Vector((math.cos(.5+s*.11),math.sin(.5+s*.11),0)); n_=Vector((-d.y,d.x,0))
    b=box((.1,.009,.003),c+d*.05+Vector((0,0,s*.0017)),chrome,.001,rot=(0,0,.5+s*.11)); e=c-d*.055; tube([c,c-d*.03,e],.0036,chrome)
    tube([e-d*.018+(d*math.cos(a*math.pi/4)+n_*math.sin(a*math.pi/4))*.018 for a in range(8)],.0036,chrome,cyclic=True)
cyl(.005,.007,(-.645,-.14,z),brass)
# striped pole on the wall, left
PX,PZ=-1.35,1.75
pm=N('pole'); pc=pm.n('ShaderNodeSeparateXYZ',{0:pm.coord('Object')}); at=pm.n('ShaderNodeMath',{0:pc.outputs[1],1:pc.outputs[0]},operation='ARCTAN2'); k=pm.n('ShaderNodeMath',{0:at,1:1/(2*math.pi)},operation='MULTIPLY'); zz=pm.n('ShaderNodeMath',{0:pc.outputs[2],1:3.2},operation='MULTIPLY'); ad=pm.n('ShaderNodeMath',{0:k,1:zz},operation='ADD'); fr=pm.n('ShaderNodeMath',{0:ad},operation='FRACT')
st=pm.ramp(fr,[(0,hexc('#b8242f')),(.25,hexc('#eeeae0')),(.5,hexc('#1f4f8f')),(.75,hexc('#eeeae0'))],'CONSTANT'); pm.p(Base_Color=st,Roughness=.25,Coat_Weight=1,Coat_Roughness=.03,Emission_Color=st,Emission_Strength=.35)
lathe([(.075,-.27),(.075,.27)],(PX,-.15,PZ),pm.m)
for s in(-1,1):
    lathe([(.0001,.27*s),(.082,.27*s),(.1,.28*s),(.1,.31*s),(.085,.33*s),(.07,.37*s),(.035,.4*s),(.0001,.405*s)][::s],(PX,-.15,PZ),chrome); tube([(PX,-.01,PZ+s*.3),(PX,-.08,PZ+s*.3)],.016,chrome)
# the chair
cx,cy=.0,-1.15; R=Matrix.Rotation(math.radians(-32),3,'Z')
def q(x,y,z): return tuple(R@Vector((x,y,0))+Vector((cx,cy,z)))
rz=math.radians(-32)
lathe([(.0001,0),(.3,0),(.31,.015),(.28,.04),(.09,.07),(.06,.12),(.055,.34),(.1,.38),(.0001,.38)],(cx,cy,0),chrome,80)
soft((.56,.54,.16),q(0,0,.47),leather,rot=(0,0,rz),power=5,wob=.004,seed=1); box((.58,.56,.03),q(0,0,.39),chrome,.012,rot=(0,0,rz))
for i,zc in enumerate((.66,.82,.98)): soft((.54,.13,.17),q(0,.27+.03*i,zc),leather,rot=(math.radians(-11),0,rz),power=5,wob=.004,seed=3+i)
soft((.3,.1,.15),q(0,.37,1.18),leather,rot=(math.radians(-11),0,rz),power=4.4,wob=.003,seed=9)
for s in(-1,1):
    tube([q(s*.1,.35,1.02),q(s*.1,.37,1.14)],.009,chrome); soft((.09,.44,.065),q(s*.335,-.02,.71),leather,rot=(0,0,rz),power=4.6,wob=.003,seed=12+s)
    tube([q(s*.335,-.18,.69),q(s*.335,-.2,.55),q(s*.3,-.16,.42)],.014,chrome); tube([q(s*.335,.15,.69),q(s*.335,.17,.55),q(s*.3,.15,.42)],.014,chrome)
    tube([q(s*.17,-.24,.4),q(s*.17,-.4,.3),q(s*.17,-.46,.17)],.014,chrome)
box((.42,.15,.02),q(0,-.47,.16),chrome,.006,rot=(math.radians(18),0,rz))
# plant on the right for life
# light
world('#9fb2c4',.28); area((-2.6,-2.6,2.5),(0,-.5,1),(1.6,1.6),95,'#ffe6c8'); area((2.8,-2.2,2.2),(0,-.6,.9),(1.2,2.0),48,'#cfe0f2'); area((0,-1.2,3.1),(0,-1,0),(1.6,.5),26,'#ffdcae')
box((10,.05,5),(0,-6,1.5),plain('back','#4a5563',.9),0); box((.02,2,2),(-4,-3,1.6),plain('win','#000000',1,Emission_Color=hexc('#ffe9cf'),Emission_Strength=2),0)
if cam=='pole': camera((-.72,-1.5,1.62),(-1.34,-.1,1.76),62,2.4,(-1.35,-.2,1.75))
elif cam=='tools': camera((-.36,-.88,1.5),(-.49,-.14,1.155),47,3.5,(-.55,-.15,1.15))
elif cam=='chair': camera((1.15,-3.7,1.25),(.02,-.95,.86),46,4,(.1,-1.2,.8))
render(out,W,H,S,.55)
