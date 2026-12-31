WOOD=pm('9a5a2b',.45); CREAM=pm('e9dcc3',.5); GOLD=mat('gold',lin('ffc933'),.30,.35); STL=mat('steel',(.55,.58,.64),.28,.8); DRK=pm('141826',.45); YEL=pm('ffc21a',.3); LIT=emi('lit',(1,.93,.80),5); NUMM=emi('num',(1,.16,.02),6); BTM=emi('btn',(1,.75,.2),2)
MIRR=mat('mirr',(.86,.90,.95),.04,1)
def cab(back=True,num=True):
    g=group(); box((3.32,3.2,.12),(0,1.5,-.06),DRK,g,0); [box((.72,.72,.012),(-1.14+.76*i,.42+.76*j,.004),pm('b02a3f' if (i+j)%2 else '7d1b2e',.6),g,0) for i in range(4) for j in range(4)]
    box((3.32,3.2,.12),(0,1.5,3.01),CREAM,g,0); box((1.5,1.0,.07),(0,1.45,2.93),LIT,g,.02); box((1.7,1.2,.05),(0,1.45,2.94),GOLD,g,.01)
    for sx in(-1,1):
        box((.12,3.2,3.0),(sx*1.64,1.5,1.5),CREAM,g,0); box((.05,3.0,1.0),(sx*1.57,1.5,.5),WOOD,g,.01); box((.07,3.0,.07),(sx*1.56,1.5,1.03),GOLD,g,.01); cyl(.035,2.6,(sx*1.46,1.5,1.18),GOLD,g,(pi/2,0,0),.005,16)
        [box((.03,.80,.76),(sx*1.545,.55+.95*k,.50),pm('b5713a',.45),g,.01) for k in range(3)]
        box((.44,.16,3.0),(sx*1.42,.0,1.5),WOOD,g,.01); box((.07,.22,2.5),(sx*1.22,.0,1.25),GOLD,g,.01)
    box((3.3,.16,.55),(0,0,2.76),WOOD,g,.01); box((2.5,.22,.07),(0,0,2.47),GOLD,g,.01); [box((1.0,.05,.36),(0,sy*.10,2.73),pm('08090d'),g,.03) for sy in(-1,1)]
    for r in range(5): [cyl(.045,.03,(1.36+.13*c,.10,1.0+.16*r),BTM if (r+c)%4==0 else WHITE,g,(pi/2,0,0),.005,16) for c in(0,1)]
    if back:
        box((3.3,.10,.85),(0,3.08,.425),WOOD,g,.01); box((3.3,.10,.45),(0,3.08,2.77),CREAM,g,0); [box((.36,.10,1.75),(sx*1.45,3.08,1.70),CREAM,g,0) for sx in(-1,1)]
        [box((2.62,.10,.07),(0,3.0,z),GOLD,g,.01) for z in(.86,2.54)]; [box((.07,.10,1.74),(sx*1.28,3.0,1.70),GOLD,g,.01) for sx in(-1,1)]
    d=[box((1.22,.06,2.46),(sx*.61,-.10,1.23),GOLD if False else STL,g,.01) for sx in(-1,1)]; e=[box((.86,.03,1.9),(0,sy*.03,.05),pm('a9b3c4',.3),d[k],.02) for k in(0,1) for sy in(-1,1)]
    return g,d
CA,DA=cab(); CB,DB=cab(); CM_,DM=cab(back=False)
PANE=box((2.52,.03,1.66),(0,3.06,1.70),MIRR,None,0); PANE2=box((2.52,.03,1.66),(0,-5.36,1.70),pm('56627d',.2),None,0); BACKP=box((3.4,.06,3.1),(0,3.2,1.5),DRK,None,0)
CB.rotation_euler.z=pi; CB.location.y=-2.3; CM_.rotation_euler.z=pi; CM_.location.y=6.12
def doors(d,o): 
    for sx,x in zip((-1,1),d): x.location.x=sx*(.61+1.2*o)
NUM={k:[text(k,.30,(0,.135,2.73),NUMM,None,(pi/2,0,pi),.003),text(k,.30,(0,-.135,2.73),NUMM,None,(pi/2,0,0),.003)] for k in('1','2','3','-10','-50','-100','??')}
def facade(m,par,h=8,w=9):
    [box((w,.14,h),(sx*(1.24+w/2),-.24,h/2),m,par,0) for sx in(-1,1)]; box((2.5,.14,h-2.48),(0,-.24,2.48+(h-2.48)/2),m,par,0); [box((.16,.10,2.6),(sx*1.32,-.33,1.3),GOLD,par,.02) for sx in(-1,1)]; box((2.8,.10,.16),(0,-.33,2.56),GOLD,par,.02)
