import bpy,bmesh,sys,math,random,os,time,json
from mathutils import Vector as V3,Matrix,Euler,noise
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from tl import *
W,H,SPP=map(int,sys.argv[1:4]); OUT=sys.argv[4]; FRAMES=eval(sys.argv[5]); os.makedirs(OUT,exist_ok=True)
T0=time.time(); AMP=json.load(open(HERE+'/amp.json'))
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; pi=math.pi
def ss(a,b,x): t=max(0,min(1,(x-a)/(b-a))); return t*t*(3-2*t)
def mix(a,b,t): return a+(b-a)*t
def mv(a,b,t): return tuple(mix(p,q,t) for p,q in zip(a,b))
def bs(m): return next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED')
def mat(name,col,rough=.5,metal=0,emit=0,bump=0,scale=8,var=.35):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; p=bs(m)
    p.inputs['Base Color'].default_value=(*col,1); p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal
    if emit: p.inputs['Emission Color'].default_value=(*col,1); p.inputs['Emission Strength'].default_value=emit
    if bump:
        t=n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=scale; t.inputs['Detail'].default_value=5
        tc=n.new('ShaderNodeTexCoord'); l.new(tc.outputs['Object'],t.inputs['Vector'])
        b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; l.new(t.outputs[0],b.inputs['Height']); l.new(b.outputs[0],p.inputs['Normal'])
        c=n.new('ShaderNodeValToRGB'); e=c.color_ramp.elements; e[0].position=.35; e[1].position=.65
        e[0].color=(*[x*(1-var) for x in col],1); e[1].color=(*[min(1,x*(1+var)) for x in col],1); l.new(t.outputs[0],c.inputs[0]); l.new(c.outputs[0],p.inputs['Base Color'])
    return m
def emi(name,col,s):
    m=mat(name,col,.6,0,s or .001); bs(m).inputs['Base Color'].default_value=(*[x*.25 for x in col],1); return m
WHITE=mat('white',(.93,.93,.93),.25); BLACK=mat('black',(.006,.006,.008),.18); BROWH=mat('brow',(.03,.015,.01),.7)
def reg(o,par): 
    sc.collection.objects.link(o)
    if par: o.parent=par
    return o
def empty(loc=(0,0,0),par=None): o=bpy.data.objects.new('e',None); o.location=loc; return reg(o,par)
def nobj(bm,loc,m,par=None,rot=(0,0,0),smooth=True):
    me=bpy.data.meshes.new('m'); bm.to_mesh(me); bm.free(); me.materials.append(m)
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=bpy.data.objects.new('o',me); o.location=loc; o.rotation_euler=rot; return reg(o,par)
def box(sz,loc,m,par=None,bev=.03,rot=(0,0,0)):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1,matrix=Matrix.Diagonal((*sz,1))); o=nobj(bm,loc,m,par,rot,bev>0)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=min(bev,min(sz)*.45); b.segments=3
    return o
C_={}
def ball(rad,loc,m,par=None,scale=(1,1,1),seg=24,rot=(0,0,0)):
    if (seg,m.name) not in C_:
        bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=seg//2,radius=1); t=nobj(bm,(0,0,0),m); C_[seg,m.name]=t.data; bpy.data.objects.remove(t)
    o=bpy.data.objects.new('o',C_[seg,m.name]); o.location=loc; o.scale=[rad*k for k in scale]; o.rotation_euler=rot; return reg(o,par)
def cyl(rad,dep,loc,m,par=None,rot=(0,pi/2,0),bev=.02,v=48,r2=None):
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=v,radius1=rad,radius2=rad if r2 is None else r2,depth=dep); o=nobj(bm,loc,m,par,rot)
    b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=2; b.limit_method='ANGLE'; b.harden_normals=True; return o
FONT=bpy.data.fonts.load(HERE+'/../Poppins-SemiBold.ttf')
def text(s,size,loc,m,par=None,rot=(pi/2,0,0),ext=.01,bev=0,outline=False):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.font=FONT; c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=ext; c.bevel_depth=bev; c.materials.append(m)
    if outline: c.fill_mode='NONE'; c.extrude=0
    o=bpy.data.objects.new('t',c); o.location=loc; o.rotation_euler=rot; return reg(o,par)
