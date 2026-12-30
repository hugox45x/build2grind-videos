TOM,MAY,PAP,ZOE,SAM,LIN=E_
def streaks(t,on=True,tun=False,sp=1):
    for o,p,v in STR: o.location.y=(p-0+t*v*sp)%30-15
    for i,o in enumerate(LAMP): o.location.y=((i//2)*10+t*26)%30-15
def pose(f):
    t=f/FPS; i=max(k for k in range(len(SH)) if t>=CUTS[k]-1e-6); a,b=CUTS[i],CUTS[i+1]; u=(t-a)/(b-a); s=t-a; n=SH[i][0]; wob=math.sin
    tk=lambda c: AMP[c][min(f,len(AMP[c])-1)]; sh=lambda k,q,sp=9:q*noise.noise(V3((t*sp,k*13.7,0)))
    for x in ALL: x.show(False)
    for x in SEATS: x.show(False)
    burst(-1,K); em(LIT,6); em(REDG,3); em(NUMM,7); LX.data.energy=0; LX.data.color=(1,.05,.05); streaks(t); J=sh(1,.018,6); T1.hide_render=True; em(BTM,2.2)
    SC=dict(hands=(2.6,2.6)); fear=dict(brow=-.35,by=.02,smile=-.9,wide=1.18)
    def crowd(ps,lk,**k):
        for x,p,r in ps: x.put(t,p,r,arm=(.25,.25),look=lk,**{**fear,**k})
    if n in('hook1','hook2'):
        world('car','stk'); num('12' if t<B0+.5 else '12'); h=n=='hook2'; k=ss(0,.95,u) if not h else 1
        SEATS[0].at(0,1.9); rows(1); LX.location=(0,1.0,2.4); LX.data.energy=90
        crowd([(MAY,(-1.15,.2,0),1.0),(SAM,(1.15,.3,0),-1.0),(ZOE,(-1.1,3.3,0),.5),(LIN,(1.1,3.4,0),-.5)],(0,-.2),tag=False,talk=.9 if t>B0 else 0)
        if t<B0:
            if not h: w=wob(t*8); st=ss(.55,1,u); TOM.put(t,(0,mix(1.05,1.42,min(1,u*1.6)),0),0,arm=(mix(.4*w,.3,st),mix(-.4*w,.3,st)),leg=(.35*w*(1-st),-.35*w*(1-st)),sit=st,look=(0,-.1),smile=.9)
            else: p=ss(B0-.45,B0,t); TOM.put(t,(0,1.42,0),0,arm=(.3+.9*p,.3+.9*p),az=(.06+.3*p,.06+.3*p),sit=1,look=(0,.1),smile=1-1.9*p,wide=1+.35*p,by=.06*p,brow=-.3*p,sq=1+sh(3,.08*p,22),talk=.9*ss(.6,1,p)); LX.data.energy=90+500*p*(.6+.4*wob(t*50))
        else: TOM.root.location=(0,1.42,-.28); burst(t-B0,TOM,g=4.5,pw=1.5); LX.data.energy=1400*math.exp(-(t-B0)*6)+60; LX.data.color=(.3,.8,1) if t-B0<.25 else (1,.05,.05)
        q=math.exp(-max(0,t-B0)*5) if t>B0 else 0
        if not h: look(mv((.10,-3.6,1.25),(.05,-2.2,1.2),u),(0,1.4,1.12),23,J+.03)
        else: look(mv((0,-1.75,1.15),(0,-1.25,1.2),min(1,s/(B0-a+.01))),(sh(5,.25*q,30),1.5,1.10+sh(6,.25*q,30)),23,J+sh(7,.2*q,25))
    elif n=='count':
        world('car','stk'); num('12' if t<N11 else '11'); fl=1 if abs(t-N11)>.22 else (.1 if int(t*24)%3 else 1); em(NUMM,8*fl); LX.location=(0,ENDY-1.2,2.5); LX.data.energy=150 if t>N11 else 40
        for x,p in((SAM,(-.75,6.1,0)),(LIN,(.72,6.4,0))): x.put(t,p,pi,arm=(0,0),tag=False,head=(.30,0))
        look(mv((.35,3.9,1.7),(.08,5.6,2.25),ss(0,.9,u)),(0,ENDY,mix(2.35,2.55,u)),27,J,key=.55,top=.6)
    elif n=='leo':
        world('car','stk'); num('11'); rows(1); SEATS[0].at(0,1.35); jp=ss(.62,.75,u); K.put(t,(0,mix(.90,.35,jp),0),0,sit=mix(.72,0,jp),arm=(mix(.5,1.5,jp),mix(.5,1.5,jp)),az=(.1+.5*jp,.1+.5*jp),look=(.7*wob(t*5),-.4) if jp<.5 else (0,-.9),talk=tk('k'),lean=mix(.28,-.05,jp),head=(-.15,0),**{**fear,'wide':1.1+.2*jp}); LX.location=(0,.9,2.4); LX.data.energy=60
        look(mv((.8,-2.7,1.0),(.45,-2.0,1.15),u),(0,.7,1.15),24,J-.03)
    elif n=='nina':
        world('car','stk'); num('11'); rows(1); g=ss(0,.12,u); N.put(t,(.42,.35,0),-.12,arm=(1.0+.12*wob(t*9)*tk('f'),1.25),az=(.25,.10),look=(-.15,.1),head=(0,.12),brow=.30,by=.02,wide=1.12,talk=tk('f'),smile=-.6,lean=.12); K.put(t,(-.50,.55,0),.42,look=(.8,0),head=(0,.25),**fear)
        if u>.6: em(LIT,6 if int(t*13)%4 else .5)
        look(mv((.10,-2.2,1.55),(.16,-1.55,1.58),u),(.05,.4,1.50),25,J)
    elif n in('dark','dark2'):
        world('car','lamp') ; num('11' if n=='dark' else '4'); d=n=='dark2'; rows(1); em(LIT,0 if d or u>.25 else (6 if int(t*20)%3 else 0)); on=not d and u<.25
        em(NUMM,2); pl=.5+.5*wob(t*26*2*pi/10)
        K.put(t,(-.40,.3,0),.1,arm=(2.6,.3),look=(.8*wob(t*4),0),tag=False,**fear); N.put(t,(.45,.5,0),-.1,arm=(.3,2.7),look=(-.8*wob(t*3.3),0),tag=False,**fear); X.put(t,(0,mix(7.4,3.2,ss(0,1,u)) if d else 7.4,0),0,tag=False) if d and pl>.25 else None
        look(mv((0,-2.6,1.45),(0,-2.0,1.45),u),(0,.6,1.45),25,J*2,key=.9 if on else .07,rim=1.6*pl**3 if not on else 1,top=.0 if not on else 1,amb=.03 if not on else .35,rimc=(1,.35,.05),rimc2=(1,.12,.02),keyc=(.35,.5,1))
    elif n=='four':
        world('car','stk'); num('4'); rows(1); burst(.75+s*.9,ZOE,floor=.0) if s<2 else None; ZOE.root.location=(-.9,3.0,0)
        K.put(t,(-.40,.3,0),.0,arm=(2.6,.3),look=(.9*wob(t*3),0),head=(0,.5*wob(t*3)),**fear); N.put(t,(.45,.5,0),-.0,arm=(.3,2.7),look=(-.9*wob(t*2.7),0),head=(0,-.5*wob(t*2.7)),**fear); SAM.put(t,(-1.05,2.6,0),.2,arm=(.3,.3),**fear); LIN.put(t,(1.05,2.9,0),-.2,arm=(1.8,1.8),**fear)
        em(LIT,6 if s>.35 or int(t*24)%4<2 else .2); look(mv((.0,-3.0,1.9),(0,-3.8,2.25),ss(0,1,u)),(0,1.6,1.45),22,J)
    elif n in('ctrl','ctrl2'):
        world('car','stk'); num('4'); em(LIT,1.2); LX.location=(0,4.2 if n=='ctrl' else -.2,2.7); LX.data.energy=260 if n=='ctrl' else 90; LX.data.color=(1,.04,.04)
        if n=='ctrl': rows(1); X.put(t,(0,mix(6.6,5.4,u),0),0,arm=(.3*wob(t*4),-.3*wob(t*4)),leg=(-.35*wob(t*4),.35*wob(t*4))); look(mv((0,-.2,.55),(0,1.0,.70),u),(0,5.6,1.75),27,.05+J,key=.25,rim=1.7,top=.25,amb=.08,rimc=(1,.05,.05),rimc2=(1,.05,.05))
        else: X.put(t,(0,0,0),0,arm=(.15,1.5),az=(.1,.25),head=(.10,.20*ss(.2,.7,u)),lean=.10,roll=.03); look(mv((-.25,-2.8,1.75),(-.05,-1.75,2.05),u),(0,0,2.02),26,J-.05,key=.35,rim=1.8,top=.35,amb=.08,rimc=(1,.05,.05),rimc2=(.2,.4,1),keyc=(.7,.8,1))
    elif n=='steps':
        world('car','stk'); num('4'); em(LIT,1.6); w=wob(s*5.2); y=mix(4.6,1.2,u); X.put(t,(0,y,0),0,leg=(-.7*w,.7*w),arm=(.4*w,-.4*w),tag=False); k=0
        for j in range(6): q0=.10+.14*j; r=ss(q0,q0+.07,u); yy=4.0-.8*j; SEATS[j].at((-1 if j%2 else 1)*mix(1.05,.95,j/6),yy,(-.35 if j%2 else .35),r)
        LX.location=(0,y-1,2.4); LX.data.energy=120; look(mv((.45,-2.4,.32),(.15,-2.9,.55),u),(0,mix(3.4,1.0,u),mix(.75,1.05,u)),22,J+.05,key=.45,rim=1.6,top=.6,amb=.12,rimc=(1,.08,.08))
    elif n=='cours':
        world('car','stk'); num('4'); rows(1); q=ss(0,.15,u); N.put(t,(.1,0,0),.05,arm=(1.6,2.2),az=(.4,.3),brow=.35,wide=1.25,by=.05,talk=max(.5,tk('f')*1.2),lean=.18*q); X.put(t,(-.5,4.6,0),.1,tag=False); look(mv((0,-2.2,1.35),(0,-1.15,1.45),ss(0,.5,u)),(.08,0,1.45),21,.08+sh(3,.08,20))
    elif n=='chase':
        world('car','stk'); num('4'); y=mix(5.6,-3.6,u); em(LIT,3)
        K.run(t,(-.42,y,0),0,talk=max(.5,tk('k')),look=(0,.1),**fear); N.run(t,(.48,y+.55,0),0,talk=.7,look=(0,.1),brow=.3,wide=1.15); SAM.run(t,(.0,y+1.9,0),0,talk=.8,**fear); X.run(t,(0,y+4.3,0),0,sp=9,amp=.7,lean=.1)
        for j in range(12): yy=6.6-j*1.0; r=ss(yy-.9,yy-1.9,y) ; SEATS[j].at([-.95,.95,0,-.6,.7][j%5],yy,rd2[j],r)
        look((sh(2,.12,6),y-3.1,1.0),(0,y+.6,1.15),22,sh(3,.09,7),rim=1.5)
    elif n=='chase2':
        world('car','stk'); num('4' if u<.55 else '2'); c=ss(.32,.42,u); tb=a+(b-a)*.5; y=mix(-3.5,4.5,u); em(LIT,3)
        K.run(t,(-.55,y+1.6,.55*max(0,wob(s*4.2))),pi,tag=True,talk=0); N.run(t,(.55,y+2.0,.55*max(0,wob(s*4.2+1.2))),pi)
        if t<tb: SAM.run(t,(0,mix(y,.62,c),0),mix(pi,0,ss(.3,.36,u)),**fear) if c<.5 else SAM.put(t,(0,.62,0),0,sit=1,arm=(2.4,2.4),az=(.4,.4),talk=1,**fear)
        else: SAM.root.location=(0,.62,-.28); burst(t-tb,SAM,g=4.5,pw=1.4); LX.location=(0,.3,1.6); LX.data.color=(.3,.8,1); LX.data.energy=900*math.exp(-(t-tb)*6)
        SEATS[0].at(0,1.1,0,ss(.22,.32,u))
        for j in range(1,11): yy=-2.4+j*1.0; SEATS[j].at([.98,-.98,.9,-1.0][j%4],yy+.4,rd2[j],ss(yy-2.6,yy-1.5,y))
        look((sh(2,.10,6),mix(-4.4,-1.9,ss(0,.6,u)),1.45),(0,1.2,1.0),21,sh(3,.08,7),rim=1.2)
    elif n=='trap':
        world('car','stk'); num('2'); em(LIT,2.2); K.put(t,(-.42,6.9,0),.3,arm=(.4,2.7),head=(-.55,0),look=(.2,.9),talk=tk('k'),**fear); N.put(t,(.45,7.0,0),-.3,arm=(2.7,.4),head=(-.55,0),look=(-.2,.9),**fear)
        for j in range(5): SEATS[j].at([-.9,.9,0,-.8,.8][j],5.7-j*.75,rd2[j],ss(.05+.12*(4-j),.20+.12*(4-j),u))
        look(mv((.2,4.3,2.75),(.0,4.9,2.95),u),(0,7.0,1.35),21,J+.06,rim=.6)
    elif n in('roof','tunnel'):
        tn=n=='tunnel'; world('roof','tun') if tn else world('roof'); em(CY,3)
        for g,p in BLD: g.location.y=(p+t*24)%110-45
        if not tn:
            K.run(t,(-.50,0,0),0,talk=max(.35,tk('k')),look=(0,.1),**fear); N.run(t,(.55,.6,0),0,brow=.25,wide=1.15,talk=.6); X.put(t,(0,8.5,mix(-2.2,0,ss(.35,.8,u))),0,arm=(1.5,1.5),az=(.3,.3))
            look(mv((-1.1,-4.4,.75),(.9,-3.9,1.5),u),(0,.4,1.2),21,sh(3,.08,5)+.04,rim=2.2,key=.8,top=.35,amb=.5,ambc=(.10,.14,.42),keyc=(.75,.82,1))
        else:
            yy=mix(-44,4.5,u**1.15); TUN.location=(0,yy,0); LX.location=(0,yy+5,4); LX.data.color=(1,.6,.35); LX.data.energy=2600; d=ss(.55,.75,u); 
            K.run(t,(-.55,0,0),0,down=0,talk=0,tag=u<.5) if d<.02 else K.put(t,(-.55,-.1,0),0,sit=d*.98,lean=1.15*d,arm=(2.4*d,2.4*d),head=(.2,0),tag=False)
            N.put(t,(.55,-.4,0),mix(2.35,0,ss(.45,.6,u)),arm=(.5,2.6),az=(.2,.3),talk=max(tk('f'),.2),sit=d*.98,lean=1.1*d,brow=-.35,wide=1.3,by=.05,tag=False)
            look(mv((.35,4.2,2.5),(0,3.4,1.55),u),(0,-3,mix(1.75,1.15,u)),20,sh(3,.10,8),rim=2.2,key=1.0,top=.35,amb=.5*(1-ss(.93,1,u)),ambc=(.10,.14,.42),keyc=(.85,.88,1),rimc=(1,.3,.05),rimc2=(1,.4,.1))
    elif n in('loco','empty','stop','chair','plead','sit'):
        world('cab'); em(LIT,3)
        for j,o in enumerate(SLP): o.location.y=((j*2.2-t*22)%30.8)+3.2
        for o,j in GATE: o.location.y=((j*9-t*30)%54)+4
        SEATS[0].at(0,.75,pi,1); STX.rotation_euler.z=pi if n=='sit' else 0; pu=.5+.5*wob(t*9); em(BTM,1.5+3.5*pu)
        kw=dict(rim=1.0,key=.75,top=.6,amb=.25,rimc=(.3,.6,1),rimc2=(1,.15,.3))
        if n=='loco': q=1-ss(0,.22,u); K.put(t,(-.62,.1,2.6*q),pi-.15,arm=(1.2+1.4*q,1.2+1.4*q),sit=.4*math.exp(-abs(u-.24)*18),look=(.6,.2),talk=tk('k'),**fear); q2=1-ss(.12,.34,u); N.put(t,(.62,.0,2.6*q2),pi+.15,arm=(1.0+1.6*q2,1.0+1.6*q2),sit=.4*math.exp(-abs(u-.36)*18),look=(-.6,.2),**fear); look(mv((.2,-0+1.95,1.35),(0,1.98,1.45),u) if False else mv((.6,-1.0-1.0+.35,1.7),(.5,-1.5,1.7),u),(0,.6,1.2),16,sh(3,.05),**kw) if False else look((mix(.25,0,u),1.98,1.75),(0,-.2,1.15),17,sh(3,.05),**{**kw,'key':.6}); SEATS[0].show(False)
        elif n=='empty': K.put(t,(-1.05,-.35,0),pi-.5,tag=False); N.put(t,(1.08,-.35,0),pi+.5,tag=False); LX.location=(0,.8,2.6); LX.data.energy=120; look(mv((0,-1.75,1.9),(0,-1.45,1.75),u),(0,1.6,1.15),18,J,**kw)
        elif n=='stop': look(mv((.45,1.05,2.0),(.10,1.55,1.72),ss(0,1,u)),(0,2.14,1.13),26,.10*(1-u)+J,**{**kw,'key':.9})
        elif n=='chair': LX.location=(0,.5,2.6); LX.data.energy=200; SEATS[0].at(0,.75,pi+mix(-.5,0,ss(0,.8,u)),1); look(mv((-1.2,-1.5,2.3),(-.7,-1.2,1.9),u),(0,1.1,.95),20,J,**kw)
        elif n=='plead': SEATS[0].show(False); N.put(t,(.32,-.1,0),pi-.10,arm=(1.0,1.0),az=(-.1,-.1),brow=-.42,wide=1.12,by=.03,talk=tk('f'),smile=-1,look=(-.4,0)); K.put(t,(-.55,.10,0),pi-.75,look=(.2,-.7),head=(.25,0),brow=-.2,smile=-.6); look(mv((-.05,1.95,1.55),(.0,1.70,1.52),u),(.02,-.1,1.45),23,J,**kw)
        else:
            q=ss(.05,.62,u); y=mix(.62,1.18,q); K.put(t,(0,mix(1.15,1.05,q),0),pi,sit=q,arm=(.2,mix(.4,1.45,ss(.6,.9,u))),look=(0,-.3+.3*q),head=(.08,0),talk=tk('k'),brow=.25,smile=-.5,tag=False,sq=1+sh(4,.07*ss(.8,1,u),24)); N.put(t,(.9,-.7,0),pi+.35,arm=(2.0,1.8),talk=.8*ss(.4,.6,u),tag=False,**fear); LX.location=(0,1.2,2.3); LX.data.color=(.3,.8,1); LX.data.energy=60+1500*ss(BS,BS+.3,t); look(mv((.05,2.55,1.62),(0,2.45,1.55),u),(0,.8,1.18),16,J,**{**kw,'key':1.1})
            if t>BS+.12: K.show(False); burst(t-BS-.12,K,pw=1.6)
    elif n=='white':
        world('cab'); em(LIT,3); STX.rotation_euler.z=pi; SEATS[0].at(0,.75,pi,1); K.root.location=(0,1.05,-.28); burst(t-BS-.12,K,pw=1.6); N.put(t,(.9,-.7,0),pi+.35,arm=(2.0,1.8),talk=1,tag=False,**fear); k=ss(0,.5,u); em(BTM,.4); look((0,2.45,1.55),(0,.8,1.18),16,0,amb=.3+26*k*0,key=1.1,ambc=(1,1,1))
    elif n in('quai','crowd','down','truth','window'):
        world('quai'); T1.hide_render=n!='window'; TRN.location.x=0 if n!='window' else -3.0*ss(.45,1,u)**2; em(LIT,4); kw=dict(amb=.55,key=1,top=.9,rim=.8,ambc=(.75,.85,1))
        tr=TRN.location.x
        if n=='quai': q=ss(.45,.8,u); K.put(t,(0,-.1,-.60*(1-q)),.0,sit=1-q,arm=(.7*(1-q)+.3,.7*(1-q)+.3),az=(.25,.25),head=(.25*(1-q),.35*wob(t*2.2)*q),look=(.8*wob(t*2.6),.1),brow=-.2,by=.03,wide=1.15,smile=-.3,talk=tk('k')); look(mv((.5,-2.6,.75),(.1,-3.0,1.25),u),(0,.2,mix(.75,1.25,u)),23,J,**kw)
        elif n=='crowd':
            K.put(t,(0,-.35,0),mix(.2,pi*.9,ss(.15,.4,u)),arm=(.3,.3),look=(.5,0),wide=1.2,talk=tk('k')); 
            for x,p,r,q in((TOM,(-.95,.75,0),.1,0),(MAY,(.92,.7,0),-.1,1),(ZOE,(-.30,1.25,0),0,2),(SAM,(1.55,1.25,0),-.2,3),(PAP,(-1.65,1.25,0),.2,4),(LIN,(.38,1.35,0),0,5)): x.put(t,(p[0],p[1],.10*abs(wob(t*7+q))),r,arm=(.2,2.6+.25*wob(t*12+q)) if q%2 else (2.6+.25*wob(t*12+q),.2),az=(.2,.2),smile=1,talk=.6 if q%3==0 else 0,look=(0,0))
            look(mv((0,-3.6,1.5),(0,-4.3,1.7),u),(0,.5,1.35),20,J,**kw)
        elif n=='down':
            TOM.put(t,(.55,.35,0),-.45,arm=(.2,.7+.1*wob(t*8)),smile=1,look=(-.6,0),talk=.0); K.put(t,(-.45,.0,0),.35+.0,look=(.4,.1),wide=1.0+.25*ss(.3,.5,u),by=.05*ss(.3,.5,u),brow=-.15,smile=-.3,talk=tk('k'),arm=(.2,1.5*ss(.4,.6,u))); look(mv((0,-2.6,1.5),(0,-2.2,1.52),u),(0,.1,1.42),23,J,**kw)
        elif n=='truth': K.put(t,(0,0,0),0,wide=mix(1.05,1.32,u),by=.05*u,brow=-.35,smile=-1,talk=tk('k'),head=(0,.0),arm=(.2,.2),look=(0,.1),tag=False); look(mv((0,-2.3,1.5),(0,-1.25,1.56),ss(0,1,u)),(0,0,1.50),25,J+.05*u,**{**kw,'amb':mix(.55,.12,u),'top':mix(.9,.25,u),'rimc':(1,.1,.1)})
        else: hh=.25*wob(t*16); N.put(t,(0+tr,2.92,.0),0,arm=(2.15+hh,2.15-hh),az=(.12,.12),talk=.8,look=(0,-.1),tag=True,**{**fear,'brow':-.45}); X.put(t,(.42+tr,4.2,0),-.1,arm=(.1,.1),tag=False); K.put(t,(-.95,.95,0),pi-.35,arm=(.3,2.4),tag=False); look(mv((.30,-.7,1.62),(.12,.1,1.68),u),(mix(.05,-.3,u)+tr*.6,3.0,1.64),21,J,**{**kw,'rim':.25,'key':1.2,'amb':.3})
    else:
        world('car','stk'); num('1'); em(LIT,.8); rows(1); SEATS[0].at(0,.6,0,1); X.put(t,(.98,1.0,0),-.25,arm=(.05,1.25),az=(.05,.55),lean=.10,head=(.15,.1),tag=False); N.put(t,(-.95,2.6,0),.4,look=(.5,-.3),arm=(.2,.2),tag=False,**fear); LX.location=(0,0,2.5); LX.data.color=(1,.04,.04); LX.data.energy=mix(120,220,.5+.5*wob(t*6)); q=u if s<DUR-a-.05 else 1
        look(mv((.10,-3.9,1.50),(0,-2.3,1.22),ss(0,1,u)),(.18,.6,1.20),21,J,key=.40,rim=1.4,top=.45,amb=.10,rimc=(1,.05,.05),rimc2=(.2,.4,1),keyc=(.75,.82,1))
rd2=[.3,-.4,.1,.5,-.2,-.5,.35,-.1,.45,-.3,.2,-.45,.1]
