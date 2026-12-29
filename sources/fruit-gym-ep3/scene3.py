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
KSK=mat('kskin',(.23,.115,.04),.85,bump=.6,scale=55); KLIMB=mat('klimb',(.36,.19,.075),.7)
ASK=mat('ask',(.70,.24,.006),.5); ABUMP=mat('abump',(.95,.40,.012),.45); ALIMB=mat('alimb',(.92,.38,.012),.5); LEAF=mat('leaf',(.05,.33,.06),.5); 
FSK=mat('fsk',(.80,.02,.035),.28); SEED=mat('seed',(1,.72,.2),.4); FLIMB=mat('flimb',(.90,.10,.11),.4)
CSK=mat('csk',(.16,.075,.03),.95,bump=1,scale=22,var=.6); CLIMB=mat('climb',(.24,.12,.05),.8)
ORG=mat('org',(1,.29,.01),.4,bump=.25,scale=45,var=.1); LEM=mat('lem',(1,.77,.04),.4,bump=.2,scale=40,var=.1)
RED=mat('red',(.85,.04,.03),.45); TEAL=mat('teal',(.01,.42,.42),.5); PINK=mat('pink',(1,.2,.45),.5); GOLD=mat('gold',(1,.62,.12),.25,1)
TONG=mat('tong',(.75,.09,.1),.4); STEEL=mat('steel',(.65,.67,.7),.25,1); IRON=mat('iron',(.03,.032,.04),.4); IRON2=mat('iron2',(.10,.105,.12),.45)
FLOOR=mat('floor',(.052,.056,.07),.55,bump=.15,scale=3,var=.25); WALL=mat('wall',(.085,.10,.17),.8,bump=.1,scale=2,var=.12); WALL2=mat('wall2',(.30,.11,.05),.8,bump=.1,scale=2,var=.1); PAD=mat('pad',(.35,.02,.03),.45)
WOOD=mat('wood',(.33,.17,.07),.6,bump=.2,scale=4); PLAST=mat('plast',(.75,.73,.68),.5)
LEDC=emi('ledc',(.05,.75,1),6); LEDP=emi('ledp',(1,.12,.45),6); NEON=emi('neon',(1,.45,.05),7); NEP=emi('nep',(1,.012,.20),0); NE2=emi('ne2',(.03,1,.05),0); GLASS=emi('glass',(1,.62,.25),0); SCREEN=emi('screen',(.55,.8,1),4); CEIL=emi('ceil',(1,.95,.88),7); PUD=emi('pud',(.03,1,.05),0)
# watermelon stripes
MEL=mat('mel',(.03,.22,.04),.35); n=MEL.node_tree.nodes;l=MEL.node_tree.links; tc=n.new('ShaderNodeTexCoord');wv=n.new('ShaderNodeTexWave');wv.inputs['Scale'].default_value=1.6;wv.inputs['Distortion'].default_value=3;l.new(tc.outputs['Object'],wv.inputs[0]);cr=n.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].color=(.01,.09,.02,1);cr.color_ramp.elements[1].color=(.18,.5,.10,1);l.new(wv.outputs[0],cr.inputs[0]);l.new(cr.outputs[0],bs(MEL).inputs['Base Color'])
# kiwi flesh
KF=mat('kflesh',(.3,.6,.05),.35); n=KF.node_tree.nodes;l=KF.node_tree.links; tc=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeVectorMath');mp.operation='MULTIPLY';mp.inputs[1].default_value=(1/.40,0,1/.46);l.new(tc.outputs['Object'],mp.inputs[0]);ln=n.new('ShaderNodeVectorMath');ln.operation='LENGTH';l.new(mp.outputs[0],ln.inputs[0]);cr=n.new('ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].position=.20;e[0].color=(.88,.86,.50,1);e[1].position=.97;e[1].color=(.12,.30,.015,1);z=e.new(.30);z.color=(.50,.72,.10,1);z=e.new(.8);z.color=(.26,.56,.03,1);l.new(ln.outputs['Value'],cr.inputs[0]);l.new(cr.outputs[0],bs(KF).inputs['Base Color'])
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
# ---------- limbs
UC=None
class Limb:
    def __init__(s,m,r,hand=None,hr=.09,shoe=None):
        bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=16,radius1=1,radius2=.82,depth=1,matrix=Matrix.Translation((0,0,.5))); a=nobj(bm,(0,0,0),m); b=bpy.data.objects.new('o',a.data); reg(b,None)
        s.r=r; s.seg=[a,b]; s.j=[ball(r*1.02,(0,0,0),m) for _ in range(2)]; s.h=None; s.shoe=None
        if hand: s.h=ball(hr,(0,0,0),hand)
        if shoe: s.shoe=box((hr*1.7,hr*2.7,hr*1.25),(0,0,0),shoe,None,hr*.5)
        s.all=[a,b]+s.j+[x for x in(s.h,s.shoe) if x]
    def set(s,a,b,L,pole,rz=0,k=1):
        a,b=V3(a),V3(b); d=b-a; D=max(1e-4,d.length); u=d/D; h=math.sqrt(max(0,(L/2)**2-(min(D,L)/2)**2)); p=V3(pole); p=(p-u*p.dot(u)); p=p.normalized() if p.length>1e-4 else V3((0,0,1))
        m=(a+b)/2+p*h; r=s.r*k
        for o,x,y in((s.seg[0],a,m),(s.seg[1],m,b)):
            q=(y-x).to_track_quat('Z','Y'); o.matrix_world=Matrix.LocRotScale(x,q,V3((r,r,(y-x).length)))
        s.j[0].location=a; s.j[1].location=m
        for j in s.j: j.scale=(r*1.02,)*3
        if s.h: s.h.location=b
        if s.shoe: s.shoe.location=b+V3((math.sin(rz)*.06,-math.cos(rz)*.06,0)); s.shoe.rotation_euler=(0,0,rz)
def sphmesh(r,seg=64): bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=seg//2,radius=1,matrix=Matrix.Diagonal((*r,1))); return bm
def cut(bm,co,no,fill):
    g=bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=co,plane_no=no,clear_outer=True)
    if fill: bmesh.ops.edgeloop_fill(bm,edges=[e for e in g['geom_cut'] if isinstance(e,bmesh.types.BMEdge)])
def phyl(n):
    for i in range(n): z=1-2*(i+.5)/n; a=i*2.39996; q=math.sqrt(1-z*z); yield V3((q*math.cos(a),q*math.sin(a),z))