def arc(m,par,loc,r=.1,th=.012):
    bm=bmesh.new(); n=14;rings=[]
    for i in range(n+1):
        a=pi*1.15+(pi*.70)*i/n; c=V3((math.cos(a)*r,0,(math.sin(a)+.75)*r)); d=V3((math.cos(a),0,math.sin(a)))
        rings.append([bm.verts.new(c+(d*math.cos(b)+V3((0,1,0))*math.sin(b))*th) for b in [k*pi/4 for k in range(8)]])
    for a,b in zip(rings,rings[1:]):
        for k in range(8): bm.faces.new((a[k],a[(k+1)%8],b[(k+1)%8],b[k]))
    return nobj(bm,loc,m,par)

def C(*c): return tuple(x/255 for x in c)
def lin(h): return tuple(((int(h[i:i+2],16)/255)/12.92 if int(h[i:i+2],16)<11 else ((int(h[i:i+2],16)/255+.055)/1.055)**2.4) for i in(0,2,4))
_M={}
def pm(h,rough=.38):
    if h not in _M: _M[h]=mat('c'+h,lin(h),rough)
    return _M[h]
def em(m,v): bs(m).inputs['Emission Strength'].default_value=v
def group(): return empty()
def tree(o):
    yield o
    for c in o.children: yield from tree(c)
