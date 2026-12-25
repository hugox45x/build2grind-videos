import bpy,sys,math,random,os,time
T0=time.time()
from mathutils import Vector
S='/tmp/claude-0/s/693854345591/scratchpad'
W,H,SPP=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
OUT=sys.argv[4]; os.makedirs(OUT,exist_ok=True)
FRAMES=eval(sys.argv[5]); CUTS=eval(sys.argv[6])   # cuts in seconds, len 5
FPS=24
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; r=random.Random(4)
def ss(a,b,x):
    t=max(0,min(1,(x-a)/(b-a))); return t*t*(3-2*t)
def mix(a,b,t): return a+(b-a)*t
def mat(name,col,rough=.55,metal=0,emit=0,bump=0,scale=3):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links
    p=next(x for x in n if x.type=='BSDF_PRINCIPLED')
    p.inputs['Base Color'].default_value=(*col,1); p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal
    if emit: p.inputs['Emission Color'].default_value=(*col,1); p.inputs['Emission Strength'].default_value=emit
    if bump:
        t=n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=scale; t.inputs['Detail'].default_value=6
        b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; l.new(t.outputs[0],b.inputs['Height']); l.new(b.outputs[0],p.inputs['Normal'])
        c=n.new('ShaderNodeValToRGB'); c.color_ramp.elements[0].position=.35; c.color_ramp.elements[1].position=.7
        c.color_ramp.elements[0].color=(*[x*.5 for x in col],1); c.color_ramp.elements[1].color=(*[min(1,x*1.35) for x in col],1)
        l.new(t.outputs[0],c.inputs[0]); l.new(c.outputs[0],p.inputs['Base Color'])
    return m
SKIN=mat('skin',(.62,.32,.17)); HOOD=mat('hood',(.02,.30,.30),.8,bump=.08,scale=60); PANT=mat('pant',(.03,.035,.06),.8)
SHOE=mat('shoe',(.85,.83,.78)); BAND=mat('band',(1,.45,.03),.6); HAIR=mat('hair',(.025,.012,.01),.6)
WHITE=mat('white',(.95,.95,.95),.25); BLACK=mat('black',(.005,.005,.005),.2); GOLD=mat('gold',(.95,.55,.12),.3,1)
IRON=mat('iron',(.05,.055,.07),.42,.7,bump=.25,scale=5); STEEL=mat('steel',(.6,.62,.66),.28,1)
ROCK=mat('rock',(.33,.22,.19),.9,bump=.7,scale=1.6); DARK=mat('dark',(.10,.065,.075),.9,bump=.9,scale=1.5)
CLOUD=mat('cloud',(.95,.88,.86),1); 
def link(o,par=None):
    if par: o.parent=par
    return o
def empty(loc,par=None):
    o=bpy.data.objects.new('e',None); sc.collection.objects.link(o); o.location=loc; return link(o,par)
import bmesh
from mathutils import Matrix
def newobj(bm,loc,rot,m,par,smooth=True):
    me=bpy.data.meshes.new('m'); bm.to_mesh(me); bm.free(); me.materials.append(m)
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=bpy.data.objects.new('o',me); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=rot
    return link(o,par)
def box(sz,loc,m,par=None,bev=.05,rot=(0,0,0)):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1,matrix=Matrix.Diagonal((*sz,1))); o=newobj(bm,loc,rot,m,par)
    b=o.modifiers.new('b','BEVEL'); b.width=min(bev,min(sz)*.45); b.segments=4
    return o
CACHE={}
def ball(rad,loc,m,par=None,scale=(1,1,1),seg=32,inst=False):
    if inst:
        if (seg,m.name) not in CACHE:
            bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=seg//2,radius=1); t=newobj(bm,(0,0,0),(0,0,0),m,None); CACHE[seg,m.name]=t.data; bpy.data.objects.remove(t)
        o=bpy.data.objects.new('o',CACHE[seg,m.name]); sc.collection.objects.link(o); o.location=loc; o.scale=[rad*k for k in scale]; return link(o,par)
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=seg//2,radius=rad); o=newobj(bm,loc,(0,0,0),m,par); o.scale=scale; return o
def cyl(rad,dep,loc,m,par=None,rot=(0,math.pi/2,0),bev=.04,v=64):
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=v,radius1=rad,radius2=rad,depth=dep); o=newobj(bm,loc,rot,m,par)
    b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3; b.limit_method='ANGLE'; b.harden_normals=True
    return o