class Fruit:
    SPEC={'k':dict(r=(.46,.42,.53),leg=.30,ar=.050,lr=.062,hr=.085,al=.62,es=1.12,ez=.10,ex=.150,mz=-.17,lm='klimb',shoe=RED),
     'a':dict(r=(.60,.52,.86),leg=.52,ar=.125,lr=.11,hr=.16,al=1.10,es=1.15,ez=.34,ex=.17,mz=.03,lm='alimb',shoe=BLACK),
     'f':dict(r=(.50,.44,.60),leg=.50,ar=.052,lr=.062,hr=.085,al=.78,es=1.2,ez=.14,ex=.155,mz=-.14,lm='flimb',shoe=WHITE),
     'c':dict(r=(.62,.58,.62),leg=.46,ar=.095,lr=.10,hr=.13,al=.95,es=1.05,ez=.10,ex=.17,mz=-.20,lm='climb',shoe=BLACK),
     'o':dict(r=(.55,.52,.53),leg=.44,ar=.085,lr=.085,hr=.12,al=.95,es=1.1,ez=.08,ex=.16,mz=-.18,lm='org',shoe=TEAL),
     'l':dict(r=(.46,.44,.60),leg=.44,ar=.075,lr=.075,hr=.11,al=.95,es=1.05,ez=.10,ex=.145,mz=-.15,lm='lem',shoe=PINK),
     'm':dict(r=(.72,.66,.66),leg=.44,ar=.11,lr=.11,hr=.14,al=1.05,es=1.15,ez=.10,ex=.18,mz=-.20,lm='mel',shoe=RED)}
    def __init__(s,k):
        d=s.d=Fruit.SPEC[k]; s.k=k; s.root=empty(); s.b=empty((0,0,0),s.root); r=s.r=d['r']; B=s.b; LM=bpy.data.materials[d['lm']]
        s.phase=ord(k)*1.7
        if k=='k':
            bm=sphmesh(r); cut(bm,(0,-.5*r[1],0),(0,-1,0),True); nobj(bm,(0,0,0),KSK,B)
            bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=48,v_segments=24,radius=1,matrix=Matrix.Diagonal((r[0]*.835,.05,r[2]*.835,1))); nobj(bm,(0,-.5*r[1],0),KF,B)
            for i in range(22): a=i/22*2*pi; q=.33+.05*(i%2); math.sin(a)<-.1 or ball(.016,(math.cos(a)*q*r[0],-.5*r[1]-.046,math.sin(a)*q*r[2]),BLACK,B,(.6,.5,1.3),12,(0,-a+pi/2,0))
            bm=sphmesh([x*1.045 for x in r]); cut(bm,(0,-.5*r[1]-.062,0),(0,-1,0),True); cut(bm,(0,0,r[2]*.76),(0,0,1),False); cut(bm,(0,0,r[2]*.53),(0,0,-1),False); nobj(bm,(0,0,0),RED,B,smooth=False)
        elif k=='a':
            nobj(sphmesh(r),(0,0,0),ASK,B)
            bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=4,radius1=1,radius2=.12,depth=.5,matrix=Matrix.Translation((0,0,.2))); t=nobj(bm,(0,0,0),ABUMP,smooth=False); me=t.data; bpy.data.objects.remove(t)
            for p in phyl(230):
                if p.y<-.25 and ((p.x/.72)**2+((p.z-.27)/.50)**2)<1: continue
                if p.y<-.3 and abs(p.x)<.52 and -.80<p.z<-.10: continue
                q=V3([a*b for a,b in zip(p,r)]); nn=V3([a/b for a,b in zip(p,r)]).normalized(); o=bpy.data.objects.new('o',me); o.matrix_basis=Matrix.LocRotScale(q,nn.to_track_quat('Z','Y'),V3((.082,.082,.09))); reg(o,B)
            for j,z in enumerate((-.13,-.31,-.48)):
                for x in(-.125,.125): zz=z; y=-r[1]*math.sqrt(max(.01,1-(x/r[0])**2-(zz/r[2])**2)); ball(.12,(x*(1-.08*j),y+.02,zz),ABUMP,B,(1,.55,.72))
            for i in range(34):
                a=i*2.4; t=i/34; L=mix(.40,.85,t); tilt=mix(1.05,.05,t**.8); bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=8,radius1=.085,radius2=.004,depth=L,matrix=Matrix.Translation((0,0,L/2)));
                for v in bm.verts: v.co.y*=.35; v.co.y-=.25*(v.co.z**2)
                o=nobj(bm,(0,0,r[2]*.93),LEAF,B); o.rotation_euler=(Matrix.Rotation(a,3,'Z')@Matrix.Rotation(tilt,3,'X')).to_euler()
        elif k=='f':
            bm=sphmesh((1,1,1))
            shp=lambda p:V3((p.x*r[0]*(1.08+.34*p.z-.18*p.z*p.z),p.y*r[1]*(1.08+.34*p.z-.18*p.z*p.z),p.z*r[2]))
            for v in bm.verts: v.co=shp(v.co)
            nobj(bm,(0,0,0),FSK,B)
            for p in phyl(130):
                if p.y<-.3 and ((p.x/.62)**2+((p.z-.08)/.48)**2)<1: continue
                if p.z>.86: continue
                ball(.022,shp(p)*1.003,SEED,B,(.7,.7,1.3),12)
            for i in range(9):
                a=i/9*2*pi; o=ball(.2,(math.cos(a)*.2,math.sin(a)*.2,r[2]*.93),LEAF,B,(1.25,.55,.14),16); o.rotation_euler=(0,.42,a)
            cyl(.035,.22,(0,0,r[2]*1.08),LEAF,B,(.15,0,0))
            for sx in(-1,1):  # bow
                ball(.10,(.24+sx*.085,-.18,r[2]*.98),PINK,B,(1.05,.5,.8),16)
            ball(.045,(.24,-.21,r[2]*.98),PINK,B)
        else:
            m={'c':CSK,'o':ORG,'l':LEM,'m':MEL}[k]; nobj(sphmesh(r),(0,0,0),m,B)
            if k=='l': ball(.12,(0,0,r[2]*.98),LEM,B,(.8,.8,1.1))
            if k in'ol': ball(.12,(.08,0,r[2]*1.07),LEAF,B,(1.3,.6,.15),16,(0,-.4,0))
            if k=='m': cyl(.03,.2,(0,0,r[2]*1.05),LEAF,B,(.3,0,0))
            if k=='c':
                bm=sphmesh([x*1.05 for x in r]); cut(bm,(0,0,r[2]*.52),(0,0,-1),False); nobj(bm,(0,0,0),RED,B); cyl(.34,.035,(0,-.44,r[2]*.55),RED,B,(.12,0,0),.012)
                ball(.05,(.16,-.60,-.33),GOLD,B); 
            if k in'om': 
                bm=sphmesh([x*1.035 for x in r]); cut(bm,(0,0,r[2]*.72),(0,0,1),False); cut(bm,(0,0,r[2]*.52),(0,0,-1),False); nobj(bm,(0,0,0),WHITE if k=='m' else TEAL,B)
        # face
        def sy(x,z):
            if k=='k': return -.5*r[1]-.05
            if k=='f': 
                q=z/r[2]; w=1.08+.34*q-.18*q*q; return -r[1]*w*math.sqrt(max(.05,1-q*q-(x/(r[0]*w))**2))
            return -r[1]*math.sqrt(max(.05,1-(x/r[0])**2-(z/r[2])**2))
        E=d['es']; s.eyes=[];s.pup=[];s.brow=[]; s.lash=[]
        for sx in(-1,1):
            x=sx*d['ex']; e=empty((x,sy(x,d['ez'])-.005,d['ez']),B); e.rotation_euler.z=0 if k=='k' else sx*.28; ball(.115*E,(0,0,0),WHITE,e,(.92,.32,1.12)); p=empty((0,-.034*E,0),e); ball(.060*E,(0,0,0),BLACK,p,(1,.22,1.12)); ball(.02*E,(.022*E,-.013*E,.028*E),WHITE,p,(1,.4,1),12)
            s.eyes.append(e); s.pup.append(p); bw=box((.20*E,.05,.045*E),(x,sy(x,d['ez']+.15*E)-.035,d['ez']+.17*E),BROWH,B,.018); s.brow.append(bw)
            if k=='f':
                bw.scale=(.8,1,.5)
                for q in range(3): box((.014,.02,.085),(sx*(.055+.032*q),-.03,.125-.022*q),BLACK,e,.005,(0,sx*(.3+.3*q),0))
        mz=d['mz']; y=sy(0,mz)-.012; s.mz=mz; s.sm=arc(BLACK,B,(0,y,mz),.12*E,.014*E); s.op=empty((0,y,mz-.01),B); ball(.10*E,(0,0,0),BLACK,s.op,(1,.22,1)); ball(.062*E,(0,-.012,-.045*E),TONG,s.op,(1,.25,.62)); s.tee=box((.12*E,.02,.03*E),(0,-.022,.066*E),WHITE,s.op,.008)
        s.arm=[Limb(LM,d['ar'],LM,d['hr']) for _ in(0,1)]; s.leg=[Limb(LM,d['lr'],None,d['hr']*1.05,d['shoe']) for _ in(0,1)]
        s.objs=[]; 
        def kid(o):
            s.objs.append(o); [kid(c) for c in o.children]
        kid(s.root); [s.objs.extend(q.all) for q in s.arm+s.leg]; s.vis=True
    def show(s,v):
        if v!=s.vis:
            s.vis=v
            for o in s.objs: o.hide_render=not v
    def put(s,t,loc,rz=0,hands=None,world=False,lean=0,roll=0,look=(0,0),brow=0,by=0,smile=.6,talk=0,wide=1,sq=1,crouch=0,legs=True,blink=True,lie=None,feet=None,pole=None):
        s.show(True); d=s.d; r=s.r; sq*=1+.012*math.sin(t*3.1+s.phase); bz=d['leg']-crouch+r[2]*.93
        M=Matrix.Translation(loc)@Euler((0,0,rz)).to_matrix().to_4x4()
        if lie: M=lie
        B=Matrix.Translation((0,0,bz))@Euler((lean,roll,0)).to_matrix().to_4x4()
        s.root.matrix_world=M; s.b.location=(0,0,bz); s.b.rotation_euler=(lean,roll,0); s.b.scale=(1/math.sqrt(sq),1/math.sqrt(sq),sq); BS=B@Matrix.Diagonal((1/math.sqrt(sq),1/math.sqrt(sq),sq,1))
        al=d['al']
        if hands is None: hands=((-r[0]-.17,-.10,bz-al*.62),(r[0]+.17,-.10,bz-al*.62))
        for i,sx in enumerate((-1,1)):
            sh=M@BS@V3((sx*r[0]*.88,-.02,-.02 if s.k!='a' else .10)); h=V3(hands[i]) if world else M@V3(hands[i])
            dd=h-sh; h=sh+dd*min(1,al*.995/max(dd.length,1e-4)); pl=M.to_3x3()@V3(pole or (sx*1,.35,-.5)); s.arm[i].set(sh,h,al,pl,k=1)
            hp=M@BS@V3((sx*r[0]*.42,0,-r[2]*.78)); ft=M@V3((sx*r[0]*.50,0,.075) if not feet else feet[i]); s.leg[i].set(hp,ft,max(d['leg']*1.15,(ft-hp).length*1.01),M.to_3x3()@V3((sx*.3,-1,0)),rz)
        ph=(t+s.phase*.37)%3.3; bl=1-math.exp(-((ph-1.5)/.055)**2) if blink else 1
        for i in(0,1):
            s.eyes[i].scale=(wide,1,max(.07,bl)*wide); E=d['es']; s.pup[i].location=(look[0]*.042*E,-.034*E,look[1]*.05*E)
            s.brow[i].rotation_euler=(0,(1 if i==0 else -1)*brow,0); s.brow[i].location.z=d['ez']+.17*E+by
        op=talk>.12; 
        for o in s.op.children: o.hide_render=not op
        s.sm.hide_render=op; s.op.scale=(mix(.75,1.05,min(1,talk)),1,max(.15,min(1.15,talk*1.05))); s.sm.scale=(1,1,smile if abs(smile)>.05 else .05); s.sm.location.z=s.mz-(.0 if smile>0 else .02)