# ---------- blocky people
class P:
    def __init__(s,name,skin,shirt,pants,hair,style,sc=1,faceless=False,extra=None,shoe='22262e'):
        s.root=empty(); s.body=empty((0,0,.74),s.root); S,SH_,PA,HA=pm(skin),pm(shirt),pm(pants),pm(hair); s.cols=[lin(skin),lin(shirt),lin(shirt),lin(pants)]; s.sc=sc; s.name=name
        box((.74,.40,.74),(0,0,.37),SH_,s.body,.05); s.head=empty((0,0,.74),s.body); box((.54,.50,.50),(0,0,.27),S,s.head,.10)
        s.arm=[];s.leg=[]
        for sx in(-1,1):
            a=empty((sx*.54,0,.68),s.body); box((.30,.34,.52),(0,0,-.20),SH_,a,.05); box((.28,.32,.24),(0,0,-.55),S,a,.05); s.arm.append(a)
            l=empty((sx*.19,0,.74),s.root); box((.35,.38,.60),(0,0,-.30),PA,l,.04); box((.36,.44,.17),(0,-.03,-.655),pm(shoe),l,.04); s.leg.append(l)
        H=s.head
        if style=='spiky':
            box((.60,.56,.15),(0,.01,.50),HA,H,.05); box((.60,.16,.40),(0,.23,.33),HA,H,.05)
            for i,x in enumerate((-.22,-.08,.07,.21)): box((.15,.16,.20),(x,-.21,.49-.02*(i%2)),HA,H,.04,(.35,.25*(i-1.5),0)); box((.15,.2,.18),(x,.02,.60),HA,H,.04,(.2,.2*(i-1.5),0))
        elif style in('long','beanie'):
            box((.62,.18,.86),(0,.24,.10),HA,H,.06); [box((.10,.40,.62),(sx*.29,.06,.17),HA,H,.04) for sx in(-1,1)]; box((.60,.54,.13),(0,.01,.50),HA,H,.05); (style=='long') and box((.58,.08,.14),(0,-.25,.47),HA,H,.03,(.1,.12,0))
            if style=='beanie': box((.65,.61,.20),(0,.01,.50),pm('ff2e4d'),H,.08); box((.52,.48,.14),(0,.02,.64),pm('ff2e4d'),H,.06); box((.67,.63,.09),(0,.01,.42),pm('ffffff'),H,.03)
        elif style=='flat': box((.58,.54,.14),(0,.01,.51),HA,H,.05); box((.58,.14,.34),(0,.23,.36),HA,H,.04)
        elif style=='bun': box((.60,.56,.15),(0,.01,.50),HA,H,.05); box((.60,.16,.40),(0,.23,.33),HA,H,.05); ball(.16,(0,.12,.66),HA,H)
        elif style=='cap': box((.60,.56,.17),(0,.01,.50),HA,H,.06); box((.50,.30,.05),(0,-.38,.44),HA,H,.02)
        elif style=='ctrl':
            box((.62,.58,.16),(0,.01,.50),HA,H,.04); box((.74,.70,.10),(0,.0,.62),HA,H,.04); box((.56,.24,.05),(0,-.36,.43),pm('050608'),H,.02); box((.63,.59,.05),(0,.01,.45),pm('e9b43a',.25),H,.01); box((.12,.03,.10),(0,-.36,.60),pm('e9b43a',.25),H,.02)
        if extra=='bag': box((.52,.22,.56),(0,.30,.38),pm('ffb020'),s.body,.07); box((.36,.08,.24),(0,.43,.28),pm('e88a10'),s.body,.04); [box((.09,.43,.60),(sx*.22,-.0,.42),pm('e88a10'),s.body,.02) for sx in(-1,1)]
        if extra=='jacket': box((.18,.02,.66),(0,-.205,.36),pm('ffffff'),s.body,.01); box((.76,.42,.10),(0,0,.05),pm('b3152f'),s.body,.03)
        if extra=='coat': box((.80,.46,.62),(0,.0,-.22),SH_,s.body,.05); [box((.05,.02,.05),(0,-.215,.15+.17*i),pm('e9b43a',.25),s.body,.01) for i in range(4)]; box((.12,.02,.44),(0,-.206,.50),REDG,s.body,.01)
        if extra=='tie': box((.10,.02,.46),(0,-.21,.45),pm('d02030'),s.body,.01)
        if extra=='stripe': box((.75,.41,.16),(0,0,.40),pm('ffffff'),s.body,.02)
        s.fl=faceless
        if not faceless:
            s.eye=[];s.pu=[];s.br=[]
            for sx in(-1,1):
                e=empty((sx*.125,-.253,.30),H); box((.15,.02,.19),(0,0,0),WHITE,e,.05); p=empty((0,-.012,0),e); box((.085,.012,.125),(0,0,0),BLACK,p,.03); box((.03,.008,.035),(.018,-.008,.03),WHITE,p,.008); s.eye.append(e);s.pu.append(p)
                s.br.append(box((.16,.025,.042),(sx*.125,-.262,.44),HA if hair!='f1c84b' else pm('8a5a12'),H,.012))
            s.sm=arc(BLACK,H,(0,-.258,.115),.075,.013); s.op=empty((0,-.255,.115),H); box((.17,.02,.13),(0,0,0),BLACK,s.op,.03); box((.10,.012,.04),(0,-.008,-.035),pm('e0405a'),s.op,.015); box((.13,.012,.025),(0,-.008,.045),WHITE,s.op,.005)
        s.tag=text(name,.17,(0,0,0),TAGM,None,ext=.002) if name else None
        s.objs=[o for o in tree(s.root) if o.type!='EMPTY']; s.vis=True
    def show(s,v):
        if v!=s.vis:
            s.vis=v
            for o in s.objs: o.hide_render=not v
        if s.tag and not v: s.tag.hide_render=True
    def put(s,t,loc,rz=0,arm=(0,0),az=(.06,.06),leg=(0,0),head=(0,0),lean=0,look=(0,0),brow=0,by=0,talk=0,smile=.6,wide=1,sit=0,sq=1,tag=True,roll=0,blink=True,down=0):
        s.show(True); k=s.sc; br=1+.012*math.sin(t*3+len(s.name or'x'))
        s.root.location=(loc[0],loc[1],loc[2]-sit*.28*k-down); s.root.rotation_euler=(lean if False else 0,roll,rz); s.root.scale=(k,k,k*sq*br); s.body.rotation_euler=(lean,0,0)
        for i in(0,1):
            s.arm[i].rotation_euler=(-arm[i],(1 if i==0 else -1)*az[i],0); s.leg[i].rotation_euler=(-(leg[i]+sit*1.5),0,0)
        s.head.rotation_euler=(head[0],0,head[1])
        if not s.fl:
            ph=(t+len(s.name or'x')*.77)%3.1; bl=1-math.exp(-((ph-1.4)/.055)**2) if blink else 1
            for i in(0,1): s.eye[i].scale=(wide,1,max(.08,bl)*wide); s.pu[i].location=(look[0]*.032,-.012,look[1]*.035); s.br[i].rotation_euler=(0,(1 if i==0 else -1)*brow,0); s.br[i].location.z=.44+by+.05*(wide-1)
            op=talk>.12
            for o in s.op.children: o.hide_render=not op
            s.sm.hide_render=op; s.op.scale=(mix(.75,1.1,min(1,talk)),1,max(.2,min(1.25,talk*1.15))); s.sm.scale=(1,1,smile if abs(smile)>.05 else .05)
        if s.tag:
            s.tag.hide_render=not tag; d=V3(cam.location)-V3(loc); s.tag.location=(loc[0],loc[1],loc[2]+2.32*k*sq-sit*.28*k-down); s.tag.rotation_euler=(pi/2,0,math.atan2(d.x,-d.y))
    def run(s,t,loc,rz=0,sp=17,amp=1,**k):
        w=math.sin(t*sp+len(s.name or'')*1.3); s.put(t,(loc[0],loc[1],loc[2]+.10*abs(math.cos(t*sp+len(s.name or'')*1.3))),rz,arm=k.pop('arm',(1.3*w*amp,-1.3*w*amp)),leg=(-1.0*w*amp,1.0*w*amp),lean=k.pop('lean',.16),**k)