# ---- 1 beach
W1=group(); SAND=mat('sand',lin('f3cf8a'),.85,0,0,.25,3,.06); facade(pm('ff9e80',.6),W1,7,7); box((90,60,.2),(0,-30.3,-.1),SAND,W1,0); box((160,60,.06),(0,-52,.0),pm('18c1d6',.12),W1,0); box((160,1.2,.08),(0,-22.4,.01),WHITE,W1,.02)
def palm(x,y,s=1,r=0):
    g=empty((x,y,0),W1); g.scale=(s,s,s); g.rotation_euler.z=r
    [box((.34-.02*k,.34-.02*k,.62),(.05*k*k*.35,0,.3+.58*k),pm('9b6a3a' if k%2 else '86582c'),g,.04) for k in range(7)]
    for k in range(7): a=k*2*pi/7; h=empty((.62,0,4.25),g); h.rotation_euler=(0,.18,a); box((1.5,.42,.09),(.78,0,.0),pm('2fbf5b'),h,.03); box((1.1,.36,.09),(1.85,0,-.28),pm('25a34b'),h,.03,(0,.5,0))
    [ball(.15,(.62+.2*math.cos(q),.2*math.sin(q),4.05),pm('6b3f1d'),g,seg=12) for q in(0,2,4)]
palm(-3.6,-6.5,1.05,.4); palm(4.0,-9,1.15,2.6); palm(-2.9,-1.5,.85,2.2); palm(3.0,-1.7,.95,.7); palm(-7,-13,1.2,1); palm(7.5,-3.5,1.0,3)
def paras(x,y,c): cyl(.05,2.4,(x,y,1.2),WHITE,W1,(.12,0,0),.005,12); cyl(1.35,.6,(x,y+.15,2.45),pm(c),W1,(.12,0,0),.02,8,.08); box((.9,2.0,.12),(x+.2,y-.5,.22),WHITE,W1,.05); box((.9,.8,.12),(x+.2,y+.62,.52),pm(c),W1,.05,(.7,0,0))
paras(2.6,-7.2,'ff3b5c'); paras(-2.9,-12,'ffd21f'); ball(.32,(-1.7,-4.4,.32),pm('ff4fa0'),W1); ball(3.0,(12,-85,26),emi('sun',(1,.85,.35),5),W1)
SKC=pm('5d86b3',.35); GUM=pm('c21f3a',.4); SHK=empty(); box((3.0,2.7,4.4),(0,0,-2.3),SKC,SHK,.35); JW=[]
for sx in(-1,1):
    j=empty((sx*.95,0,-.35),SHK); box((1.05,2.7,2.7),(sx*.12,0,1.25),SKC if sx<0 else pm('eef3f8'),j,.32); box((.12,2.3,2.2),(-sx*.42,0,1.25),GUM,j,.03)
    for k in range(6): cyl(.21,.62,(-sx*.48,-1.12+.45*k,2.42),WHITE,j,(0,-sx*.7,pi/4),.0,4,.0)
    for k in range(4): cyl(.19,.56,(-sx*.62,-1.28 if k%2 else 1.28,.7+.45*k),WHITE,j,(0,-sx*pi/2,0),.0,4,.0)
    if sx<0: [(box((.42,.08,.42),(-.10,sy*1.36,1.75),WHITE,j,.08),box((.22,.10,.24),(-.03,sy*1.39,1.75),BLACK,j,.05),box((.5,.10,.12),(-.10,sy*1.38,2.03),SKC,j,.03,(0,.4,0))) for sy in(-1,1)]; cyl(.9,1.5,(-.75,0,.6),SKC,j,(0,-pi/2-.4,0),.02,4,.05)
    JW.append(j)
FIN=empty((0,-3,0)); fb=cyl(.85,1.35,(0,0,.60),pm('3f6590',.3),FIN,(0,-.50,0),.03,4,.12); fb.scale=(1,.17,1); [box((.5-.07*k,.42+.10*k,.22-.03*k),(-1.0-.55*k,(.18 if k%2 else -.18),.03),SAND,FIN,.05,(.2*k,.3,.3*k)) for k in range(5)]; [box((.55,.30,.26),(.75,sy*.30,.04),SAND,FIN,.06,(0,.4,sy*.6)) for sy in(-1,1)]
def shark(z,o): 
    SHK.location=(0,-4.6,z)
    for sx,j in zip((-1,1),JW): j.rotation_euler=(0,sx*max(0,o),0); j.location.x=sx*(.95-.36*max(0,min(1,(.35-o)/.6)))