# ---------- gym
box((16,16,.2),(0,-2,-.1),FLOOR,None,0)
for x in range(-7,8,2): box((.018,15,.004),(x,-2,.002),IRON,None,0)
for y in range(-8,6,2): box((15,.018,.004),(0,y,.002),IRON,None,0)
box((15,.2,6),(0,5.1,3),WALL,None,0); box((.2,15,6),(-7.1,-2,3),WALL,None,0); box((.2,15,6),(7.1,-2,3),WALL,None,0)
box((15,.08,1.0),(0,4.98,.5),WALL2,None,0)
box((14.2,.06,.06),(0,4.95,1.04),LEDC,None,0); box((.06,12,.06),(-6.96,-1,1.04),LEDP,None,0); box((.06,12,.06),(6.96,-1,1.04),LEDP,None,0)
box((15,10.5,.1),(0,0,5.85),mat('ceilm',(.03,.035,.06),.9),None,0)
for y in(-3,-1,1,3): box((15,.18,.22),(0,y,5.66),IRON2,None,0)
ceil=[box((.35,6.5,.08),(x,1,5.4),CEIL,None,0) for x in(-4,0,4)]
SIGN=text('FRUIT GYM',1.15,(-1.2,4.9,3.95),NEON,ext=.05,bev=.012)
box((2.4,.05,1.5),(-5.2,4.96,2.6),IRON2); text('NO PAIN\nNO JUICE',.40,(-5.2,4.92,2.65),SEED)
def rack(x,y,rz=0):
    g=empty((x,y,0)); g.rotation_euler.z=rz
    for zz in(.45,.95,1.45):
        box((2.6,.42,.06),(0,0,zz),IRON2,g); 
        for i in range(5):
            X=-1.04+i*.52; R=.11+.018*(i%3); m=[RED,TEAL,IRON,SEED,PINK][(i+int(zz*2))%5]
            cyl(.03,.34,(X,-.05,zz+.03+R),STEEL,g); [cyl(R,.10,(X+q,-.05,zz+.03+R),m,g,v=20) for q in(-.14,.14)]
    for q in(-1.3,1.3): box((.07,.45,1.65),(q,0,.82),IRON,g)