REDG=emi('redg',(1,.03,.05),3); TAGM=emi('tag',(1,1,1),1.6)
cam_=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cam_); reg(cam,None); sc.camera=cam; cam.rotation_mode='QUATERNION'; cam_.clip_end=300; cam_.clip_start=.05
K=P('Léo','f2b888','1f7bff','23304f','6b3514','spiky',extra='bag'); N=P('Nina','ffcfa3','ff2e4d','20242e','17120f','beanie',.95,extra='jacket'); X=P('???','eceff5','10131c','0a0c12','10131c','ctrl',1.26,True,'coat','050608')
E_=[P('Tom_07','ffcfa3','22b35e','3a4a63','f1c84b','flat',1.0,extra='tie'),P('Maya','8a5230','ffb400','4b2a6b','17120f','long',.95),P('Papy','ffcfa3','8b6b4a','4a4a52','e8e8ee','flat',.93),P('Zoé','f2b888','b04dff','1d2b45','ff7a1a','bun',.9,extra='stripe'),P('Sam','6d3f22','ff6a00','2a3140','17120f','cap',1.02),P('Lina','ffcfa3','17c3c9','e9e9f2','6b3514','long',.9)]
ALL=[K,N,X]+E_
# ---------- burst cubes
CM=mat('cube',(.8,.8,.8),.35); n_=CM.node_tree.nodes; oi=n_.new('ShaderNodeObjectInfo'); CM.node_tree.links.new(oi.outputs['Color'],bs(CM).inputs['Base Color']); CM.node_tree.links.new(oi.outputs['Color'],bs(CM).inputs['Emission Color']); bs(CM).inputs['Emission Strength'].default_value=.9
rd=random.Random(4); CUB=[]
cb=box((1,1,1),(0,0,-9),CM,None,.08)
for i in range(110): o=bpy.data.objects.new('q',cb.data); reg(o,None); m=o.modifiers.new('b','BEVEL'); m.width=.08; m.segments=1; CUB.append((o,[rd.uniform(-1,1) for _ in range(9)]))
def burst(s,p,g=5.5,sit=True,pw=1,floor=0):
    for i,(o,r) in enumerate(CUB):
        if s<0 or s>3: o.hide_render=True; continue
        zz=(r[2]+1)*.5*(1.55 if sit else 2.0)+.15; a=1-math.exp(-s*3.2); v=(2.2*pw*r[3],2.0*pw*r[4]-.8*pw,2.4+2.2*r[5])
        z=p.root.location.z+zz+v[2]*s*.75-g*s*s*.5; z=max(floor+.05,z); sz=(.075+.055*(r[6]+1))*(1-ss(1.3,2.6,s)); o.hide_render=sz<.01
        o.location=(p.root.location.x+r[0]*.36+v[0]*a*.55,p.root.location.y+r[1]*.22+v[1]*a*.55,z); o.rotation_euler=(r[7]*9*a,r[8]*9*a,r[3]*6*a); o.scale=(sz,)*3; c=p.cols[i%4] if i%5 else (.15,.85,1); o.color=(*c,1)
