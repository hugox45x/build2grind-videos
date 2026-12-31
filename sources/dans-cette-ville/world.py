# ---------- the street (inside a painted cardboard box)
CITY=group(); ROAD=pm('3b4356',.6); WALK=pm('b9c3d3',.6); YEL=pm('ffc21a',.3); DRK=pm('1b2130',.4); WOOD=pm('b5793f',.55); CARD=mat('card',lin('b98a55'),.85,0,0,.15,14,.10); SKYM=emi('sky',(.16,.50,1),1.15); CLD=emi('cld',(1,1,1),.75)
box((6.6,54,.2),(0,2,-.1),ROAD,CITY,0); [box((3.4,54,.32),(sx*5.0,2,-.04),WALK,CITY,.02) for sx in(-1,1)]; [box((.10,54,.33),(sx*3.27,2,-.035),pm('e6ecf5'),CITY,.01) for sx in(-1,1)]
[box((.16,1.3,.012),(0,y,.006),WHITE,CITY,0) for y in range(-22,28,3) if abs(y)>2]; [box((.42,2.0,.014),(-2.75+.79*i,0,.007),WHITE,CITY,0) for i in range(8)]
rw=random.Random(11); BC=['ff8a5c','5cc8ff','ffd45c','9b7bff','5fe0a0','ff7fa8','ffb14a','6f9bff','f2f2f2','ff6b6b']; WL=emi('winl',(1,.80,.35),1.5); WB=pm('8fd3ff',.12)
k_=0
for y in range(-20,28,5):
    for sx in(-1,1):
        h=rw.uniform(5.5,11.5); col=pm(BC[(k_*3+k_//10)%10],.5); k_+=1; x=sx*(6.35+2.4); g=empty((x,y+.0,0),CITY); box((4.8,4.8,h),(0,0,h/2),col,g,.10); box((5.1,5.0,.35),(0,0,h+.1),pm('f4f6fb'),g,.08); f=-sx*2.42
        for z in range(int((h-3.2)/1.7)+1):
            for q in(-1.35,0,1.35): box((.10,.92,1.05),(f,q,3.7+z*1.7),WHITE,g,.02); box((.12,.74,.86),(f-sx*.01,q,3.7+z*1.7),WL if rw.random()<.35 else WB,g,.01)
        box((.14,1.0,2.1),(f,1.4,1.1),DRK,g,.03); box((.12,2.4,1.5),(f,-.8,1.35),WB,g,.03); [box((1.0,.45,.12),(f-sx*.45,-1.9+.45*i,2.55),WHITE if i%2 else pm(['ff2e4d','1f7bff','22b35e'][k_%3]),g,.02,(0,-sx*.30,0)) for i in range(9)]
        # facade seen from the street axis
        [box((.9,.10,1.05),(q,-2.42,3.7+z*1.7),WL if rw.random()<.4 else WB,g,.02) for q in(-1.3,1.3) for z in range(int((h-3.2)/1.7)+1)]
def treeb(x,y,s=1): g=empty((x,y,.1),CITY); g.scale=(s,s,s); box((.26,.26,1.5),(0,0,.75),pm('7a4a24'),g,.03); box((1.25,1.25,1.0),(0,0,1.9),pm('35b957'),g,.10); box((.85,.85,.7),(.05,0,2.6),pm('4fd873'),g,.10)
[treeb(sx*4.1,y,1.05) for sx,y in((-1,9),(1,7),(-1,16),(1,17),(-1,-6),(1,-9),(-1,-14))]
def lampb(x,y): cyl(.07,3.6,(x,y,1.9),DRK,CITY,(0,0,0),.01,14); box((.9,.16,.12),(x-.35*(1 if x>0 else -1),y,3.65),DRK,CITY,.02); box((.42,.22,.10),(x-.62*(1 if x>0 else -1),y,3.56),CLD,CITY,.02)
[lampb(x,y) for x,y in((3.6,1.9),(3.6,12),(-3.6,12),(-3.6,-4),(3.6,-6),(3.6,20),(-3.6,20))]
def car(x,y,c,rz=0):
    g=empty((x,y,0)); g.rotation_euler=(0,0,rz); m=pm(c,.25); box((1.7,3.6,.62),(0,0,.62),m,g,.10); box((1.45,1.8,.60),(0,.15,1.18),pm('16202f',.12),g,.10); box((1.5,1.6,.10),(0,.15,1.50),m,g,.04); [cyl(.34,.24,(q*.80,r,.34),DRK,g,(0,pi/2,0),.03,20) for q in(-1,1) for r in(-1.1,1.1)]; [box((.34,.06,.20),(q*.55,-1.81,.68),CLD,g,.03) for q in(-1,1)]; return g
CARS=[car(-1.6,10,'ff3b3b'),car(1.7,15,'ffd21f',pi),car(-1.65,-9,'ffffff')]
# siren
SIR=empty((-3.55,4.2,0),CITY); cyl(.10,4.6,(0,0,2.3),pm('7d8798'),SIR,(0,0,0),.01,16); box((.8,.5,.22),(0,0,4.65),DRK,SIR,.04); SM=emi('siren',(1,.01,.015),.2); SD_=cyl(.27,.46,(0,0,5.0),SM,SIR,(0,0,0),.10,24); [cyl(.10,.55,(sx*.52,-.12,4.35),YEL,SIR,(0,sx*pi/2,0),.02,20,.32) for sx in(-1,1)]; SREF=box((.10,.60,.36),(0,0,5.0),WHITE,SIR,.02)
# painted sky
SKY=group(); SKYF=group(); CEIL=group()
def wall(sz,loc,par,ins):  # painted inside, cardboard outside
    box(sz,loc,SKYM,par,0); s2=[a if a>1 else .5 for a in sz]; box(s2,[l+ (0 if a>1 else (.32 if i_>0 else -.32)) for l,a,i_ in zip(loc,sz,ins)],CARD,par,0)
HB=30
wall((.1,53,HB),(-13,2,HB/2),SKY,(-1,0,0)); wall((.1,53,HB),(13,2,HB/2),SKY,(1,0,0)); wall((26,.1,HB),(0,28.5,HB/2),SKY,(0,1,0)); wall((26,.1,HB),(0,-24.5,HB/2),SKYF,(0,-1,0))
def cloud(x,y,z,s,par,flat=None):
    g=empty((x,y,z),par); g.scale=(s,s,s)
    for p,q in(((0,0,0),(3.0,1.0,.9)),((-.9,0,.55),(1.2,.9,.8)),((.6,0,.75),(1.7,.95,1.1)),((1.5,0,.1),(1.2,.8,.7))): box(q if flat is None else tuple(.06 if i==flat else v for i,v in enumerate(q)) ,p,CLD,g,.12 if flat is None else 0)
    return g
[cloud(x,28.35,z,s,SKY,1) for x,z,s in((-6,19,1.5),(5,24,1.8),(1,15,1.1),(8,15.5,1.0),(-10,26,1.2))]
CL3=[cloud(x,y,z,s,CEIL) for x,y,z,s in((-6.5,4,17,1.5),(6.8,6,20,1.6),(-6.0,-5,22,1.3),(5.6,-4,16,1.2),(0,13,19,1.7),(-9,15,24,1.4),(8,18,25,1.2))]
HX=4.5; HY0,HY1=-3.5,5.5
for sz,loc in(((8.5,53),(-8.75,2)),((8.5,53),(8.75,2)),((9,23),(0,17)),((9,21),(0,-14))): box((*sz,.10),(*loc,HB),SKYM,CEIL,0); box((*sz,.10),(*loc,HB+.50),CARD,CEIL,0); box((sz[0]-.10,sz[1]-.1,.40),(*loc,HB+.25),pm('8f6536',.9),CEIL,0)
for sx in(-1,1):  # corrugated edge of the cut-out
    for i in range(45): box((.10,.10,.42),(sx*HX,HY0+.1+i*.2,HB+.25),CARD,CEIL,0,((.45 if i%2 else -.45),0,0))
for y in(HY0,HY1):
    for i in range(45): box((.10,.10,.42),(-HX+.1+i*.2,y,HB+.25),CARD,CEIL,0,(0,(.45 if i%2 else -.45),0))
GLOW=box((9,9,.05),(0,1,HB+7),emi('glow',(1,.93,.80),1.5),CEIL,0)
for g in(SKY,SKYF,CEIL):
    for o in tree(g): o.visible_diffuse=False; o.visible_shadow=False
# ---------- giant hand (origin = what it holds)
SK_=pm('ffcfa3'); SLV=pm('ff7fbf')
class Hand:
    def __init__(s):
        r=s.r=empty(); box((2.5,2.1,.95),(0,0,2.75),SK_,r,.20); box((1.6,1.5,1.4),(0,0,3.7),SK_,r,.15); box((2.5,2.3,.8),(0,0,4.7),WHITE,r,.12); box((2.25,2.05,30),(0,0,19.9),SLV,r,.12); s.f=[]
        for x,y,wd in((-1.05,-.70,.52),(-1.05,0,.52),(-1.05,.70,.52),(1.05,-.05,.66)):
            q=1 if x<0 else -1; a=empty((x,y,2.55),r); box((.50,wd+.06,1.40),(0,0,-.60),SK_,a,.12); b=empty((0,0,-1.2),a); box((.46,wd,1.25),(0,0,-.50),SK_,b,.12); box((.07,wd*.62,.40),(-q*.22,0,-.82),pm('ff9fcb',.2),b,.03); s.f.append((a,b,q))
        s.o=[o for o in tree(r) if o.type!='EMPTY']; s.v=True
    def show(s,v):
        if v!=s.v:
            s.v=v
            for o in s.o: o.hide_render=not v
    def at(s,p,g=1,rz=0,wig=0,t=0):
        s.show(True); s.r.location=p; s.r.rotation_euler=(0,0,rz)
        for i,(a,b,q) in enumerate(s.f): w=wig*.12*math.sin(t*4+i*1.1); a.rotation_euler=(0,q*(mix(.95,.02,g)+w),0); b.rotation_euler=(0,-q*(mix(.45,.42,g)+w),0)
HN=Hand()
PALM=group(); box((5.2,4.6,1.1),(0,0,-.55),SK_,PALM,.35); [box((1.15,3.4,.95),(-1.95+1.3*i,-3.4,-.35),SK_,PALM,.30,(.25,0,0)) for i in range(4)]; box((1.2,3.0,1.0),(3.0,-.3,-.1),SK_,PALM,.3,(0,0,-.6)); box((3.6,14,1.6),(3.0,9,-1.2),SK_,PALM,.3,(-.25,0,-.35))
BALL=ball(.34,(0,0,0),pm('ff6a00',.3),None); BS1=[cyl(.348,.07,(0,0,0),WHITE,BALL,(0,pi/2,0),.01),cyl(.348,.07,(0,0,0),WHITE,BALL,(pi/2,0,0),.01)]
for o in BS1: o.scale=(1/.34,)*3
SHOE=box((.36,.60,.26),(0,0,0),pm('22262e'),None,.06); LACE=box((.24,.1,.05),(0,-.05,.14),WHITE,SHOE,.01)
# ---------- the bedroom
ROOM=group(); LIL=pm('b9a4f0',.8); box((190,.5,150),(0,92,20),LIL,ROOM,0); box((190,200,.5),(0,0,-46),pm('d99a5b',.6),ROOM,0); box((.5,200,150),(-80,0,20),pm('a68fe6',.8),ROOM,0); box((48,64,46),(0,2,-23.3),pm('f3f3fa',.4),ROOM,.6); box((52,68,2),(0,2,-1.35),pm('d9a066',.45),ROOM,.4)
box((40,.8,44),(38,91,44),WHITE,ROOM,.3); WIN=emi('win',(.72,.88,1),2.2); [box((17.5,.6,19.5),(38+sx*9.2,90.5,44+sz*10.2),WIN,ROOM,.1) for sx in(-1,1) for sz in(-1,1)]; [box((7,2.2,50),(38+sx*24,89,43),pm('ff7fbf',.8),ROOM,.5) for sx in(-1,1)]
box((44,9,1.6),(-40,86,38),WOOD,ROOM,.3); [box((5.5,3,11),(-57+i*7,85,44.5),pm(['ff2e4d','1f7bff','ffd21f','22b35e','b04dff','ff8a1f'][i]),ROOM,.4) for i in range(6)]
box((46,70,16),(-56,50,-36),pm('ffd9ec',.9),ROOM,2); box((46,16,9),(-56,80,-24),WHITE,ROOM,2.5); [box((9,9,9),(34+i*10,62+(i%2)*6,-41),pm(['ff2e4d','ffd21f','1f7bff'][i]),ROOM,.8,(0,0,.3*i)) for i in range(3)]; ball(7,(34,34,-39),pm('22b35e'),ROOM)
[box((26 if a else .6,.6 if a else 53,8),(x,y,12.2),CARD,ROOM,0,r) for a,x,y,r in((0,-15.6,2,(0,-.75,0)),(0,15.6,2,(0,.75,0)),(1,0,31.2,(-.75,0,0)))]
# ---------- the shelf (far away)
SF=empty((300,0,0)); box((40,6,.5),(6,1,-.25),WOOD,SF,.08); box((44,.3,14),(6,4,4),LIL,SF,0); SP=2.15
for i,c in enumerate(('ff2e4d','1f7bff','22b35e','b04dff','ff8a1f','ff4fa0','1f7bff')):
    m=pm(c,.35); x=i*SP; box((1.95,.10,2.95),(x,.62,1.47),m,SF,.02); [box((.09,1.25,2.95),(x+sx*.95,.02,1.47),m,SF,.02) for sx in(-1,1)]; box((1.98,1.3,.12),(x,.02,.06),m,SF,.02); box((1.98,1.3,.10),(x,.02,2.93),m,SF,.02); box((1.98,.08,.30),(x,-.62,2.80),YEL,SF,.02); box((1.5,.03,2.2),(x,.55,1.45),pm('ffffff',.6),SF,.01)
    if i<6: box((1.86,.05,.10),(x,-.30,.98),WHITE,SF,.01); 
TGL=text('Léo',.24,(6*SP,-.67,2.80),pm('10131c'),SF,ext=.003); TGN=text('Nina',.24,(5*SP,-.67,2.80),pm('10131c'),SF,ext=.003); TGT=text('Tom_07',.24,(4*SP,-.67,2.80),pm('10131c'),SF,ext=.003)
WLD=dict(city=list(tree(CITY))+[o for g in CARS for o in tree(g)],sky=list(tree(SKY)),skyf=list(tree(SKYF)),ceil=list(tree(CEIL)),room=list(tree(ROOM)),shelf=list(tree(SF)),palm=list(tree(PALM)),ball=list(tree(BALL)),shoe=list(tree(SHOE)))
WV={}
def world(*on):
    for k,v in WLD.items():
        if WV.get(k)!=(k in on):
            WV[k]=k in on
            for o in v: o.hide_render=k not in on