# ---- 2 treasure
W2=group(); RK=pm('3a2a5c',.85); facade(RK,W2,7,7); box((16,18,.2),(0,-9.3,-.1),pm('8a6420',.6),W2,0); box((16,.3,8),(0,-17,4),RK,W2,0); [box((.3,18,8),(sx*7.5,-9,4),RK,W2,0) for sx in(-1,1)]; box((16,18,.3),(0,-9,7),pm('22183a'),W2,0)
rg_=random.Random(5); coin=cyl(.17,.05,(0,0,-9),GOLD,W2,(0,0,0),.01,16)
def cn(x,y,z,r=(0,0,0)): o=bpy.data.objects.new('c',coin.data); o.location=(x,y,z); o.rotation_euler=r; return reg(o,W2)
PL=[(-3.6,-6,2.0,1.7),(3.8,-6.5,2.2,2.0),(-1.9,-11,2.6,2.6),(2.6,-12,2.8,3.0),(-5.5,-11,2,3.2),(5.8,-10.5,1.8,2.6),(-5.0,-2.6,1.5,1.0),(5.0,-3,1.5,1.1)]
for x,y,r,h in PL:
    ball(1,(x,y,0),GOLD,W2,(r,r*.9,h),20)
    for k in range(34): a=rg_.random()*2*pi; e=rg_.random()*1.35; cx,cy,cz=math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e); cn(x+cx*r,y+cy*r*.9,cz*h,(rg_.uniform(-.9,.9),rg_.uniform(-.9,.9),0))