# ---------- wagon interior
CAR=group(); W1=pm('8b9db8',.45); W2=pm('2b6fb3'); FL=pm('27334a',.32); YEL=pm('ffc21a',.3); STL=mat('steel',(.6,.63,.68),.25,1)
LIT=emi('lit',(1,.96,.88),6); CY=emi('cy',(.05,.75,1),4); 
box((3.6,30,.2),(0,0,-.1),FL,CAR,0); [box((3.5,.02,.01),(0,y*.75,.003),pm('1b2436'),CAR,0) for y in range(-18,14)]; [box((.05,30,.012),(q,0,.003),YEL,CAR,0) for q in(-.68,.68)]
box((3.6,30,.15),(0,0,3.18),pm('4a5670'),CAR,0)
for sx in(-1,1):
    box((.14,30,1.05),(sx*1.80,0,.52),W2,CAR,0); box((.14,30,.72),(sx*1.80,0,2.78),W1,CAR,0); box((.05,30,.05),(sx*1.71,0,1.07),W1,CAR,0)
    for y in range(-14,15,2): box((.16,.44,1.45),(sx*1.80,y,1.72),W1,CAR,.03)
    box((.10,30,.08),(sx*.95,0,3.06),LIT,CAR,0); cyl(.025,30,(sx*.72,0,2.55),STL,CAR,(pi/2,0,0),.002,12)
    for y in range(-13,14): box((.05,.10,.16),(sx*.72,y+.3,2.42),YEL,CAR,.02)
for y in(-7.4,-4.0,-.6,2.8,6.2): 
    for sx in(-1,1): cyl(.035,3.1,(sx*.72,y,1.55),YEL,CAR,(0,0,0),.002,14)
ENDY=8.6; box((3.6,.2,3.2),(0,ENDY,1.6),W1,CAR,0); box((1.2,.1,2.15),(0,ENDY-.12,1.08),W2,CAR,.03); box((.7,.06,.8),(0,ENDY-.17,1.55),pm('0b1524',.1),CAR,.04)
box((1.75,.16,.72),(0,ENDY-.18,2.62),pm('0a0d14'),CAR,.05); box((1.83,.12,.80),(0,ENDY-.15,2.62),YEL,CAR,.05); NUMM=emi('num',(1,.28,.02),7); text('PASSAGERS',.17,(0,ENDY-.28,2.86),TAGM,CAR,ext=.002)
NUM={k:text(k,.46,(0,ENDY-.28,2.56),NUMM,CAR,ext=.004) for k in('12','11','4','2','1')}
# seats pool (front = -y)
SR=pm('e8233a',.35); SD=pm('9e1024',.4); SE=[]
class Seat:
    def __init__(s):
        g=s.g=empty(); box((.80,.70,.16),(0,0,.50),SR,g,.05); box((.62,.52,.44),(0,.03,.22),pm('39445a'),g,.03); box((.80,.16,.95),(0,.36,.95),SR,g,.06); box((.60,.03,.62),(0,.27,.98),SD,g,.04); s.gl=box((.84,.05,.05),(0,-.36,.44),REDG,g,.01)
        [cyl(.07,.05,(x,y,.60),SR,g,(0,0,0),.012,16) for x in(-.22,.0,.22) for y in(-.2,.02)]; s.o=[o for o in tree(g) if o.type!='EMPTY']; s.show(False)
    def show(s,v):
        for o in s.o: o.hide_render=not v
    def at(s,x,y,rz=0,r=1,k=1): s.show(r>.02); s.g.location=(x,y,-1.45*(1-r)); s.g.rotation_euler=(0,0,rz); s.g.scale=(k,k,k*(1+.25*math.sin(min(1,r)*pi)))