def rockob(rad,loc,m,scale=(1,1,1),par=None,sub=4,amp=.25,seed=0):
    from mathutils import noise
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=rad)
    for v in bm.verts:
        d=v.co.normalized(); v.co*=1+amp*noise.noise(d*2.2+Vector((seed*7.1,0,0)))+amp*.4*noise.noise(d*6+Vector((0,seed*3.3,0)))
    o=newobj(bm,loc,(0,0,0),m,par); o.scale=scale; return o
class Hero:
    def __init__(s):
        s.root=empty((0,0,0)); s.legs=[]
        for x in(-.2,.2):
            box((.34,.36,.62),(x,0,.40),PANT,s.root); box((.36,.5,.16),(x,-.06,.08),SHOE,s.root,.06)
        s.body=empty((0,0,.70),s.root)
        box((.80,.44,.78),(0,0,.38),HOOD,s.body,.08); box((.46,.06,.2),(0,-.22,.2),HOOD,s.body,.03)
        ball(.30,(0,.12,.76),HOOD,s.body,(1.15,.9,.45))
        for x in(-.08,.08): box((.022,.022,.24),(x,-.235,.6),WHITE,s.body,.01)
        s.arms=[]
        for x in(-.53,.53):
            a=empty((x,0,.68),s.body); box((.27,.3,.56),(0,0,-.22),HOOD,a,.07); box((.24,.26,.2),(0,0,-.58),SKIN,a,.07); box((.265,.285,.07),(0,0,-.47),BAND,a,.03); s.arms.append(a)
        s.head=empty((0,0,.80),s.body)
        box((.70,.62,.64),(0,0,.33),SKIN,s.head,.11); box((.73,.65,.11),(0,0,.50),BAND,s.head,.04)
        q=random.Random(2)
        for i in range(46):
            x,y=q.uniform(-.3,.3),q.uniform(-.24,.28); ball(q.uniform(.09,.14),(x,y,.66+q.uniform(-.02,.09)),HAIR,s.head,seg=16,inst=True)
        for i in range(16): ball(.1,(q.uniform(-.32,.32),.31,q.uniform(.3,.62)),HAIR,s.head,seg=16,inst=True)
        # bandana tails
        box((.10,.32,.05),(.12,.46,.46),BAND,s.head,.02,(-.4,0,.3)); box((.10,.26,.05),(-.02,.44,.43),BAND,s.head,.02,(-.7,0,-.2))
        s.eyes=[];s.pup=[];s.brow=[]
        for x in(-.165,.165):
            e=empty((x,-.312,.30),s.head); ball(.095,(0,0,0),WHITE,e,(.9,.16,1.15)); p=ball(.045,(0,-.017,0),BLACK,e,(1,.18,1.2)); ball(.014,(.018,-.027,.03),WHITE,p,(1,.6,1),16)
            s.eyes.append(e); s.pup.append(p); s.brow.append(box((.19,.04,.042),(x,-.325,.425),HAIR,s.head,.015))
        s.mouth=box((.14,.03,.028),(0,-.312,.12),BLACK,s.head,.012); s.teeth=box((.22,.03,.075),(0,-.312,.12),WHITE,s.head,.02)
    def face(s,look=(0,0),blink=1,brow=0,by=0,strain=0,wide=1):
        for i in(0,1):
            s.eyes[i].scale=(wide,1,max(.06,blink)*wide); s.pup[i].location=(look[0]*.035,-.017,look[1]*.045)
            s.brow[i].rotation_euler=(0,(1 if i==0 else -1)*brow,0); s.brow[i].location.z=.425+by
        s.mouth.hide_render=strain>0; s.teeth.hide_render=strain<=0