rack(-4.7,4.4); rack(-1.4,4.4); 
cyl(.33,1.5,(-6.0,1.2,2.2),RED,None,(0,0,0),.08); cyl(.02,2.6,(-6.0,1.2,4.2),STEEL,None,(0,0,0))
for i,(x,y) in enumerate([(5.9,1.6),(6.1,2.4),(5.5,2.2),(-5.4,-.6)]): ball(.2+.02*i,(x,y,.22),[TEAL,RED,IRON,SEED][i]); cyl(.10,.05,(x,y,.50),STEEL,None,(pi/2,0,0),.02)
# door (right part of back wall)
DX=3.9; box((2.0,.16,3.5),(DX,4.98,1.75),WOOD); box((1.62,.10,3.3),(DX,4.88,1.67),IRON2)
box((1.22,.05,2.15),(DX,4.83,2.02),GLASS,None,0); DOOR=[]
for x in(-.66,.66): box((.09,.12,2.32),(DX+x,4.80,2.02),IRON)
for z in(.88,3.16): box((1.4,.12,.09),(DX,4.80,z),IRON)
HAND=box((.34,.08,.07),(DX+.56,4.70,1.25),GOLD); text('SORTIE',.22,(DX,4.84,3.62),NE2 if False else LEDC)
SIL=empty((DX,4.785,0)); SM=mat('sil',(.004,.003,.003),1)
ball(1,(0,0,1.62),SM,SIL,(.40,.006,.60)); 
for i in range(11): a=(i-5)*.20; bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=6,radius1=.075,radius2=.004,depth=.72,matrix=Matrix.Translation((0,0,.36))); o=nobj(bm,(a*.12,0,2.12),SM,SIL,(0,a,0)); o.scale=(1,.04,1-abs(a)*.25)
SA=ball(1,(.42,0,1.68),SM,SIL,(.085,.006,.30),24,(0,.25,0)); SILH=ball(.13,(.46,0,2.0),SM,SIL,(1,.04,1)); ball(1,(-.44,0,1.45),SM,SIL,(.095,.006,.36),24,(0,.30,0)); ball(.13,(-.53,0,1.15),SM,SIL,(1,.04,1))
# bench
BEN=empty((0,0,0)); box((.62,2.1,.16),(0,.2,.72),PAD,BEN,.06); box((.12,1.6,.5),(0,.2,.4),IRON2,BEN); box((.8,.12,.1),(0,-.7,.07),IRON2,BEN); box((.8,.12,.1),(0,1.1,.07),IRON2,BEN)
def tree(o): 
    yield o
    for c in o.children: yield from tree(c)
class Bar:
    def __init__(s,half=1.05,R=.55,plates=2,hollow=False,col=RED,r=.035,label=None):
        s.g=empty(); g=s.g; cyl(r,half*2+.75,(0,0,0),STEEL,g,v=16); s.cap=[]; s.x=[]
        for sx in(-1,1):
            for k in range(plates):
                x=sx*(half+k*.17); rr=R*(1-.18*k); m=[col,IRON,TEAL][k%3]
                if hollow and k==0:
                    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=False,segments=64,radius1=rr,radius2=rr,depth=.22); o=nobj(bm,(x,0,0),m,g,(0,pi/2,0)); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.045; so.offset=-1
                    cyl(rr-.02,.025,(x+sx*.095,0,0),m,g,v=64); cyl(rr-.05,.012,(x+sx*.078,0,0),PLAST,g,v=64); s.cap.append(cyl(rr-.03,.05,(x-sx*.08,0,0),m,g,v=64))
                    text('VRAI POIDS',.105,(x+sx*.066,0,.41),BLACK,g,(pi/2,0,-sx*pi/2),.001); text('100 g',.30,(x+sx*.066,0,.20),RED,g,(pi/2,0,-sx*pi/2),.004)
                else: cyl(rr,.15,(x,0,0),m,g,v=48)
                if k==plates-1 or (hollow and k==0): 
                    if label: text(label,rr*.5,(x+sx*(.112 if hollow and k==0 else .08),0,rr*.55),WHITE,g,(pi/2,0,sx*pi/2),.006)
            cyl(r*2,.12,(sx*(half-.17),0,0),STEEL,g,v=20)
        s.o=list(tree(g)); s.vis=True
    def show(s,v):
        if v!=s.vis:
            s.vis=v
            for o in s.o: o.hide_render=not v
    def at(s,loc,rot=(0,0,0),k=1): s.show(True); s.g.location=loc; s.g.rotation_euler=rot; s.g.scale=(k,)*3