SEATS=[Seat() for _ in range(16)]
def rows(n0=0): 
    j=n0
    for y in(-5.6,-2.2,1.2,4.6):
        for sx in(-1,1): SEATS[j].at(sx*1.22,y); j+=1
    return j
# streaks outside
STR=[]; pal=[(.05,.6,1),(1,.12,.5),(1,.45,.05),(.9,.95,1),(.35,.2,1)]; SM_=[emi(f's{i}',c,3.2) for i,c in enumerate(pal)]
for i in range(44): sx=-1 if i%2 else 1; o=box((.05,rd.uniform(.5,2.4),rd.uniform(.05,.40)),(sx*rd.uniform(2.6,4.5),0,rd.uniform(1.1,2.3)),SM_[i%5],None,0); STR.append((o,rd.uniform(0,30),rd.uniform(20,34)))
LAMP=[box((.05,.5,.16),((-1 if i%2 else 1)*2.4,0,1.9),emi(f'lamp{i}',(1,.4,.05),7),None,0) for i in range(6)]
# ---------- roof world
ROOF=group(); box((2.9,60,.3),(0,0,-.15),pm('75839b',.35),ROOF,.08); box((3.0,60,.5),(0,0,-.55),W2,ROOF,.05); [box((2.5,.08,.05),(0,y*1.1,.02),pm('8f9bb0'),ROOF,.01) for y in range(-26,20)]; [box((.10,60,.05),(sx*1.2,0,.03),CY,ROOF,0) for sx in(-1,1)]
for y in(-16,-8.5,7,14): box((1.0,1.4,.30),(0 if y>0 else .75,y,.15),pm('5b677d'),ROOF,.05)
box((160,200,.2),(0,0,-5),pm('0d1322',.9),ROOF,0); ball(3.2,(-13,62,20),emi('moon',(1,.93,.75),3.2),ROOF); 
[ball(.10,(rd.uniform(-60,60),80,rd.uniform(6,60)),TAGM,ROOF,seg=6) for _ in range(60)]
BLD=[]
for i in range(26):
    sx=-1 if i%2 else 1; h=rd.uniform(4,13); w=rd.uniform(2.5,4.5); g=empty((sx*rd.uniform(6.5,15),0,-5)); box((w,w,h),(0,0,h/2),pm(['1c2748','2a2150','14304a'][i%3],.7),g,0); 
    for z in range(int(h/1.1)):
        if rd.random()<.75: box((w*.7,.04,.34),(0,-w/2-.02,1+z*1.1),SM_[(i+z)%5] if rd.random()<.3 else emi_w,g,0) if False else box((w*rd.uniform(.3,.8),.05,.32),(rd.uniform(-.1,.1)*w,(-1)*(w/2+.02),1+z*1.1),SM_[[2,3,0,2,3][(i+z)%5]],g,0); box((.05,w*rd.uniform(.3,.8),.32),(-sx*(w/2+.02),0,1+z*1.1),SM_[[3,2,2,1,3][(i+z)%5]],g,0)
    BLD.append((g,i/26*110))