def barbell(par,R=2.4,half=3.6,detail=True):
    cyl(.10,half*2+2.2,(0,0,0),STEEL,par)
    for sx in(-1,1):
        for k,(rr,d,c) in enumerate([(R,.5,IRON),(R*.82,.42,IRON),(R*.62,.36,IRON)]):
            x=sx*(half+k*.5); cyl(rr,d,(x,0,0),c,par,bev=.09)
            if detail: 
                cyl(rr*.93,d+.015,(x,0,0),BAND if k==0 else IRON,par,bev=.01); cyl(rr*.86,d+.05,(x,0,0),IRON,par,bev=.03)
        cyl(.32,.5,(sx*(half-.4),0,0),GOLD,par); cyl(.24,.4,(sx*(half+1.55),0,0),GOLD,par)
def cloud(loc,sc_,n=16,seed=0):
    q=random.Random(seed); g=empty(loc)
    for i in range(n):
        a=q.uniform(0,6.28); d=q.random()**.6
        ball(q.uniform(.5,1)*(1.25-d*.7),(math.cos(a)*d*2.6,math.sin(a)*d*1.5,q.uniform(-.15,.55)*(1-d)),CLOUD,g,seg=32,inst=True)
    g.scale=(sc_,)*3; return g
# ---- mountain set
hero=Hero(); BARZ=.78
bar=empty((0,0,BARZ)); barbell(bar)
rockob(9,(0,0,-9.5),ROCK,(1,.85,1),sub=6,amp=.05,seed=1)
top=cyl(6.3,1.2,(0,0,-.6),ROCK,rot=(0,0,0),bev=.3,v=40)
q=random.Random(9)
for i in range(46):
    a=q.uniform(0,6.28); d=q.uniform(4.6,6.6); 
    if abs(math.cos(a))<.45 and math.sin(a)<0: continue
    rockob(q.uniform(.2,.7),(math.cos(a)*d,math.sin(a)*d,0),ROCK,(1,1,.8),sub=3,seed=i)
for sx in(-1,1):   # rocks burying the plates
    for i in range(13): rockob(q.uniform(.28,.6),(sx*q.uniform(3.1,5.1),q.choice((-1,1))*q.uniform(1.6,2.7),0),ROCK,(1,1,.7),sub=3,seed=50+i)
minis=[]
for i,(x,y,z,k) in enumerate([(-13,34,-5,1.1),(12,30,-3.5,1.0),(-24,52,3,1.7),(22,58,5,1.8),(-3.5,74,3,2.0),(-36,80,-1,2),(38,84,0,2)]):
    g=empty((x,y,z)); g.scale=(k,)*3; g.rotation_euler.z=q.uniform(-.4,.4)
    rockob(4,(0,0,-9.0),ROCK,(1,1,2.3),g,5,.22,i+20); b=empty((0,0,1.5),g); barbell(b,2.0,2.2,False)
    box((.8,.5,1.1),(0,-1.6,1.1),[SHOE,BAND,PANT][i%3],g,.1); box((.7,.6,.65),(0,-1.6,2.0),SKIN,g,.1); box((.74,.64,.3),(0,-1.6,2.35),HAIR,g,.1)
clouds=[cloud((q.uniform(-60,60),q.uniform(9,105),q.uniform(-11,-6)),q.uniform(2.8,5),18,i) for i in range(48)]
clouds+=[cloud((x,y,z),k,20,90+i) for i,(x,y,z,k) in enumerate([(-26,70,15,2.6),(20,80,22,3),(-9,-13,-7,2.5),(9,-14,-8,2.5),(4,95,30,3)])]
MOUNT=[o for o in sc.objects if o.parent is None and o is not hero.root and o is not bar]
# ---- debris (shot 3)
deb=[(rockob(q.uniform(.035,.13),(0,0,-9),ROCK,sub=2,seed=i),q.uniform(-3.8,3.8),q.uniform(-1.6,1.4),q.uniform(1.2,4),q.uniform(0,.9)) for i in range(60)]
# ---- eye set (z offset far away)
E0=Vector((300,0,0)); eg=empty(E0); R=3.4
me=bpy.data.materials.new('iris'); me.use_nodes=True; n=me.node_tree.nodes; l=me.node_tree.links; p=next(x for x in n if x.type=='BSDF_PRINCIPLED')
tc=n.new('ShaderNodeTexCoord'); sep=n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Object'],sep.inputs[0])
def M(op,a,b):
    m=n.new('ShaderNodeMath'); m.operation=op
    for i,v in enumerate((a,b)):
        if isinstance(v,(int,float)): m.inputs[i].default_value=v
        else: l.new(v,m.inputs[i])
    return m.outputs[0]