for k in range(150): x=rg_.uniform(-5,5); y=rg_.uniform(-12,-.7); cn(x,y,.04+.05*(k%2),(0,0,0)) if abs(x)>.55 else None
for x,y,c in((-3.2,-4.6,'ff2e6a'),(3.0,-4.9,'22d3ff'),(-2.2,-8.6,'3dff8a'),(4.6,-8.2,'c04dff')): cyl(.30,.45,(x,y,1.6 if y<-5 else 1.25),emi('gem'+c,lin(c),1.2),W2,(.3,.3,0),.0,6,.02)
TOR=emi('torch',(1,.45,.08),8); [(box((.14,.14,.9),(sx*4.2,-1.0,2.0),WOOD,W2,.02),box((.26,.26,.36),(sx*4.2,-1.0,2.6),TOR,W2,.05)) for sx in(-1,1)]
CH=empty((0,-4.5,0),W2); CW=pm('8a4a1c',.5); box((2.9,1.8,1.15),(0,0,.58),CW,CH,.06); [box((.22,1.86,1.2),(x,0,.59),GOLD,CH,.03) for x in(-1.25,0,1.25)]; box((2.6,1.5,.06),(0,0,1.13),pm('2a0a12'),CH,0)
LID=empty((0,-.9,1.16),CH); box((2.9,1.8,.75),(0,.9,.38),CW,LID,.12); [box((.22,1.86,.80),(x,.9,.40),GOLD,LID,.05) for x in(-1.25,0,1.25)]; box((2.6,1.5,.06),(0,.9,.0),GUM,LID,0); box((.46,.14,.5),(0,1.86,.02),GOLD,LID,.04)
TTH=[cyl(.17,.46,(-1.15+.33*k,.84,1.32),WHITE,CH,(0,0,pi/4),.0,4,.0) for k in range(8)]+[cyl(.17,.46,(-1.0+.33*k,1.72,-.22),WHITE,LID,(pi,0,pi/4),.0,4,.0) for k in range(7)]
EYM=emi('meye',(1,.80,.05),4); MEY=[box((.44,.10,.34),(sx*.62,1.84,.46),EYM,LID,.08,(0,sx*.3,0)) for sx in(-1,1)]+[box((.12,.12,.28),(sx*.58,1.88,.46),BLACK,LID,.03) for sx in(-1,1)]
TNG=empty((0,.3,1.18),CH); box((.75,1.0,.14),(0,.5,0),pm('ff4d78',.3),TNG,.05)
# ---- 3 bedroom
W3=group(); BLW=pm('4a63b8',.8); facade(BLW,W3,5,4); box((9.4,9,.2),(0,-4.7,-.1),pm('b57a45',.5),W3,0); [box((.02,9,.01),(-4.4+.6*k,-4.7,.004),pm('8f5c30'),W3,0) for k in range(16)]; box((9.4,.2,5),(0,-9.1,2.5),BLW,W3,0); [box((.2,9,5),(sx*4.6,-4.7,2.5),BLW,W3,0) for sx in(-1,1)]; box((9.4,9,.2),(0,-4.7,5),CREAM,W3,0)
cyl(1.7,.05,(0,-4.4,.03),pm('ff7a59',.9),W3,(0,0,0),.01,40); cyl(1.25,.06,(0,-4.4,.035),pm('ffe0a8',.9),W3,(0,0,0),.01,40)
box((2.0,3.6,.5),(-3.3,-7.0,.35),WOOD,W3,.05); box((1.9,3.4,.4),(-3.3,-7.0,.75),WHITE,W3,.12); box((1.95,2.3,.44),(-3.3,-6.4,.80),pm('1f7bff',.8),W3,.12); box((1.4,.7,.3),(-3.3,-8.3,1.05),WHITE,W3,.12); box((2.0,.16,1.5),(-3.3,-8.85,.9),WOOD,W3,.05)
box((1.3,.8,1.0),(3.6,-8.4,.5),WOOD,W3,.04); cyl(.10,.6,(3.6,-8.4,1.3),GOLD,W3,(0,0,0),.01,16); LMP=emi('lamp',(1,.68,.30),6); cyl(.42,.55,(3.6,-8.4,1.8),LMP,W3,(0,0,0),.01,20,.26)
box((2.2,.08,1.8),(.9,-8.98,2.9),WHITE,W3,.03); box((2.0,.06,1.6),(.9,-8.94,2.9),emi('night',(.03,.06,.25),1),W3,0); ball(.28,(1.4,-8.9,3.2),emi('moon',(1,.95,.7),3),W3,(1,.1,1)); [box((.08 if a else 2.0,.08,1.6 if a else .08),(.9,-8.9,2.9),WHITE,W3,0) for a in(0,1)]
[ball(.07,(rg_.uniform(-4.2,4.2),-8.97,rg_.uniform(1.6,4.6)),emi('star3',(1,.9,.4),1.5),W3,seg=8) for _ in range(22)]; [box((.42,.42,.42),p,pm(c),W3,.05,(0,0,r)) for p,c,r in(((2.5,-5.9,.21),'ff2e4d',.3),((3.0,-6.0,.21),'ffd21f',-.2),((2.75,-5.95,.63),'22b35e',.1))]; box((.9,1.5,2.2),(-4.0,-3.6,1.1),pm('ffd9a0'),W3,.04)
# ---- 4 landing between the twin lifts
W4=group(); box((9,2.0,.1),(0,-1.15,-.05),pm('1a1d2b'),W4,0); [box((3.0,.12,4),(sx*2.75,y,2),pm('23283c'),W4,0) for sx in(-1,1) for y in(-.24,-2.06)]; [box((2.5,.12,1.5),(0,y,3.24),pm('23283c'),W4,0) for y in(-.24,-2.06)]; box((9,2,.1),(0,-1.15,3.6),DRK,W4,0); [box((.1,2,4),(sx*3.2,-1.15,2),DRK,W4,0) for sx in(-1,1)]
# ---- shaft (fall)
W5=group(); [box((.3,9,120),(sx*3.4,1.5,0),pm('2a2f45',.8),W5,0) for sx in(-1,1)]; [box((7,.3,120),(0,1.5+sy*4,0),pm('323852',.8),W5,0) for sy in(-1,1)]; [box((.12,.12,120),(sx*1.95,1.5,0),STL,W5,0) for sx in(-1,1)]
RNG=[]; RM=emi('ring',(1,.05,.03),2.2)
for k in range(16): g=empty(); [box((.10,6.6,.14),(sx*3.2,1.5,0),RM,g,0) for sx in(-1,1)]; [box((6.4,.10,.14),(0,1.5+sy*3.8,0),RM,g,0) for sy in(-1,1)]; RNG.append(g)
CX=empty(); box((3.5,3.5,.5),(0,1.5,-.35),pm('4a5575',.4),CX,.06); box((3.4,3.3,3.0),(0,1.5,1.5),pm('5b6890',.4),CX,.06); [box((.4,3.7,.2),(x,1.5,-.62),YEL if x else pm('d02030'),CX,.03) for x in(-1.1,0,1.1)]; box((1.2,.3,.3),(0,1.5,3.3),STL,CX,.03)
CBL=[box((.07,.07,40),(sx*.25,1.5,24),STL,None,0,(0,sx*.02,0)) for sx in(-1,1)]
ob=lambda g:list(tree(g))
WLD=dict(cab=ob(CA)+[BACKP],pane=[PANE],mir=ob(CM_),twin=ob(CB)+[PANE2],w1=ob(W1)+ob(SHK)+ob(FIN),w2=ob(W2),w3=ob(W3),w4=ob(W4),shaft=ob(W5)+[o for g in RNG for o in tree(g)]+ob(CX)+CBL)
WV={}
def world(*on):
    for k,v in WLD.items():
        if WV.get(k)!=(k in on):
            WV[k]=k in on
            for o in v: o.hide_render=k not in on
def num(k):
    for q,l in NUM.items():
        for o in l: o.hide_render=q!=k
