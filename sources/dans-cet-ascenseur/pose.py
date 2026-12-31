TOM,MAY,LIN=E_
LS=light('AREA',(1,.95,.85),12); LB=light('POINT',(1,.8,.4),.3)
def eyes(p,k):
    for q in p.pu: q.scale=(k,1,k)
def pose(f):
    t=f/FPS; i=max(k for k in range(len(SH)) if t>=CUTS[k]-1e-6); a,b=CUTS[i],CUTS[i+1]; u=(t-a)/(b-a); s=t-a; n=SH[i][0]; wob=math.sin
    tk=lambda c: AMP[c][min(f,len(AMP[c])-1)]; sh=lambda k,q,sp=9:q*noise.noise(V3((t*sp,k*13.7,0)))
    for x in ALL:
        x.show(False)
        if not x.fl: eyes(x,1)
    for m in MUM.arm: m.scale=(1,1,1)
    burst(-1,K); LX.data.energy=0; LX.data.color=(1,.05,.05); LX.data.shadow_soft_size=.25; LB.data.energy=0; LS.data.energy=0; em(LIT,.30*(5)); em(NUMM,3); em(EYM,4); J=sh(1,.014,6); CA.location=(0,0,0); CA.rotation_euler=(0,0,0); doors(DB,0); doors(DM,0); SHK.location=(0,-4.6,-60); FIN.location=(0,0,-60)
    fear=dict(brow=-.35,by=.02,smile=-.9,wide=1.18); joy=dict(smile=1.1,brow=-.1,by=.04,wide=1.1)
    def lift(e=70,col=(1,.90,.74)): LX.location=(0,1.5,2.75); LX.data.energy=.62*e; LX.data.color=col; LX.data.shadow_soft_size=.6
    def sun(e,p,r,col,sz=12): LS.location=p; LS.rotation_euler=r; LS.data.energy=e; LS.data.color=col; LS.data.size=sz
    BEA=dict(rim=.5,key=.62,top=.25,amb=.95,ambc=(.13,.50,1),rimc=(1,.95,.8),rimc2=(1,.85,.7)); GLD=dict(rim=.8,key=.8,top=.4,amb=.55,ambc=(.75,.65,.9),keyc=(1,.94,.80),rimc=(1,.7,.25),rimc2=(1,.4,.6))
    ROO=dict(rim=.6,key=.6,top=.3,amb=.30,ambc=(.55,.6,1),keyc=(1,.85,.65),rimc=(1,.6,.3),rimc2=(.4,.5,1)); CAB=dict(rim=.5,key=.75,top=.3,amb=.30,ambc=(.8,.75,.9),keyc=(1,.92,.8),rimc=(1,.6,.4),rimc2=(.4,.6,1)); RED=dict(rim=1.2,key=.42,top=.2,amb=.10,ambc=(.4,.4,.8),keyc=(.75,.82,1),rimc=(1,.06,.05),rimc2=(.2,.4,1))
    def beach(): sun(7500,(6,-6,20),(-.1,.25,0),(1,.93,.78),6)
    def stand(who,back=False,**k):
        P0={'K':(K,(-.88,.62,0)),'N':(N,(.88,.66,0)),'M':(MAY,(-1.12,1.42,0)),'L':(LIN,(1.14,1.46,0))}
        for c in who: x,p=P0[c]; x.put(t+ord(c)*.37,p,0,arm=(.15,.15),tag=False,**{**fear,**k})
    if n=='hook':
        world('cab','pane','w1'); num('1'); beach(); lift(85); doors(DA,mix(.80,1,ss(0,.15,u))); x=mix(-1.05,1.75,u); FIN.location=(x,-2.5-.35*wob(x*1.3),.04*wob(t*9)); FIN.rotation_euler=(0,0,-.25*math.cos(x*1.3)); w_=dict(arm=(.2,.2),talk=.35,look=(0,.05),**{**joy,'wide':1.2})
        K.put(t,(-.80,.45,0),0,tag=False,**w_); N.put(t,(.82,.45,0),0,tag=False,**w_); MAY.put(t,(-.42,1.5,.0),0,tag=False,**w_); LIN.put(t,(.45,1.5,.0),0,tag=False,**w_); TOM.put(t,(0,mix(.25,-.45,u),.10*abs(wob(t*8))),0,arm=(1.0+.2*wob(t*12),1.0-.2*wob(t*12)),az=(.2,.2),talk=.6,tag=False,**joy)
        look(mv((.30,-6.3,1.75),(.10,-5.5,1.70),u),(0,-.2,1.28),29,J,**BEA)
    elif n=='run':
        world('cab','pane','w1'); num('1'); beach(); doors(DA,1); TOM.run(t,(0,mix(-1.0,-4.6,ss(0,.85,u)),0),0,sp=15,arm=(2.6+.3*wob(t*15),2.6-.3*wob(t*15)),az=(.3,.3),talk=.6,lean=.05,**joy); x=mix(4.6,.2,u**1.2); FIN.location=(x,mix(-10.5,-5.6,u),-.9*ss(.86,1,u)); FIN.rotation_euler=(0,0,pi-.75)
        K.put(t,(-.75,.35,0),.1,tag=False,arm=(.2,1.4),talk=.6,**fear) if u>.4 else None
        look(mv((.55,.55,2.0),(.35,.15,1.9),u),(0,-4.8,.95),20,J+.04,**BEA)
    elif n=='shark':
        world('cab','pane','w1'); num('1'); beach(); doors(DA,1); d=t-B0; em(LIT,.30*(3)); e=ss(-.22,.10,d); c=ss(.16,.30,d); z=mix(-3.6,1.15,e)-5.2*ss(.72,1.5,d)**1.5; shark(z,mix(1.0,-.27,c)); 
        if c<.95: TOM.put(t,(0,-4.6,max(0,z+.35)),pi*ss(-.2,.02,d),arm=(2.7,2.7),az=(.5,.5),leg=(.5,-.5),talk=1,wide=1.4,brow=-.4,tag=False)
        K.root.location=(0,-4.6,-.1); K_c=K.cols; K.cols=[lin('f3cf8a')]*4; burst(max(0,d+.18),K,g=6.5,pw=3.2) if d>-.18 else None; K.cols=K_c
        q=math.exp(-max(0,d)*4.5)*(d>-.1); look((.35+sh(5,.35*q,30),.45,1.75+sh(6,.35*q,30)),(0,-4.6,mix(1.4,2.0,e)),19,sh(7,.14*q,25),**BEA)
    elif n=='four':
        world('cab','pane','w1'); num('1'); beach(); lift(90); doors(DA,1-ss(.55,1,u)); stand('ML',talk=0); K.put(t,(-.42,.55,0),.05,arm=(.4,.4),talk=tk('k'),look=(.1,-.3),tag=False,**fear); N.put(t,(.52,.65,0),-.05,arm=(1.9,1.9),az=(-.2,-.2),look=(0,-.3),tag=False,**fear); look(mv((.1,-2.9,1.55),(0,-2.2,1.55),u),(0,.7,1.45),22,J,**BEA)
    elif n=='nobody':
        world('cab','pane'); num('1' if u<.75 else '2'); lift(95); doors(DA,0); N.put(t,(0,.55,0),pi,arm=(.25+.3*tk('f'),.25+.3*tk('f')),az=(1.35,1.35),brow=.42,wide=1.12,talk=tk('f'),smile=-.8,lean=.06); K.put(t,(-.95,1.25,0),pi-.9,look=(.6,0),tag=True,**fear); LIN.put(t,(1.02,1.3,0),pi+.9,look=(-.6,0),tag=False,**fear); look(mv((0,2.95,1.55),(0,2.45,1.6),u),(0,.5,1.52),21,J,**CAB)
    elif n=='gold':
        world('cab','pane','w2'); num('2'); lift(50); sun(2600,(0,-6,6.8),(0,0,0),(1,.90,.62),8); LB.location=(0,-3,3); LB.data.energy=300; doors(DA,ss(.05,.75,u)); LID.rotation_euler=(0,0,0); TNG.scale=(.01,)*3; [setattr(o,'hide_render',True) for o in MEY]; [setattr(o,'hide_render',True) for o in TTH]; stand('KNML'); look(mv((.0,2.95,2.40),(0,1.7,2.05),u),(0,-3.8,1.00),18,J,**GLD)
    elif n=='gold2':
        world('cab','pane','w2'); num('2'); lift(70); LB.location=(0,-2.4,1.2); LB.data.energy=170; doors(DA,1); K.put(t,(-.5,.7,0),0,arm=(.2,.2),talk=tk('k'),tag=False,**{**joy,'smile':.6}); N.put(t,(.62,.95,0),0,arm=(.2,.2),tag=False,brow=.25); LIN.put(t,(1.0,1.8,0),0,tag=False,**joy); MAY.put(t,(.05,mix(.9,.35,u),0),0,arm=(1.2,1.2),look=(0,-.2),talk=.4,**{**joy,'wide':1.3}); look(mv((.25,-2.7,1.35),(.1,-2.1,1.5),u),(0,.6,1.45),22,J,**GLD)
    elif n in('maya','snap'):
        world('cab','pane','w2'); num('2'); sun(2600,(0,-6,6.8),(0,0,0),(1,.90,.62),8); LB.location=(-1,-2.0,3); LB.data.energy=170; doors(DA,1); d=t-B1; op=ss(-.02,.10,d)*(1-ss(.52,.66,d)); see=d>-.45
        [setattr(o,'hide_render',not see) for o in MEY]; [setattr(o,'hide_render',d<0) for o in TTH]; TNG.scale=(1,max(.01,2.0*op),1) if d>0 else (.01,)*3; LID.rotation_euler=(1.15*op+.05*(see and d<0)*(wob(t*40)*.5+.5)+.05*(d>.66)*abs(wob(t*18)),0,0)
        if d<0: p=ss(0,.62,u); MAY.put(t,(0,mix(-.5,-2.75,p),.0),0,arm=(.3+.4*wob(t*8)*(1-p),mix(.3,1.45,ss(.55,.85,u))),leg=(.5*wob(t*8)*(1-p),-.5*wob(t*8)*(1-p)),lean=.14*ss(.55,.85,u),tag=False)
        elif d<.62: p=ss(.10,.48,d); MAY.put(t,(0,mix(-2.75,-4.3,p),1.2*wob(p*pi*.8)+.35*p),0,arm=(2.6,2.6),az=(.5,.5),leg=(.5*wob(t*20),-.5*wob(t*20)),lean=1.0*p,talk=1,tag=False,**fear)
        q=math.exp(-max(0,d)*4)*(d>=0)
        if n=='maya': look(mv((2.9,-.75,1.9),(2.5,-1.3,1.5),u),(0,mix(-2.2,-3.4,u),1.05),19,-.03+J,**GLD)
        else: look((.75+sh(5,.3*q,30),-.55,1.65+sh(6,.3*q,30)),(0,-4.3,1.20),21,sh(7,.13*q,25),**GLD)
    elif n in('mir1','mir2'):
        world('cab','pane') if n=='mir1' else world('cab','mir'); num('2'); fl=1 if n=='mir1' else (.35 if int(t*17)%5==0 else .8); em(LIT,.30*(5*fl)); lift(80*fl); doors(DA,0)
        if n=='mir1': K.put(t,(-.25,1.25,0),pi-.05,arm=(.2,.2),look=(0,.05),talk=tk('k'),tag=False,**{**fear,'wide':1.1+.25*u}); N.put(t,(.72,.55,0),.35,arm=(.2,.2),tag=False,**fear); LIN.put(t,(-1.0,.5,0),-.3,arm=(1.8,1.8),tag=False,**fear); look(mv((-.05,2.98,1.6),(-.15,2.45,1.62),u),(-.2,1.2,1.55),22,J,**CAB)
        else:
            BACKP.hide_render=True
            K.put(t,(-.50,1.75,0),pi,arm=(.2,.2),tag=False,**fear); N.put(t,(.95,1.0,0),pi,arm=(.2,.2),tag=False,**fear); 
            K2.put(t,(-.50,4.35,0),0,arm=(.2,.2),talk=0,tag=False,**{**fear,'wide':1.1+.2*u}); N2.put(t,(1.0,4.75,0),0,arm=(.2,.2),tag=False,**fear); L2.put(t,(-1.2,5.0,0),0,arm=(.2,.2),tag=False,**fear)
            g=ss(.35,.8,u); TOM.put(1,(.46,5.2,0),0,arm=(.1,.1),blink=False,smile=mix(.05,1.6,g),wide=1.15,look=(-.3*g,0),head=(0,0)); MAY.put(1,(-.06,5.6,0),0,arm=(.1,.1),blink=False,smile=mix(.05,1.6,g),wide=1.15,look=(.3*g,0)); eyes(TOM,1.45); eyes(MAY,1.45); LB.location=(0,4.4,2.6); LB.data.energy=60*fl; LB.data.color=(.6,.8,1)
            look(mv((.35,.35,1.85),(.25,1.0,1.80),u),(.10,4.6,1.52),25,J,**{**CAB,'key':.5,'rim':.3,'ambc':(.5,.65,1)})
    elif n in('room','room2','mum'):
        world('cab','pane','w3'); num('3'); lift(35); LB.location=(3.3,-7.6,2.2); LB.data.color=(1,.62,.28); LB.data.energy=420; sun(260,(0,-4.6,4.8),(0,0,0),(1,.78,.55),5); doors(DA,ss(.05,.6,u) if n=='room' else 1)
        MUM.put(t,(0,-4.6,0),pi,arm=(.25,.25) if n!='mum' else (1.25,1.25),az=(.1,.1) if n!='mum' else (.35,.35),smile=1.0,wide=1.0,talk=tk('m'),head=(.0,.10*wob(t*1.3)),lean=.0)
        if n=='room': stand('KNL'); look(mv((.0,2.95,2.40),(0,1.9,2.10),u),(0,-4.2,1.10),18,J,**ROO)
        elif n=='room2': look(mv((.05,.2,1.65),(0,-1.3,1.6),u),(0,-4.6,1.45),23,J,**ROO)
        else: em(LMP,6 if u<.55 or int(t*22)%3 else 1); eyes(MUM,mix(1,1.55,ss(.55,.95,u))); look(mv((.0,-2.7,1.72),(0,-3.15,1.75),u),(0,-4.6,1.72),24,J+.03*u,**ROO)
    elif n=='step':
        world('cab','pane','w3'); num('3'); lift(70); LB.location=(0,-3,2.4); LB.data.color=(1,.62,.28); LB.data.energy=90; doors(DA,1); p=ss(.15,.7,u); K.put(t,(-.15,mix(.55,.12,p),.0),0,arm=(.2,.8*p),leg=(0,.75*p),look=(0,.1),smile=.35,brow=-.25,by=.04,wide=1.12,talk=tk('k'),tag=False); N.put(t,(.75,1.0,0),0,arm=(.2,.3+1.0*ss(.7,1,u)),look=(-.6,0),**fear); LIN.put(t,(-1.0,1.5,0),0,tag=False,**fear); look(mv((.75,-1.75,.42),(.55,-1.95,.60),u),(-.05,.2,mix(.55,.95,u)),18,-.05+J,**ROO)
    elif n=='scream':
        world('cab','pane','w3'); num('3'); lift(70); doors(DA,1); q=ss(0,.2,u); K.put(t,(-.35,mix(.1,.75,q),0),-.5,lean=-.2*q,arm=(1.6,1.6),talk=.5,tag=False,**fear); N.put(t,(.35,.75,0),.25,arm=(.6,1.6),az=(.1,-.35),talk=max(.5,tk('f')*1.2),brow=.42,wide=1.3,lean=.08,tag=False); look(mv((.15,-2.0,1.5),(.2,-1.15,1.58),ss(0,.5,u)),(.12,.75,1.55),21,.07+sh(3,.07,20),**ROO)
    elif n=='evil':
        world('cab','pane','w3'); num('3'); em(LMP,2); LB.location=(0,-5.6,3.6); LB.data.color=(1,.12,.06); LB.data.energy=300; doors(DA,1); g=ss(.10,.30,u); e=ss(.35,.95,u)**1.4; MUM.put(t,(0,-4.6+.5*e,0),pi,arm=(1.52+.03*wob(t*9),1.52-.03*wob(t*9)),az=(-.05,-.05),blink=False,wide=1+.35*g,brow=.5*g,smile=1.6,talk=1.1*g,head=(.0,.55*g*wob(t*3)),lean=.10*g,sq=1+.12*g); eyes(MUM,1+.62*g)
        for m in MUM.arm: m.scale=(1,1,mix(1,6.2,e))
        look(mv((.28,.9,1.75),(.1,.2,1.62),u),(0,-4.4,1.62),20,.08*u+sh(3,.05,16),**{**ROO,'amb':.16,'key':.7,'rim':1.1,'rimc':(1,.1,.05),'rimc2':(1,.1,.1)})
    elif n=='grab':
        world('cab','pane','w3'); num('3'); lift(80); LB.location=(0,-2.0,2.8); LB.data.color=(1,.12,.06); LB.data.energy=80; doors(DA,1-ss(.55,.92,u)*1.0); c=ss(.12,.24,u); p=ss(.28,.80,u)**1.5; ly=mix(.75,-6.5,p); em(LIT,.30*(5 if int(t*20)%4 else 1.5))
        MUM.put(t,(0,-7.4,0),pi,arm=(1.52,1.52),az=(0,0),tag=False) 
        LIN.put(t,(.12,ly,.45*c),0,arm=(2.7,2.7),az=(.4,.4),leg=(.6*wob(t*21),-.6*wob(t*21)),talk=1,tag=False,**fear)
        L_=max(1.0,(ly+7.2)/.80); 
        for m in MUM.arm: m.scale=(1,1,L_ if u>.1 else L_*.9)
        K.put(t,(-.85,1.15,0),-.1,arm=(1.4,1.7),talk=.8,tag=False,**fear); N.put(t,(.95,1.25,0),.1,arm=(1.7,1.4),talk=.8,tag=False,**fear); look((1.75+sh(5,.05,14),mix(-3.1,-3.6,u),1.75),(-.05,.2,1.30),19,-.05+sh(7,.06,12),**{**ROO,'rimc':(1,.1,.05)})
    elif n in('drop','float'):
        world('cab','pane'); fl=int(t*23)%5>0; em(LIT,.30*(4.5 if fl and n=='drop' else (2.5 if int(t*17)%3 else .3))); lift((80 if fl else 15) if n=='drop' else 40,(1,.90,.74) if n=='drop' and u<.45 else (1,.10,.06)); doors(DA,0)
        if n=='drop': num('3' if u<.45 else ('2' if u<.6 else ('1' if u<.75 else '-10'))); dn=ss(.42,.75,u); z=.75*dn; jr=math.exp(-abs(u-.42)*14)
        else: num('-10' if u<.30 else ('-50' if u<.62 else '-100')); z=.85+.12*wob(t*2.4)-(.85*ss(.93,1,u)); jr=.6*ss(.90,1,u); dn=1
        K.put(t,(-.55,1.0,z),pi-.35+.3*wob(t*1.7)*dn,arm=(2.5+.3*wob(t*6),2.2-.3*wob(t*7)) if dn>.1 else (.3,.3),az=(.5,.5),leg=(.4*wob(t*5)*dn,-.5*wob(t*4)*dn),roll=.30*wob(t*1.9)*dn,talk=max(.5*dn,tk('k')),look=(0,.8),tag=False,**{**fear,'wide':1.3}); N.put(t,(.62,.8,z*.85+.10*wob(t*3)*dn),pi+.3,arm=(2.0-.4*wob(t*6),2.6+.3*wob(t*5)) if dn>.1 else (.3,.3),az=(.5,.5),leg=(-.4*wob(t*5)*dn,.5*wob(t*4.4)*dn),roll=-.35*wob(t*2.1+1)*dn,talk=.8*dn,tag=False,**fear)
        look((.10+sh(5,.03+.22*jr,26),2.95,1.35+sh(6,.03+.2*jr,26)),(0,.6,1.85),19,.05*wob(t*3)+sh(7,.05+.12*jr,14),**({**RED,'amb':.2,'key':.6} if n=='float' else CAB))
    elif n=='shaft':
        world('shaft'); num('x'); 
        for k,g in enumerate(RNG): g.location.z=((k*3+t*34)%48)-14
        zc=mix(8,-1.2,u**1.3); CX.location=(sh(2,.12,14),0,zc); CX.rotation_euler=(sh(3,.07,9),sh(4,.09,9),0); [setattr(o.location,'z',zc+3+20) for o in CBL]; LX.location=(0,1.5,zc-3.2); LX.data.color=(1,.25,.10); LX.data.energy=420; LB.location=(0,1.5,-3); LB.data.energy=160; LB.data.color=(.4,.6,1)
        K.root.location=(1.6,1.5,zc); kc=K.cols; K.cols=[(1,.45,.05)]*4; burst(.15+(s*2.2)%.8,K,g=-9,pw=2.0); K.cols=kc
        look((1.0,.3,-7),(0,1.5,zc-.5),19,.25*u+sh(5,.05,18),**{**RED,'key':.3})
    elif n in('dark','open'):
        world('cab','pane','twin','w4'); num('??'); q=n=='open'; em(LIT,.30*(0 if not q else .25)); lift(26 if not q else 16,(1,.08,.05)); doors(DB,1); doors(DA,0 if not q else ss(.05,.8,u)); LB.location=(0,-3.8,2.7); LB.data.color=(1,.95,.85); LB.data.energy=190 if q else 0
        K.put(t,(-.90 if q else -.5,.6 if q else 1.25,0),0 if q else pi-.25,arm=(.3,.3),sit=0 if q else mix(.9,0,ss(.2,.8,u)),talk=tk('k'),look=(.7*wob(t*3),.3),tag=False,**fear); N.put(t,(.90 if q else .55,.6 if q else 1.0,0),0 if q else pi+.2,arm=(.3,.3),sit=0 if q else mix(.9,0,ss(.4,1,u)),look=(-.4,.5),tag=False,**fear)
        if q: twins(t,0)
        look(mv((0,2.95,1.35),(0,2.6,1.5),u) if not q else mv((0,2.95,2.35),(0,2.4,2.15),u),(0,1.0,1.25) if not q else (0,-3.2,1.45),21,J,**{**RED,'key':.35 if not q else .25,'amb':.07})
    elif n in('same','same2','dbl'):
        world('cab','pane','twin','w4'); num('??'); em(LIT,.30*(3.2)); lift(18,(1,.25,.15)); doors(DB,1); doors(DA,1); LB.location=(0,-3.6,2.75); LB.data.color=(1,.95,.88); LB.data.energy=70; twins(t,0 if n=='same' else (ss(.3,.8,u) if n=='same2' else 1),tk('d') if n=='dbl' else 0)
        if n=='same': K.put(t,(-.90,.6,0),0,arm=(.2,.2),tag=False); N.put(t,(.90,.6,0),0,arm=(.2,.2),tag=False)
        look(mv((0,2.6,2.15),(0,1.0,1.85),u) if n=='same' else (mv((0,-.1,1.62),(0,-.75,1.6),u) if n=='same2' else mv((-.12,-1.75,1.62),(-.10,-2.15,1.66),u)),(0,-3.4,1.45) if n!='dbl' else (-.10,-3.5,1.62),23,J,**{**CAB,'key':.55,'amb':.16,'rim':.3,'ambc':(.6,.75,1)})
    elif n=='hand':
        world('cab','pane'); num('??'); em(LIT,.30*(2.2)); lift(35,(1,.55,.4)); doors(DA,1); K.put(t,(-.50,1.0,0),-.35*ss(.3,.8,u),arm=(.2,.9*ss(.2,.7,u)),az=(.05,-.35*ss(.2,.7,u)+.4),look=(.9*ss(.3,.7,u),0),talk=tk('k'),tag=False,**fear); N.put(1.0,(.52,1.0,0),0,arm=(.05,.05),head=(.45,0),look=(0,-1),blink=False,smile=.05,tag=False); look(mv((.05,-1.9,1.55),(.02,-1.4,1.55),u),(0,1.0,1.42),23,J,**RED|{'amb':.16,'key':.6})
    elif n=='smile':
        world('cab','pane'); num('??'); em(LIT,.30*(2.2 if int(t*19)%6 else .4)); lift(35,(1,.4,.3)); doors(DA,1); g=ss(.05,.35,u); N.put(1.0,(.35,1.0,0),0,arm=(.05,.05),head=(mix(.45,-.05,g),.30*g),look=(0,mix(-1,0,g)),blink=False,smile=mix(.05,1.8,ss(.25,.6,u)),wide=1+.3*g,brow=.1,tag=False); eyes(N,1+.55*ss(.2,.5,u)); K.put(t,(-.62,1.15,0),-.7,arm=(1.6,1.6),look=(.9,0),lean=-.12,tag=False,**fear); look(mv((.25,-1.2,1.55),(.33,-.42,1.58),ss(.05,1,u)),(.30,1.0,1.54),23,J+.06*u,**RED|{'amb':.16,'key':.62})
    else:
        world('cab','pane','twin','w4'); num('??'); em(LIT,.30*(2.6 if int(t*15)%7 else .5)); lift(45,(1,.35,.25)); doors(DB,1); doors(DA,1); LB.location=(0,-3.6,2.7); LB.data.energy=25; LB.data.color=(.6,.8,1); w=.22+.08*wob(t*8)
        K.put(t,(0,.25,0),0,arm=(.2,.2),look=(.9*wob(t*2.6),0),head=(0,.15*wob(t*2.6)),talk=tk('k'),tag=False,**{**fear,'wide':1.28}); N.put(1.0,(.62,1.25,0),.12,arm=(1.45,1.1),az=(.0,.1),blink=False,smile=1.8,wide=1.25,tag=False); eyes(N,1.5)
        for x,p,am in((K2,(-.98,-2.0,0),1.5),(TOM,(1.0,-2.0,0),1.5)): x.put(1.0,p,pi,arm=(am,am) if u>.35 else (.1,.1),tag=False)
        look(mv((0,-2.95,1.62),(0,-2.35,1.60),u),(0,.4,1.42),21,J,**RED|{'amb':.14,'key':.55})
def twins(t,g,tl=0):
    q=dict(arm=(.05,.05),blink=False,tag=False)
    for x,p,h in((K2,(-.12,-3.45,0),0),(N2,(.72,-3.75,0),0),(TOM,(-.95,-3.95,0),1),(MAY,(-.45,-4.75,0),1),(LIN,(.45,-4.75,0),1)):
        x.put(1.0,p,pi,smile=mix(.05,1.7,g),wide=1+.22*g,talk=tl if x is K2 else 0,**q); eyes(x,1+.5*g)
