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
K=P('Léo','f2b888','1f7bff','23304f','6b3514','spiky',extra='bag'); N=P('Nina','ffcfa3','ff2e4d','20242e','17120f','beanie',.95,extra='jacket')
E_=[P('Tom_07','ffcfa3','22b35e','3a4a63','f1c84b','flat',1.0,extra='tie'),P('Maya','8a5230','ffb400','4b2a6b','17120f','long',.95),P('Papy','ffcfa3','8b6b4a','4a4a52','e8e8ee','flat',.93),P('Zoé','f2b888','b04dff','1d2b45','ff7a1a','bun',.9,extra='stripe'),P('Lina','ffcfa3','17c3c9','e9e9f2','6b3514','long',.9),P('Milo','ffcfa3','ffd21f','2b6fb3','17120f','cap',.62)]
SH_X=[P(None,'6d3f22','ff6a00','2a3140','17120f','cap',1),P(None,'f2b888','e84393','2b2b55','ff7a1a','long',.95),P(None,'ffcfa3','2ecc71','5a3d1e','6b3514','spiky',1),P(None,'8a5230','f5f5f5','1c3f8f','17120f','bun',.95)]
G=P(None,'ffcfa3','ff7fbf','7a4fd0','c8642a','long',14,extra='stripe')
ALL=[K,N,G]+E_+SH_X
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
exec(open(HERE+'/world.py').read())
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