TUN=group(); RK=pm('6b7488',.9); emi('arch',(1,.25,.03),6); box((40,3,26),(-23.4,0,4),RK,TUN,0); box((40,3,26),(23.4,0,4),RK,TUN,0); box((6.9,3.2,15.45),(0,0,9.275),RK,TUN,0); HZ=[box((.62,.12,.75),(-3.1+.62*q+.0,1.6,2.05),bpy.data.materials['arch'] if q%2 else YEL,TUN,0,(0,.0,0)) for q in range(0)]; [box((.18,.2,8),(sx*3.4,-1.55,-2.5),bpy.data.materials['arch'],TUN,0) for sx in(-1,1)]; box((6.9,.2,.18),(0,-1.55,1.5),bpy.data.materials['arch'],TUN,0); box((6.8,.1,8),(0,-1.4,-2.5),pm('020203'),TUN,0)
# mirrored arch for a viewer standing on the +y side
[box((.18,.2,8),(sx*3.4,1.55,-2.5),bpy.data.materials['arch'],TUN,0) for sx in(-1,1)]; box((6.9,.2,.18),(0,1.55,1.5),bpy.data.materials['arch'],TUN,0); [box((.45,.08,.55),(-3.15+.7*q,1.56,2.05),YEL if q%2 else pm('0a0c12'),TUN,0) for q in range(10)]; text('DANGER',1.3,(0,1.6,3.3),TAGM,TUN,(pi/2,0,pi),.02)
# ---------- cab
CAB=group(); box((3.6,5,.2),(0,.4,-.1),FL,CAB,0); box((3.6,5,.15),(0,.4,3.0),W2,CAB,0); [box((.15,5,3),(sx*1.8,.4,1.5),W2,CAB,0) for sx in(-1,1)]; box((3.6,.15,3),(0,-2.0,1.5),W1,CAB,0); box((1.1,.08,2.1),(0,-1.9,1.05),W2,CAB,.03)
box((3.5,.7,.95),(0,2.35,.47),pm('39445a'),CAB,.05); box((3.4,.75,.10),(0,2.2,.98),pm('1b2436'),CAB,.03); box((3.6,.12,.5),(0,2.75,2.75),W2,CAB,0); [box((.12,.12,1.7),(x,2.75,1.85),W2,CAB,0) for x in(-1.72,1.72)]
BTM=emi('btn',(1,.02,.03),2.2); cyl(.27,.10,(0,2.12,1.06),YEL,CAB,(0,0,0),.02); BTN=cyl(.21,.14,(0,2.12,1.13),BTM,CAB,(0,0,0),.03); STX=text('STOP',.15,(0,2.12,1.205),WHITE,CAB,(0,0,0),.004)
for i in range(14): box((.10,.07,.05),(-1.4+i*.115+(.95 if i>6 else 0),2.12+.13*(i%2),1.05),[CY,NUMM,REDG,LIT][i%4],CAB,.01)
RAIL=[box((.10,60,.05),(x,33,-1.6),STL,CAB,0) for x in(-1,1)]; box((60,.1,30),(0,64,4),pm('0a1026'),CAB,0); box((60,60,.1),(0,33,-1.75),pm('11182a',.9),CAB,0); SLP=[box((3,.35,.06),(0,0,-1.66),pm('6b4a30'),None,0) for _ in range(14)]; GATE=[(box((.12,.12,5),(sx*3,0,1),SM_[i%5],None,0),i) for i in range(6) for sx in(-1,1)]
# ---------- platform
Q_=group(); box((50,8,.3),(0,-1.6,-.15),pm('aeb8c8',.5),Q_,0); box((50,.35,.012),(0,1.75,.006),YEL,Q_,0); [box((.03,8,.008),(x*1.3,-1.6,.004),pm('8c97a8'),Q_,0) for x in range(-16,17)]; box((50,.3,7),(0,7.2,2),pm('16203a'),Q_,0)
[(box((.35,.35,4.2),(x,.9,2.1),W2,Q_,.05)) for x in(-6.2,6.2)]; box((3.0,.12,.62),(-2.1,1.1,3.55),pm('0b3f8f'),Q_,.04); text('QUAI 12',.40,(-2.1,1.03,3.55),TAGM,Q_,ext=.004)
TRN=empty(); [box((40,.12,1.05),(0,2.5,.52+.0),SR,TRN,.02),box((40,.12,1.25),(0,2.5,2.95),SR,TRN,.02),box((40,.13,.12),(0,2.49,1.0),WHITE,TRN,0),box((40,2.6,.2),(0,3.9,3.6),pm('8f9bb0'),TRN,0),box((40,.1,3.2),(0,5.1,1.6),pm('ffe9c2'),TRN,0),box((40,2.6,.1),(0,3.8,0),FL,TRN,0)]
for x in range(-9,10): box((.62,.14,1.4),(x*2.2+1.1,2.5,1.7),SR,TRN,.03)
[box((40,.08,.08),(0,4.0,3.0),LIT,TRN,0)]; box((1.5,.10,.42),(0,2.42,2.85),pm('0a0d14'),TRN,.03); T1=text('PASSAGERS : 1',.17,(0,2.355,2.85),NUMM,TRN,ext=.003)
WLD=dict(car=[o for o in tree(CAR)],roof=list(tree(ROOF))+[o for g,_ in BLD for o in tree(g)],tun=list(tree(TUN)),cab=list(tree(CAB))+SLP+[o for o,_ in GATE],quai=list(tree(Q_))+list(tree(TRN)),stk=[o for o,_,_ in STR],lamp=LAMP)
WV={}
def world(*on):
    for k,v in WLD.items():
        if WV.get(k)!=(k in on):
            WV[k]=k in on
            for o in v: o.hide_render=k not in on