CAPFIX=0
KING=Bar(1.25,.62,1,True,RED,.04,'100'); EMP=Bar(1.0,.3,0); B3=[Bar(.80,.40,2,False,c,.03) for c in(TEAL,RED,PINK)]
DB=empty(); cyl(.03,.34,(0,0,.12),STEEL,DB); [cyl(.12,.10,(q,0,.12),TEAL,DB) for q in(-.14,.14)]
PH=empty(); box((.20,.025,.36),(0,0,0),BLACK,PH,.02); box((.175,.004,.32),(0,.0145,0),SCREEN,PH,0); ball(.022,(.055,-.014,.13),IRON2,PH,(1,.3,1)); ball(.014,(-.05,-.014,.14),emi('rec',(1,.02,.02),12),PH,(1,.3,1))
# finale
EP=text('SAISON 2 ?',1.0,(-.05,4.8,4.12),NEP,ext=.09,bev=.015)
TWO=empty((0,1.5,0)); tw=text('FIN',2.25,(0,0,.86),NE2,TWO,ext=.22,bev=.05); PUDO=ball(1,(0,1.35,.0),PUD,None,(1.7,1.0,.02),48)
DRIP=[ball(1,(0,0,0),PUD,None) for _ in range(9)]
# lights
def light(t,e,col,loc,tgt=None,size=1,rot=None,sp=1):
    d=bpy.data.lights.new('l',t); d.energy=e; d.color=col; o=bpy.data.objects.new('l',d); reg(o,None); o.location=loc
    if tgt: o.rotation_euler=(V3(tgt)-V3(loc)).to_track_quat('-Z','Y').to_euler()
    if t=='AREA': d.size=size
    if t=='SPOT': d.spot_size=sp; d.spot_blend=.5; d.shadow_soft_size=.15
    return o
Lk=light('AREA',900,(1,.90,.78),(-3.5,-6,5.6),(0,0,.8),2.6); Lf=light('AREA',260,(.55,.75,1),(5,-6,3),(0,0,1),4); Lr=light('AREA',420,(.35,.7,1),(3.5,3.8,4.8),(0,-.5,1),2); Lr2=light('AREA',380,(1,.3,.55),(-4,3.8,4.6),(0,-.5,1),2)
Sp=light('SPOT',0,(1,.85,.6),(0,-.6,5.2),(0,0,0),sp=.62); Lg=light('POINT',0,(.1,1,.2),(0,.3,1.3)); Lg.data.shadow_soft_size=.7; Lp=light('AREA',0,(1,.1,.4),(0,4,4),(0,-1,.5),3)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; bg=next(x for x in w.node_tree.nodes if x.type=='BACKGROUND'); bg.inputs[0].default_value=(.45,.55,.8,1)
def em(m,v): bs(m).inputs['Emission Strength'].default_value=v
def mood(day,spot=0,ep=0,two=0,door=0,sign=1):
    n=1-day; Lk.data.energy=mix(26,760,day); Lk.data.color=mv((.35,.5,1),(1,.90,.78),day); Lf.data.energy=mix(75,170,day); Lf.data.color=mv((.22,.38,1),(.55,.75,1),day); Lr.data.energy=mix(260,420,day); Lr2.data.energy=mix(50,380,day); bg.inputs[1].default_value=mix(.06,.26,day)
    em(CEIL,mix(.0,5,day)); bs(CEIL).inputs['Base Color'].default_value=(.1,.1,.12,1); em(LEDC,mix(1.0,2.2,day)*sign); em(LEDP,mix(.8,2.2,day)*sign); em(NEON,mix(.6,1.7,day)*sign); Sp.data.energy=spot; em(NEP,2.2*ep); em(NE2,.55*two); em(PUD,.42*two); Lg.data.energy=110*two; Lp.data.energy=170*ep; em(GLASS,door)
cam_=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cam_); reg(cam,None); sc.camera=cam; cam.rotation_mode='QUATERNION'; cam_.clip_end=200
def look(pos,tgt,lens,roll=0,fs=None):
    from mathutils import Quaternion
    cam.location=pos; d=V3(tgt)-V3(pos); cam.rotation_quaternion=d.to_track_quat('-Z','Y')@Quaternion((0,0,1),roll); cam_.lens=lens*ZM.get(CN[0],1); cam_.dof.use_dof=fs is not None
    if fs: cam_.dof.focus_distance=d.length; cam_.dof.aperture_fstop=fs
F={k:Fruit(k) for k in'kafcolm'}; K,A,S,C,O,L,M_=[F[k] for k in'kafcolm']; bars=[KING,EMP]+B3
props={'bench':list(tree(BEN)),'db':list(tree(DB)),'ph':list(tree(PH)),'sil':list(tree(SIL)),'fin':[EP,tw,PUDO]+DRIP,'sign':[SIGN]}
SOL=[o for o in sc.objects]
def lie(loc): return Matrix.Translation(loc)@Euler((-pi/2,0,0)).to_matrix().to_4x4()
BIG=Bar(1.75,.66,2,False,IRON2,.045,'150'); 
BL=[]
for i,(x,y,r,m) in enumerate([(4.25,2.05,.36,RED),(6.1,2.0,.40,TEAL),(5.65,2.95,.44,SEED),(4.65,3.0,.42,PINK),(6.55,1.2,.30,SEED)]):
    BL.append(ball(r,(x,y,r),m)); q=cyl(r*1.012,.035,(x,y,r),WHITE,None,(.4*i,.3+i,0),.005); BL.append(q)
SWM=mat('sweat',(.35,.75,1),.1); SW=[ball(.028,(0,0,-3),SWM,None,(.8,.8,1.5),12) for _ in range(6)]
BAN=[box((.34,.03,.10),(.20,-.455,.60),WHITE,A.b,.02,(.25,0,.35+q)) for q in(0,)]+[cyl(.155,.20,(0,0,0),WHITE,None,(0,0,0),.02)]
STARS=[ball(.05,(0,0,-3),SEED,None,(1,1,1),8) for _ in range(5)]
ZM={'arrive':1.1,'run':1.15,'enter':1.2,'stage':1.12,'cheer':1.25,'dizzy':1.12,'lift':1.1}; CN=['']
bars.append(BIG)
props.update(balls=BL,sweat=SW,ban=BAN,stars=STARS)
for m,col in((NE2,(1,.37,.0)),(PUD,(1,.37,.0))): bs(m).inputs['Emission Color'].default_value=(*col,1); bs(m).inputs['Base Color'].default_value=(.25,.1,0,1)
Lg.data.color=(1,.5,.08)
def balled(x):
    for q in x.arm+x.leg:
        for o in q.all: o.hide_render=True