X,Y=sep.outputs[0],sep.outputs[1]
rad=M('SQRT',M('ADD',M('MULTIPLY',X,X),M('MULTIPLY',Y,Y)),0)
ang=M('ARCTAN2',Y,X); nz=n.new('ShaderNodeTexNoise'); cmb=n.new('ShaderNodeCombineXYZ'); l.new(M('MULTIPLY',ang,7),cmb.inputs[0]); l.new(M('MULTIPLY',rad,.6),cmb.inputs[1]); l.new(cmb.outputs[0],nz.inputs['Vector']); nz.inputs['Scale'].default_value=1.6
rr=M('ADD',M('DIVIDE',rad,2.0),M('MULTIPLY',M('SUBTRACT',nz.outputs[0],.5),.35))
cr=n.new('ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].position=.12;e[0].color=(1,.75,.1,1);e[1].position=.55;e[1].color=(1,.16,.01,1)
z=e.new(.86);z.color=(.45,.02,.0,1);z=e.new(.97);z.color=(.04,.004,.004,1); l.new(rr,cr.inputs[0])
pw=n.new('ShaderNodeValue'); pw.outputs[0].default_value=.34  # pupil width
slit=M('ADD',M('POWER',M('DIVIDE',M('ABSOLUTE',X,0),pw.outputs[0]),2),M('POWER',M('DIVIDE',M('ABSOLUTE',Y,0),1.75),2))
mk=M('GREATER_THAN',slit,1); mx=n.new('ShaderNodeMixRGB'); mx.inputs[1].default_value=(0,0,0,1); l.new(mk,mx.inputs[0]); l.new(cr.outputs[0],mx.inputs[2])
l.new(mx.outputs[0],p.inputs['Emission Color']); l.new(mx.outputs[0],p.inputs['Base Color']); p.inputs['Emission Strength'].default_value=2.2; p.inputs['Roughness'].default_value=.08
eye=ball(R,(0,0,-1.2),me,eg,seg=96)
lids=[]
for s in(1,-1):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=R*1.06,segments=96,ring_count=64); o=bpy.context.object
    import bmesh; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,0),plane_no=(0,s,0),clear_inner=True); bm.to_mesh(o.data)
    o.data.materials.append(DARK); 
    for f in o.data.polygons:f.use_smooth=True
    so=o.modifiers.new('s','SOLIDIFY'); so.thickness=-.22; so.offset=1
    o.location=(0,0,-1.2); o.parent=eg; lids.append(o)
bpy.ops.mesh.primitive_grid_add(x_subdivisions=160,y_subdivisions=160,size=64,location=(0,0,0)); g=bpy.context.object; g.parent=eg; g.data.materials.append(DARK); g.data.polygons.foreach_set("use_smooth",[True]*len(g.data.polygons))
from mathutils import noise
for v in g.data.vertices:
    d=math.hypot(v.co.x/1.0,v.co.y/1.0); v.co.z=.25*noise.noise(v.co*.5)+.1*noise.noise(v.co*2)+.35*math.exp(-((d-3.6)/.7)**2)-(3 if d<2.7 else 0)
for i in range(44):
    a=q.uniform(0,6.28); d=q.uniform(3.7,4.6); rockob(q.uniform(.15,.5),(math.cos(a)*d,math.sin(a)*d,.15),DARK,par=eg,sub=3,seed=i)
EYE=[eg]
# ---- lights / world
def light(t,e,col,loc=(0,0,0),rot=(0,0,0),size=1):
    d=bpy.data.lights.new('l',t); d.energy=e; d.color=col; o=bpy.data.objects.new('l',d); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=rot
    if t=='SUN': d.angle=.03
    if t=='AREA': d.size=size
    return o