def num(k):
    for q,o in NUM.items(): o.hide_render=(q!=k) or not WV['car']
# ---------- lights
def light(t,col,size=1):
    d=bpy.data.lights.new('l',t); d.color=col; o=bpy.data.objects.new('l',d); reg(o,None)
    if t=='AREA': d.size=size
    else: d.shadow_soft_size=size
    return o
LK=light('AREA',(1,.93,.84),1.3); LR=light('AREA',(.3,.65,1),1.4); LP=light('AREA',(1,.25,.55),1.4); LT=light('AREA',(1,.95,.88),2.2); LX=light('POINT',(1,.05,.05),.25)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; bg=next(x for x in w.node_tree.nodes if x.type=='BACKGROUND')
def aim(o,p,q,e): o.location=p; o.rotation_euler=(V3(q)-V3(p)).to_track_quat('-Z','Y').to_euler(); o.data.energy=e*(V3(q)-V3(p)).length_squared
def look(pos,tgt,lens,roll=0,key=1,rim=1,top=1,amb=.35,ambc=(.55,.68,1),keyc=(1,.93,.84),rimc=(.3,.65,1),rimc2=(1,.25,.55)):
    from mathutils import Quaternion
    cam.location=pos; d=V3(tgt)-V3(pos); cam.rotation_quaternion=d.to_track_quat('-Z','Y')@Quaternion((0,0,1),roll); cam_.lens=lens
    for x in ALL:
        if x.tag: v=cam.location-x.tag.location; x.tag.rotation_euler=(pi/2,0,math.atan2(v.x,-v.y))
    f=d.normalized(); r=f.cross(V3((0,0,1))).normalized(); p=V3(pos); q=V3(tgt)
    aim(LK,p-r*.9+V3((0,0,.75)),q,10*key); LK.data.color=keyc; aim(LR,q+f*1.9+r*1.0+V3((0,0,.8)),q,16*rim); LR.data.color=rimc; aim(LP,q+f*1.9-r*1.0+V3((0,0,.6)),q,13*rim); LP.data.color=rimc2; aim(LT,q+V3((0,0,1.65)),q,6*top); bg.inputs[0].default_value=(*ambc,1); bg.inputs[1].default_value=amb
exec(open(HERE+'/pose.py').read())
sc.render.engine='CYCLES'; cy=sc.cycles; cy.samples=SPP; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.08; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.denoising_prefilter='FAST'; cy.denoising_quality='BALANCED'
cy.max_bounces=2; cy.diffuse_bounces=1; cy.glossy_bounces=1; cy.caustics_reflective=False; cy.caustics_refractive=False; cy.sample_clamp_indirect=3; cy.sample_clamp_direct=12; cy.seed=1; cy.use_light_tree=True
r=sc.render; r.use_persistent_data=True; r.resolution_x=W; r.resolution_y=H; r.fps=FPS; r.image_settings.color_mode='RGB'
sc.view_settings.look='AgX - High Contrast'; sc.view_settings.exposure=.12
exec(os.environ.get('X',''))
print('SETUP',round(time.time()-T0,1),len(sc.objects),flush=True)
for f in FRAMES:
    fp=f'{OUT}/{f:04d}.png'
    if os.path.exists(fp): continue
    t0=time.time(); pose(f); r.filepath=fp; bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-t0,1),flush=True)