def pose(f):
    t=f/FPS; i=max(k for k in range(len(SH)) if t>=CUTS[k]-1e-6); a,b=CUTS[i],CUTS[i+1]; u=(t-a)/(b-a); s=t-a; n=SH[i][0]; CN[0]=n
    tk=lambda c: AMP[c][min(f,len(AMP[c])-1)]; sh=lambda k,q,sp=9:q*noise.noise(V3((t*sp,k*13.7,0))); wob=math.sin
    use=set(['sign']); P=use.update
    for x in F.values(): x.show(False)
    for x in bars: x.show(False)
    [setattr(x,'hide_render',True) for x in KING.cap]; KING.vis=True; KING.show(False)
    mood(1); Sp.location=(0,-.6,5.2)
    KB=-.263
    def sweat(x,y,z,k=1):
        P(['sweat'])
        for j,o in enumerate(SW): p=(t*1.3+j/6)%1; sx=-1 if j%2 else 1; o.location=(x+sx*(.30+.22*p),y-.30,z+.32+.10*math.sin(p*pi)-.28*p*p*2); o.scale=(.03*k,.03*k,.05*k)
    def crowd(ch,lk=(0,0),d=0):
        for x,p,r in((O,(-1.75,1.9+d,0),.30),(L,(-.75,2.5+d,0),.12),(M_,(1.60,2.2+d,0),-.20)):
            q=abs(wob(t*10+x.phase)); up=.35*q*ch; al=x.d['al']; x.put(t,(p[0],p[1],.16*q*ch),r,look=lk,talk=(.4+.5*q)*ch,smile=.9,sq=1+.05*q*ch,by=.04*ch,hands=((-.75,-.15,1.55+up),(.75,-.15,1.55+up)) if ch else None)
    if n=='fall':
        mood(.55,900); P(['bench']); tr=sh(1,.07,18); z=mix(2.02,1.62,ss(0,1,u)**1.5)+tr*.5; A.put(t,(0,0,0),lie=lie((0,-1.15,1.08)),hands=((-.72,.2,z),(.72,.2,z)),world=True,look=(0,.1),wide=1.25,brow=-.45,by=.06,smile=-1,talk=.75+.25*wob(t*20),feet=((-.55,.95,.35),(.55,.95,.35)))
        BIG.at((0,.2,z+.04),(0,tr*.9,0)); Lk.data.color=(1,.42,.28)
        look(mv((.9,-2.5,4.4),(.3,-1.7,3.9),u),(0,.30,1.35),23,sh(4,.10))
    elif n=='drop':
        mood(.30,1500); Sp.location=(1.4,-.8,5.2); BIG.at((0,.1,mix(2.5,1.35,u*u)),(.3*u,sh(1,.05,14),0)); Lk.data.color=(1,.35,.25)
        look(mv((3.7,-1.9,.55),(3.4,-1.6,.5),u),(1.75,.1,mix(2.1,1.35,u*u)),26,.08+sh(5,.05))
    elif n=='gasp':
        mood(.55,400); j=ss(0,.12,u); K.put(t,(-.50,-.1,0),.1,hands=((-.42,-.50,.92),(.40,-.50,.92)),look=(.15,.45),wide=1+.25*j,by=.09*j,brow=-.3,smile=-1,talk=.9*j,sq=1+.05*j); S.put(t,(.62,.15,0),-.1,hands=((-.42,-.50,1.12),(.42,-.50,1.12)),look=(-.15,.45),wide=1+.2*j,by=.07*j,brow=-.35,smile=-1,talk=.7*j); sweat(-.5,-.1,.85)
        look(mv((.05,-3.7,.95),(.05,-3.0,.98),ss(0,.8,u)),(.08,0,.98),26,.04)
    elif n=='dash':
        mood(.75); crowd(0,(0,.1),.9); w=t*24
        for x,X,ph in((K,-.55,0),(S,.62,1.2)): q=wob(w+ph); y=mix(1.6,-1.5,u)-(.35 if x is K else 0); lg=x.d['leg']; x.put(t,(X,y,.10*abs(q)),0,hands=((-.62,-.25+.3*q,lg+.70),(.62,-.25-.3*q,lg+.70)),look=(.1*(1 if x is K else -1),.1),wide=1.12,brow=.35 if x is K else -.2,by=.03,smile=-.5,talk=.5,lean=.18,feet=((-.24,.30*q,.10+.14*max(0,wob(w+ph+1.5))),(.24,-.30*q,.10+.14*max(0,-wob(w+ph+1.5)))))
        look(mv((.1,-6.0,.80),(.05,-5.2,.85),u),(.03,0,.95),27,sh(3,.05))
    elif n in('hold','holdf','heave'):
        mood(.8 if n=='heave' else .6,500 if n!='heave' else 0); P(['bench']); up=ss(.12,.55,u) if n=='heave' else 0; k=.35 if n=='heave' else 1; tr=sh(1,.05*k,18); z=1.56+.42*up+tr
        BIG.at((0,.2,z),(0,sh(2,.05*k,12),0)); A.put(t,(0,0,0),lie=lie((0,-1.15,1.08)),hands=((-.62,.2,z-.04),(.62,.2,z-.04)),world=True,look=(0,.3),wide=1.2,brow=-.4,by=.05,smile=-1,talk=.6,feet=((-.55,.95,.35),(.55,.95,.35)))
        kz=z-1.40+.02; K.put(t,(-1.10,-.05,kz),.08,hands=((-1.36,.16,z-.02),(-.86,.16,z-.02)),world=True,look=(.2,.7),wide=1.15,by=.05,brow=.3,smile=-1 if n!='heave' else 1,talk=0 if n!='heave' else .7,sq=1.05+tr,feet=((-.22,.12*wob(t*17),.08),(.22,-.12*wob(t*17),.08)))
        S.put(t,(1.10,-.05,0),-.08,hands=((.84,.16,z-.02),(1.38,.16,z-.02)),world=True,look=(-.5,.5),wide=1.12,brow=-.3 if n!='heave' else .2,smile=-1 if n!='heave' else 1,talk=tk('f') if n=='holdf' else (.7 if n=='heave' else 0),sq=1-.05+up*.08+tr); sweat(1.10,-.1,1.25) if n!='heave' else None
        if n=='heave':
            for x,X in((O,-1.12),(M_,1.18)): x.put(t,(X,.85,0),0,hands=((X-.3,.24,z-.02),(X+.3,.24,z-.02)),world=True,look=(0,.4),brow=.3,smile=1,talk=.8,sq=1+.06*up)
            L.put(t,(0,1.75,.1*abs(wob(t*9))),0,hands=((-.6,-.1,1.7),(.6,-.1,1.7)),smile=1,talk=.8)
            look(mv((0,-5.2,2.3),(0,-4.7,2.6),u),(0,.2,1.30),24,.03)
        elif n=='hold': look(mv((-.8,-4.0,2.75),(-.55,-3.5,2.7),u),(-.25,.1,1.15),24,sh(4,.06))
        else: look(mv((1.0,-3.2,1.2),(1.05,-2.75,1.2),u),(1.0,0,1.18),28,sh(4,.07))
    elif n=='arrive':
        mood(.85); w=t*22
        for x,X,Y,ph in((O,-1.05,1.0,0),(L,.05,.4,1.2),(M_,1.15,1.1,2.1)): q=wob(w+ph); lg=x.d['leg']; x.put(t,(X,Y+mix(3.0,-.9,u),.10*abs(q)),0,hands=((-.80,-.25+.3*q,lg+.9),(.80,-.25-.3*q,lg+.9)),look=(0,0),brow=.35,smile=1,talk=.8,lean=.15,feet=((-.28,.30*q,.10+.14*max(0,wob(w+ph+1.5))),(.28,-.30*q,.10+.14*max(0,-wob(w+ph+1.5)))))
        look(mv((0,-4.6,.75),(0,-4.2,.8),u),(.03,.4,1.0),24,sh(3,.05))
    elif n=='ask':
        mood(.75,200); S.put(t,(1.15,.9,0),-.3,look=(-.6,-.6),brow=-.35,smile=-.7,hands=((-.34,-.55,.92),(.34,-.55,.92))); K.put(t,(-1.05,.6,0),.2,look=(.8,.3),brow=-.25,smile=-.6); A.put(t,(0,0,0),0,hands=((-.92,-.35,1.15),(.62,-.72,1.95)),look=(.5*wob(t*1.7),.2),brow=-.25,by=.04,smile=-.4,talk=tk('a')); sweat(0,0,1.75,1.2)
        look(mv((.1,-4.2,1.25),(.05,-3.8,1.3),u),(0,0,1.32),25)
    elif n=='truth':
        mood(.45,600); S.put(t,(.72,-.25,0),-.50,hands=((-.30,-.62,.95),(.10,-.70,1.02)),look=(-.5,.75),brow=-.40,by=.03,smile=-.7,talk=tk('f')); A.put(t,(-.62,.45,0),.35,look=(.6,-.65),brow=-.2,by=.05*ss(.5,.8,u),wide=1+.12*ss(.5,.8,u),smile=-.7)
        look(mv((.25,-3.9,1.15),(.28,-3.2,1.18),u),(.08,0,1.22),25)
    elif n in('arms','arms2'):
        mood(.22,1600); q=wob(t*1.5); A.put(t,(0,0,0),0,hands=((-.42,-.92,1.12+.02*q),(.42,-.92,1.12-.02*q)),pole=(1,0,-1),look=((-.6 if u<.5 else .6) if n=='arms' else 0,-1),brow=-.42,by=.02,smile=-1,sq=.97,lean=.10,blink=n!='arms')
        if n=='arms': look(mv((0,-4.6,1.2),(0,-4.0,1.25),u),(0,0,1.20),25)
        else: look(mv((.35,-2.6,1.45),(.2,-2.2,1.5),u),(0,0,1.45),27,.03)
    elif n=='turn':
        mood(.45,900); Sp.location=(1.0,1.2,5.2); q=ss(.15,.45,u); C.put(t,(.95,1.7,0),-.25,look=(-.6,-.1),brow=.42,smile=-.5,hands=((-.3,-.72,.80),(.3,-.72,.74))); A.put(t,(-.75,-.2,0),mix(.0,.95,q),look=(mix(-.2,.95,q),0),brow=mix(-.3,.40,q),smile=-1)
        look(mv((-.2,-4.8,1.25),(0,-4.3,1.25),u),(.05,.4,1.2),25)
    elif n=='bitter':
        mood(.20,2400); C.put(t,(0,0,0),0,hands=((-.62,-.55,.95+.06*wob(t*7)*tk('c')),(.62,-.55,1.05)),look=(0,0),brow=.42,smile=-.8,talk=tk('c'),lean=.07)
        look(mv((-.35,-3.5,.80),(-.1,-2.6,.90),u),(0,0,1.03),29,-.04)
    elif n in('finger','finger2'):
        mood(.85); g=n=='finger2'; h=1.42+.05*wob(t*5) if g else mix(.66,1.0,ss(.5,1,u)); KING.at((0,-.02 if g else -.35,h),(0,.10*wob(t*4) if g else 0,0)); [setattr(x,'hide_render',True) for x in KING.cap]
        K.put(t,(0,0,0),0,hands=((-.62,-.12,.50),(.05,-.05,h-.09)) if g else ((-.35,-.38,h),(.35,-.38,h)),look=(0,.1) if g else (0,-.5),brow=.0,by=.06 if g else 0,wide=1.12,smile=1,talk=tk('k')); C.put(t,(1.25,1.9,0),-.35,look=(-.6,.1),wide=1.25 if g else 1.05,by=.10 if g else 0,brow=-.35 if g else .1,smile=-1,talk=.8 if g else 0)
        if g: A.put(t,(-1.35,1.9,0),.35,look=(.6,.1),wide=1.2,by=.08,talk=.6,smile=-.5)
        look(mv((0,-4.7,1.0),(0,-4.1,1.05),u) if g else mv((.5,-3.8,.95),(.4,-3.4,.95),u),(0,0,1.02 if g else .92),24,-.03 if g else 0)
    elif n=='embar':
        mood(.9); C.put(t,(0,0,0),.05,hands=((-.25,-.70,.80),(.50,-.45,1.38+.03*wob(t*12))),look=(-.9 if (t%1.6)<.8 else .9,.25),brow=-.35,by=.05,smile=.6,talk=tk('c'),sq=1+sh(1,.03,12)); sweat(0,-.05,1.12,1.3)
        look(mv((.1,-3.2,1.0),(.05,-2.8,1.0),u),(0,0,1.02),28)
    elif n=='laugh':
        mood(1); crowd(1,(0,.1),.5); w=t*15; A.put(t,(0,0,.05*abs(wob(w))),0,hands=((-.50,-.62,.95),(.50,-.62,.95)),look=(0,.5),brow=-.15,by=.07,smile=1,talk=.65+.35*wob(w),lean=-.12,sq=1+.05*wob(w),blink=False,wide=1.0); K.put(t,(-1.0,-.55,.06*abs(wob(w+1))),.2,look=(.5,.5),smile=1,talk=.6+.3*wob(w+1)); S.put(t,(1.05,-.45,.05*abs(wob(w+2))),-.2,look=(-.5,.4),smile=1,talk=.6+.3*wob(w+2))
        look(mv((0,-5.2,1.2),(0,-4.7,1.25),u),(0,0,1.25),24)
    elif n=='pick':
        mood(.7,500); q=ss(.25,.8,u); h=mix(.62,1.12,q); EMP.at((0,-.86,h)); A.put(t,(0,0,0),0,hands=((-.50,-.80,h),(.50,-.80,h)),lean=mix(.22,.03,q),crouch=.12*(1-q),look=(0,-.7+.6*q),brow=mix(-.1,.3,q),smile=.5)
        look(mv((.9,-4.2,.9),(.5,-3.7,1.1),u),(0,0,mix(1.05,1.25,u)),25)
    elif n=='press':
        mood(1); q=ss(.10,.62,u); h=mix(1.35,2.18,q)+sh(1,.05,16)*(1 if q<1 else .3); done=u>.66; EMP.at((0,-.42,h),(0,sh(2,.06,12),0)); A.put(t,(0,.1,0),0,hands=((-.55,-.50,h),(.55,-.50,h)),pole=(0,0,-1),look=(0,.35),brow=.40 if not done else -.1,by=.05*done,smile=-1 if not done else 1,talk=.35 if not done else 1,sq=1+.05*q); crowd(.5 if not done else 1,(0,.3),.7)
        K.put(t,(-1.02,-.65,.16*abs(wob(t*10))),.25,look=(.7,.8),hands=((-.6,-.15,1.30),(.6,-.15,1.30)),smile=1,talk=.8); S.put(t,(1.08,-.55,.14*abs(wob(t*10+1))),-.25,look=(-.7,.6),hands=((-.65,-.15,1.55),(.65,-.15,1.55)),smile=1,talk=.8); 
        look(mv((-.4,-5.6,1.0),(.2,-4.9,1.15),u),(0,0,1.42),24,.03)
    elif n=='win':
        mood(1); crowd(1,(0,0),.5); C.put(t,(1.15,.75,0),-.2,look=(-.5,.4),smile=1,brow=-.1,hands=((-.25,-.72,1.0+.05*wob(t*16)),(.25,-.72,1.0-.05*wob(t*16)))); A.put(t,(-.15,0,0),0,hands=((-.92,-.2,1.95+.05*wob(t*8)),(.62,-.80,1.80)),pole=(0,0,-1),look=(0,.1),brow=.2,smile=1,talk=tk('a'),sq=1+.03*tk('a'))
        look(mv((.1,-4.0,1.0),(.05,-3.4,1.05),u),(.05,0,1.42),24,-.04)
    else:
        use.discard('sign'); P(['fin']); q=s; f2=T[13]+D[13]*Q['fin2']-END; fk=lambda a:0 if q<a else (1 if q>a+.55 else (1 if int((q-a)*24)%4<2 else .15)); e=fk(f2)
        g=ss(.45,.95,q); g2=g*(1+.16*wob(min(1,max(0,(q-.65)/.6))*pi*2)*(1-ss(.65,1.3,q))); mood(.10,0,ep=e*(.92+.08*wob(t*40)),two=ss(.3,.6,q),sign=.5); TWO.scale=(1.05+.35*(1-g),1,max(.01,1.4*g2)); TWO.location=(.08,1.5,.95*g); w=ss(.1,.7,q); PUDO.scale=(2.0*w+.01,1.05*w+.01,.02)
        for j,o in enumerate(DRIP): X=-1.5+j*.375; pz=(q*.55+j*.37)%1; o.location=(X,1.22,mix(.7+.8*abs(wob(j*2.1)),.03,pz**2) if q>.9 else -5); o.scale=(.035,.035,.06+.05*pz)
        pk=ss(1.2,1.7,q); jp=.12*abs(wob(q*9))*(1-ss(2.2,2.6,q))
        K.put(t,(mix(2.6,.95,pk),.15,jp),-.15,hands=((-.60,-.35,.80),(.62,-.25,1.10+.08*wob(t*9))),look=(-.05,.1),by=.05,wide=1.08,talk=tk('k'),smile=.8); S.put(t,(mix(-2.8,-1.15,pk),.30,jp),.15,hands=((-.70,-.25,1.35+.08*wob(t*9)),(.62,-.25,.95)),look=(.3,.1),by=.04,smile=1)
        Lf.data.energy=160*pk+75; look(mv((-.1,-6.8,1.5),(0,-6.0,1.55),ss(0,1,u)),(0,2.0,2.05),36)
    for k,v in props.items():
        for o in v: o.hide_render=k not in use
sc.render.engine='CYCLES'; cy=sc.cycles; cy.samples=SPP; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.08; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.denoising_prefilter='FAST'; cy.denoising_quality='BALANCED'
cy.max_bounces=2; cy.diffuse_bounces=1; cy.glossy_bounces=1; cy.caustics_reflective=False; cy.caustics_refractive=False; cy.sample_clamp_indirect=3; cy.sample_clamp_direct=12; cy.seed=1; cy.use_light_tree=True
r=sc.render; r.use_persistent_data=True; r.resolution_x=W; r.resolution_y=H; r.fps=FPS; r.image_settings.color_mode='RGB'
sc.view_settings.look='AgX - High Contrast'; sc.view_settings.exposure=.45
exec(os.environ.get('X',''))
print('SETUP',round(time.time()-T0,1),len(sc.objects),flush=True)
for f in FRAMES:
    fp=f'{OUT}/{f:04d}.png'
    if os.path.exists(fp): continue
    t0=time.time(); pose(f); r.filepath=fp; bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-t0,1),flush=True)