sun=light('SUN',4.2,(1,.74,.48),rot=(math.radians(58),0,math.radians(-42)))
under=light('AREA',0,(1,.28,.04),(0,.1,.05),(math.pi,0,0),5)
rim=light('AREA',700,(.25,.55,1),E0+Vector((3,9,5)),(math.radians(-60),0,math.radians(-15)),3)
moon=light('AREA',3000,(.35,.5,1),E0+Vector((-6,7,9)),(math.radians(-38),math.radians(-28),0),5)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; n=w.node_tree.nodes; l=w.node_tree.links
bg=next(x for x in n if x.type=='BACKGROUND'); tc=n.new('ShaderNodeTexCoord'); sp=n.new('ShaderNodeSeparateXYZ'); c=n.new('ShaderNodeValToRGB')
l.new(tc.outputs['Generated'],sp.inputs[0]); l.new(sp.outputs[2],c.inputs[0]); l.new(c.outputs[0],bg.inputs[0])
e=c.color_ramp.elements; e[0].position=0;e[0].color=(1,.50,.22,1);e[1].position=.7;e[1].color=(.02,.13,.55,1);z=e.new(.13);z.color=(1,.42,.32,1);z=e.new(.34);z.color=(.20,.34,.80,1)
cam_=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cam_); sc.collection.objects.link(cam); sc.camera=cam
def look(pos,tgt,lens,roll=0,focus=None,fs=2.8):
    cam.location=pos; qx=(Vector(tgt)-Vector(pos)).to_track_quat('-Z','Y'); cam.rotation_mode='QUATERNION'
    from mathutils import Quaternion
    cam.rotation_quaternion=qx@Quaternion((0,0,1),roll); cam_.lens=lens; cam_.clip_end=1000
    cam_.dof.use_dof=focus is not None
    if focus: cam_.dof.focus_distance=focus; cam_.dof.aperture_fstop=fs
def kids(o): 
    yield o
    for c in o.children: yield from kids(c)
SETS={'m':[o for t in MOUNT for o in kids(t)],'e':[o for t in EYE for o in kids(t)],'d':[d[0] for d in deb]}
def show(k,v):
    for o in SETS[k]: o.hide_render=not v
def pose(f):
    t=f/FPS; i=max(k for k in range(4) if t>=CUTS[k]-1e-6); u=(t-CUTS[i])/(CUTS[i+1]-CUTS[i]); s=t-CUTS[i]
    show('m',i<3); show('e',i==3); show('d',i==2)
    under.data.energy=0; moon.hide_render=rim.hide_render=i<3; sun.data.energy=4.2 if i<3 else .15; bg.inputs[1].default_value=.75 if i<3 else .035
    h=hero; h.root.location=(0,0,0); h.root.rotation_euler=(0,0,0); h.body.rotation_euler=(0,0,0); h.head.rotation_euler=(0,0,0); h.root.scale=(1,1,1)
    for a in h.arms: a.rotation_euler=(0,0,0)
    bar.location=(0,0,BARZ); bar.rotation_euler=(0,0,0)
    br=math.sin(t*3.2)*.012; sh=lambda k,a:a*noise.noise(Vector((t*9,k*13.7,0)))
    if i==0:
        h.root.location=(0,-3.6,0); h.root.rotation_euler.z=math.pi; h.body.scale=(1,1,1+br); h.head.rotation_euler=(-.22,0,.12*math.sin(t*1.5)); h.face()
        for k,a in enumerate(h.arms): a.rotation_euler=(.05*math.sin(t*2),(.1 if k==0 else -.1),0)
        e_=ss(0,1,u)*.75+u*.25
        look((mix(3.2,1.1,e_),mix(-14.5,-9.2,e_),mix(6.0,2.7,e_)),(0,mix(9,5,e_),mix(2.3,2.1,e_)),27)
    elif i==1:
        h.root.location=(0,-2.0,0); h.root.rotation_euler.z=.12
        up=ss(.45,.8,u); bl=1-math.exp(-((s-.45)/.06)**2)-math.exp(-((s-1.75)/.06)**2)
        h.head.rotation_euler=(mix(.10,-.10,up),0,mix(-.05,.32,up)); h.body.scale=(1,1,1+br)
        h.face((mix(0,.7,up),mix(-.5,.5,up)),bl,mix(-.12,.22,ss(.7,.95,u)),mix(.02,0,up))
        for k,a in enumerate(h.arms): a.rotation_euler=(0,(.08 if k==0 else -.08),0)
        look((mix(-.75,-.45,u),mix(-5.7,-4.9,u),mix(1.05,1.25,u)),(.12,-1.6,1.52),42,focus=mix(3.4,2.65,u),fs=1.6)
    elif i==2:
        pull=ss(.12,.5,u); lift=ss(.45,1,u)*.34; st=pull
        h.root.location=(sh(1,.03)*st,.62,0); lean=mix(.62,.26,pull); h.body.rotation_euler.x=lean; h.body.location.z=.70-.10*(1-pull)
        for k,a in enumerate(h.arms): a.rotation_euler=(-lean-mix(.55,.72,pull)-lift*.75,0,0)
        h.head.rotation_euler=(-lean*.75+sh(2,.06)*st-.08*pull,sh(3,.08)*st,0)
        h.face((0,-.2),mix(1,.42,st),.42*st,-.05*st,strain=st-.3)
        bar.location=(0,0,BARZ+lift+sh(4,.03)*st); bar.rotation_euler.y=sh(5,.012)*st
        under.data.energy=420*ss(.45,1,u); 
        for o,x,y,v,d0 in deb:
            tt=s-(CUTS[3]-CUTS[2])*.38-d0
            if tt<0: o.location=(0,0,-9)
            else: o.location=(x+x*.12*tt,y-.3*tt,max(.02,v*tt-3.2*tt*tt)); o.rotation_euler=(tt*5*x,tt*4,0)
        k=.035*st
        look((mix(1.3,.5,u)+sh(6,k),mix(-4.3,-3.3,u),mix(.75,.6,u)+sh(7,k)),(sh(8,k),.2,mix(1.22,1.38,u)),30,roll=sh(9,.03)*st)
    else:
        op=ss(.10,.24,u)*.30+ss(.36,.50,u)*.70
        op-=.55*math.exp(-((u-.72)/.022)**2)
        for o,sg in zip(lids,(-1,1)): o.rotation_euler.x=sg*math.radians(1+44*max(0,op))
        dx=mix(0,.0,u); lk=ss(.76,.84,u)
        eye.rotation_euler=(mix(.10,-.20,lk),mix(.12,0,lk),0); pw.outputs[0].default_value=mix(.62,.24,lk)
        h.root.location=E0+Vector((0,4.75,.38)); h.root.rotation_euler=(0,0,0)
        back=ss(.40,.5,u); h.body.rotation_euler.x=mix(.18,-.12,back); h.head.rotation_euler=(mix(.4,.25,back),0,0); h.face((0,-.8),1,-.3*back,.05*back,wide=1+.2*back)
        for k,a in enumerate(h.arms): a.rotation_euler=(-.35*back,(.15+.5*back)*(1 if k==0 else -1),0)
        k=.05*math.exp(-abs(u-.42)*9)
        look(E0+Vector((sh(1,k),mix(-9.4,-7.7,u),mix(10.8,9.4,u)+sh(2,k))),E0+Vector((0,.55,.3)),34)
# ---- render
sc.render.engine='CYCLES'; cy=sc.cycles; cy.samples=SPP; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.06; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'
cy.max_bounces=3; cy.diffuse_bounces=2; cy.glossy_bounces=2; cy.caustics_reflective=False; cy.sample_clamp_indirect=4; cy.seed=1
sc.render.use_persistent_data=True; sc.render.resolution_x=W; sc.render.resolution_y=H; sc.render.fps=FPS
try: sc.view_settings.look='AgX - Medium High Contrast'
except Exception as x: print(x)
sc.view_settings.exposure=.25
if os.environ.get('FAST'):
    q_=os.environ['FAST'].split(',')
    cy.adaptive_threshold=float(q_[0]); cy.max_bounces=int(q_[1]); cy.diffuse_bounces=min(1,int(q_[1])); cy.glossy_bounces=1
    cy.denoising_quality=q_[2]; cy.denoising_prefilter='FAST'
    if q_[3]=='1': cy.use_fast_gi=True; cy.fast_gi_method='REPLACE'; cy.ao_bounces_render=1; cy.ao_bounces=1
print('SETUP',round(time.time()-T0,1),flush=True)
for f in FRAMES:
    fp=f'{OUT}/{f:04d}.png'
    if os.path.exists(fp): continue
    t0=time.time(); pose(f); sc.render.filepath=fp; bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-t0,1),flush=True)
