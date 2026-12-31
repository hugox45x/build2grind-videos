TOM,MAY,PAP,ZOE,LIN,MIL=E_
LS=light('AREA',(1,.95,.85),16)
FZ=dict(arm=(.62,-.62),leg=(-.55,.55))
def pose(f):
    t=f/FPS; i=max(k for k in range(len(SH)) if t>=CUTS[k]-1e-6); a,b=CUTS[i],CUTS[i+1]; u=(t-a)/(b-a); s=t-a; n=SH[i][0]; wob=math.sin
    tk=lambda c: AMP[c][min(f,len(AMP[c])-1)]; sh=lambda k,q,sp=9:q*noise.noise(V3((t*sp,k*13.7,0)))
    for x in ALL: x.show(False)
    burst(-1,K); HN.show(False); LX.data.energy=0; LX.data.color=(1,.05,.05); J=sh(1,.014,6)
    fear=dict(brow=-.35,by=.02,smile=-.9,wide=1.18)
    CARS[0].location=(-1.6,10,0); CARS[1].location=(1.7,15,0)
    def siren(on,e=1):
        p=.5+.5*wob(t*7.5); em(SM,(.8+3.2*p) if on else .15); SREF.rotation_euler.z=t*7.5; LS.location=(3,-2,24); LS.rotation_euler=(.12,.10,0); LS.data.energy=(2100 if on else 7000); LS.data.color=(1,.62,.55) if on else (1,.95,.85)
        if on: LX.location=(-1.6,1.2,5.6); LX.data.energy=(150+650*p)*e
        bs(SKYM).inputs['Emission Color'].default_value=((.42,.16,.42,1) if on else (.16,.50,1,1)); em(SKYM,.42 if on else 1.0); em(CLD,.4 if on else .8)
    RS=dict(rim=1.2,key=.7,top=.35,amb=.24,ambc=(.62,.55,.9),rimc=(1,.12,.10),rimc2=(.35,.5,1)); DAY=dict(rim=.6,key=.8,top=.4,amb=.75,ambc=(.75,.85,1),rimc=(.9,.95,1),rimc2=(1,.85,.7))
    def fz(x,p,rz=0,k=1,**q): x.put(1.0,p,rz,**{**dict(arm=(.62*k,-.62*k),leg=(-.55*k,.55*k),blink=False,smile=.5,tag=False),**q})
    def papy(p,c,mode):   # the only one who moves while everybody is frozen
        rz=.0
        if mode=='turn': PAP.put(t,p,mix(1.25,.05,ss(.25,.75,c)),arm=(.2,mix(.2,2.5+.22*wob(t*8),ss(.6,.8,c))),az=(.06,.3),head=(0,.25*wob(t*1.3)),look=(.6*wob(t*1.7),0),smile=1,tag=False)
        elif mode=='wave': PAP.put(t,p,.0,arm=(.2,2.45+.25*wob(t*7)),az=(.06,.3),smile=1,tag=False)
        else: PAP.run(t,(p[0]-c*1.3,p[1],p[2]),-pi/2,sp=5,amp=.45,lean=.03,smile=1,tag=False)
    def crowd(tom=True,nina=True,leo=True,extra=True,may=True):
        if tom: fz(TOM,(.25,.2,0),0,1,tag=True)
        if leo: fz(K,(-1.45,-.9,0),.12,-1,smile=-.4)
        if nina: fz(N,(1.75,-.5,0),-.15,.8,smile=-.3)
        if may: fz(MAY,(2.7,2.6,0),-.1,1)
        fz(ZOE,(1.0,4.8,0),0,-1); fz(LIN,(-.3,7.4,0),pi,1)
        if extra: fz(SH_X[0],(-2.2,7.2,0),0,.9); fz(SH_X[1],(1.9,8.3,0),pi,-.9); fz(SH_X[2],(3.9,7.0,.12),.3,.7); fz(SH_X[3],(-4.2,6.0,.12),-.2,.8)
    AIR={**DAY,'key':.42,'rim':.35,'top':.15,'amb':.55}
    ST=('city','sky','skyf','ceil')
    if n in('hook','end'):
        world(*ST); siren(True); e=n=='end'; crowd(tom=not e,nina=not e); papy((-1.0,2.5,0) if not e else (.75,2.0,0),u,'turn' if not e else 'wave')
        HN.at((.9+1.0*wob(t*1.1+1) if not e else -.5+.8*wob(t*.9),2.6,3.15+.25*wob(t*1.6)),.2,.2*wob(t),1,t)
        if not e: TOM.put(1.0,(.25,.2,0),0,arm=(.62,-.62),leg=(-.55,.55),blink=False,smile=-.4,wide=1.1,look=(0,.6*ss(.5,.7,u)))
        look(mv((.30,-5.6,1.15),(.18,-4.2,1.35),ss(0,1,u)) if not e else mv((.2,-4.2,1.4),(.3,-5.4,1.2),u),(.15,1,mix(2.35,2.15,u)),20,J,**RS)
    elif n=='tom':
        world(*ST); siren(True); crowd(tom=False,leo=False,nina=False); papy((-1.15,2.7,0),1,'wave'); q=ss(.35,1,u); 
        TOM.put(1.0,(.25,.2,0),0,arm=(.62,-.62),leg=(-.55,.55),blink=False,wide=mix(1.15,.75,q),brow=-.45*q,by=.07*q,smile=-.8,look=(0,mix(.9,-.4,ss(.1,.4,u))),head=(-.30*q+sh(4,.05*q,25),sh(5,.05*q,25)),talk=.95*ss(.6,.95,u),tag=False,sq=1+.05*q); HN.at((.4,3.4,4.0),.1,0,.6,t)
        look(mv((.28,-2.5,1.65),(.26,-1.35,1.72),ss(0,1,u)),(.25,.2,1.72),25,J+.05*q,**RS)
    elif n=='grab':
        world(*ST); siren(True); crowd(tom=False,leo=True,nina=True); papy((-1.0,2.5,0),1,'wave'); d=t-B0; z=0
        if d<0: hz_=mix(7,0,ss(-.18,0,d)**2); HN.at((.25,.2,hz_),.0); TOM.put(t,(.25,.2,0),0,head=(.6,0),lean=.35,arm=(.9,.9),talk=1,wide=.8,brow=-.3,tag=False)
        else: z=7.5*ss(.42,1.30,d)**1.5; HN.at((.25,.2,z),ss(0,.14,d)); TOM.put(t,(.25,.2,z),0,arm=(2.3+.4*wob(t*22),2.3-.4*wob(t*22)),leg=(.6*wob(t*20),-.6*wob(t*20)),talk=1,wide=1.35,brow=-.4,by=.06,tag=False)
        q=math.exp(-max(0,d)*5)*(d>=0); look((.2+sh(5,.4*q,30),-5.2,1.5+sh(6,.4*q,30)),(.25,.6,1.9+z*.35),20,sh(7,.15*q,25),**RS)
    elif n=='up':
        world(*ST,'shoe'); siren(True); z=mix(6,27,ss(0,.62,u)); HN.at((.25,1.0,z),1); TOM.put(t,(.25,1.0,z),0,arm=(2.3+.5*wob(t*19),2.3-.5*wob(t*19)),leg=(.7*wob(t*17),-.7*wob(t*17)),talk=1,wide=1.35,tag=False,**{k:v for k,v in fear.items() if k!='wide'}) if u<.62 else HN.show(False)
        q=ss(.56,.80,u); zz=mix(17,.13,min(1,max(0,(u-.52)/.28))**2); bn=.55*abs(wob((u-.80)*22))*math.exp(-(u-.80)*22) if u>.8 else 0; SHOE.location=(.15,-.5,zz+bn); SHOE.rotation_euler=(t*9*(u<.8)+(0),.4*(u<.8),.5+(t*7 if u<.8 else 1)); crowd(tom=False,leo=False,nina=False,extra=False) if q>.2 else None
        look(mv((.5,-3.0,.45),(.45,-2.9,.55),q),mv((.25,.9,mix(8,14,u)),(.15,-.2,.45),q),mix(17,20,q),mix(.12,0,q)+J,**{**RS,'amb':.6})
    elif n=='resume':
        world(*ST); on=u<.16; siren(on); K.put(t,(0,-.6,0),0,arm=(.25,.25),look=(.8*wob(t*2.1),.2),head=(0,.35*wob(t*2.1)),talk=tk('k'),tag=False,**fear); r=max(0,s-.16*(b-a)-.2)
        if on: crowd(tom=False,leo=False); papy((-1.3,2.5,0),1,'wave')
        else:
            for x,p,d,o in((MAY,(2.7,2.6,0),0,0),(ZOE,(1.1,4.8,0),0,1),(SH_X[0],(-2.2,7.2,0),0,2),(PAP,(-1.3,2.5,0),0,3)): x.run(t,(p[0],p[1]-1.25*r,0),0,sp=8,amp=.5,lean=.02,smile=1,tag=False)
            for x,p in((LIN,(-2.3,3.6,0)),(SH_X[1],(1.9,5.3,0))): x.run(t,(p[0],p[1]+1.25*r,0),pi,sp=8,amp=.5,lean=.02,tag=False)
            CARS[0].location.y=10-r*2.2 if r<2 else 5.6-(r-2)*3; CARS[0].location.x=-2.0-0*r; MAY.show(False) if r>2.4 else None
        look(mv((0,-4.6,1.6),(0,-3.0,1.6),u),(0,0,1.55),22,J,**(RS if on else DAY))
    elif n in('nina','nina2'):
        world(*ST); siren(False); c=n=='nina2'; N.put(t,(.35,-.2,0),-.05,arm=(.4,1.3+.1*wob(t*8)*tk('f')),az=(.1,.05),look=(0,.05) if c else (-.5,.05),brow=.28,by=.0,wide=1.1,talk=tk('f'),smile=-.5,lean=.10,head=(.05,.05),tag=not c); K.put(t,(-.52,.15,0),.35,look=(.8,0),head=(0,.3),tag=not c,**fear)
        for x,p,d in((ZOE,(-1.9,5.5,0),1),(SH_X[2],(2.0,6.5,0),-1)): x.run(t,(p[0]+.9*s*d,p[1],0),d*pi/2,sp=8,amp=.5,lean=.02,tag=False)
        PAP.put(t,(2.0,4.2,0),0,arm=(.2,.2),smile=1,tag=False)
        look(mv((.10,-3.0,1.55),(.12,-2.5,1.55),u) if not c else mv((.33,-1.75,1.58),(.34,-1.08,1.66),u),(.02,0,1.5) if not c else (.34,-.2,1.62),24,J,**DAY)
    elif n=='siren':
        world(*ST); siren(s>.45); look(mv((-2.7,.6,2.6),(-3.0,1.5,3.6),ss(0,1,u)),(-3.5,4.2,4.7),24,.08+J,**(RS if s>.45 else DAY)); HN.at((2.5,14,mix(20,9,ss(.35,1,u))),.2,0,1,t)
    elif n in('mid','ball','milo'):
        world(*ST,'ball'); siren(True); fz(K,(-.1,0,0),0,1.25,tag=n=='mid',look=(0,0) if n=='mid' else (.5,-.9),**{**fear,'wide':1.15}); fz(ZOE,(-2.0,3.6,0),0,-1); fz(MAY,(-1.0,6.0,0),pi,1); fz(SH_X[0],(1.2,7.5,0),0,1); fz(LIN,(-3.9,1.2,.12),-.2,.8)
        papy((2.3,4.4,0),u,'wave'); CARS[0].location=(-1.75,8.8,0); q=0
        if n!='milo': fz(MIL,(3.75,1.0,.12),-.6,.0,arm=(1.2,1.2),az=(-.2,-.2),look=(0,-.6)); fz(N,(3.9,2.1,.12),-.5,.0,**fear)
        if n=='mid': BALL.location=(3.45,.72,.75); HN.at((1.2,9,mix(12,6.5,u)),.2,0,1,t); look(mv((-.9,-4.6,1.0),(-.3,-3.5,1.35),u),(.1,0,1.5),20,J,**RS)
        elif n=='ball': p=ss(0,.85,u); BALL.location=mv((3.3,.75,.6),(.55,-.55,.34),p); BALL.location.z=.34+(.55*abs(wob(u*9))*(1-p)); BALL.rotation_euler=(0,-p*9,0); look(mv((1.5,-2.7,.50),(1.0,-2.4,.55),u),(mix(1.5,.35,p),0,mix(.55,.85,u)),19,-.04+J,**RS)
        else:
            BALL.location=(.55,-.55,.34); MIL.run(t,(mix(3.6,1.15,u),mix(.8,-.5,u),0),-pi/2+.25,sp=19,arm=(1.5,1.5),smile=1,wide=1.1); fz(N,(3.9,2.1,.12),-.5,.0,**fear); HN.at((mix(1.4,1.2,u),3.6,mix(8,4.2,u)),.1,0,1,t); look(mv((.6,-4.6,1.0),(.7,-4.0,.9),u),(1.0,.2,mix(1.6,1.9,u)),19,.04+J,**RS)
    elif n=='scream':
        world(*ST); siren(True); q=ss(0,.2,u); N.put(t,(3.0,1.6,0),-.35,arm=(.8,2.1),az=(.4,.5),talk=max(.55,tk('f')*1.2)*q,brow=-.45,wide=1.3,by=.06,lean=.2*q,tag=False); PAP.put(t,(2.0,5.4,0),0,arm=(.2,.2),smile=1,tag=False); look(mv((2.5,-1.3,1.55),(2.72,-.1,1.62),ss(0,.6,u)),(2.95,1.6,1.62),21,.09+sh(3,.08,20),**RS)
    elif n in('push','taken'):
        world(*ST,'ball'); siren(True); d=t-B1; fz(K,(-1.6,1.0,0),0,1.0,look=(.9,0),**fear); fz(ZOE,(-2.4,4.6,0),0,-1); fz(SH_X[0],(1.6,7.5,0),0,1); papy((2.7,3.8,0),1,'wave'); BALL.location=(-.05,-.9,.34) if t<B1-.4 else (-.05-1.3*min(1,(t-B1+.4)),-.9-.8*min(1,(t-B1+.4)),.34); X0=.95
        pt=B1-.55
        if t<pt: p=ss(a,pt,t); N.run(t,(mix(4.2,X0+1.0,p),mix(2.4,.35,p),0),-pi/2-.1,sp=22,brow=-.4,wide=1.3,talk=.8,arm=(1.6,1.6)); MIL.put(t,(X0-.25,-.35,0),.1,sit=.15,arm=(1.0,1.0),lean=.3,look=(0,-.5),smile=.8); HN.at((X0,.1,mix(9,5.5,p)),0,0,1,t)
        else:
            m=min(1,(t-pt)/.5); MIL.put(t,(mix(X0-.25,-1.1,m**.6),-.35-.8*m,.9*wob(m*pi)),-.3,arm=(2.2,2.2),az=(.6,.6),roll=-1.2*m if m<1 else -1.35,talk=.9,wide=1.3,tag=False)
            if d<0: q=ss(B1-.16,B1,t); N.put(t,(X0,0,0),-pi/2*(1-ss(pt+.2,B1,t)),arm=(1.6,1.6),leg=(.4,-.4),lean=.25,head=(-.5*q,0),look=(0,.9*q),wide=1.35,brow=-.4,talk=.5); HN.at((X0,.1,mix(5.5,0,q*q)),0)
            else:
                z=8*ss(.5,1.95,d)**1.5; HN.at((X0,.1,z),ss(0,.13,d)); N.put(t,(X0,.1,z),0,arm=(2.0+.3*wob(t*14),2.2-.3*wob(t*14)),az=(.2,.2),leg=(.5*wob(t*18),-.5*wob(t*18)),talk=.9,look=(-.5,-.8),wide=1.35,brow=-.45,by=.05,tag=n=='push')
        q=math.exp(-max(0,d)*5)*(d>=0)
        if n=='push': look((.7+sh(5,.4*q,30),mix(-5.2,-4.3,u),1.5+sh(6,.4*q,30)),(.45,.4,1.6),20,sh(7,.15*q,25),**RS)
        else: look((.2,-3.0,.7),(X0,.2,1.9+N.root.location.z*.85),20,.06+J,**RS)
    elif n=='run':
        world(*ST); siren(True); y=mix(7.0,-.5,u); K.run(t,(-.2,y,0),0,sp=21,look=(.1,.6),brow=.4,wide=1.15,smile=-.7,talk=tk('k'),tag=False); fz(ZOE,(-2.3,5.6,0),0,-1); fz(MAY,(2.0,4.0,0),pi,1); fz(LIN,(-1.8,1.5,0),0,1); fz(SH_X[1],(1.5,8.2,0),0,-1); PAP.put(t,(2.9,2.0,0),.4,arm=(.2,.2),smile=1,head=(0,-.4),tag=False); look((.15+sh(2,.12,6),y-3.0,.95),(-.1,y+.5,1.35),19,sh(3,.09,7),**RS)
    elif n=='jump':
        world(*ST); siren(True); d=ss(.30,.55,u); hz_=mix(1.6,2.9,min(1,u/.55)) if u<.55 else 2.9+5.5*((u-.55)/.45)**1.6; HN.at((.8,.1,hz_),1,0); N.put(t,(.8,.1,hz_),0,arm=(1.9,2.6),talk=.7,tag=False,look=(-.8,-.6),**fear)
        g=(-1.05,-.15,hz_-1.95)
        if u<.30: K.run(t,(-1.05,mix(4.2,1.2,u/.3),0),0,sp=21,brow=.4,look=(0,.8),tag=False)
        else: p=mv((-1.05,1.2,0),g,d); K.put(t,(p[0],p[1],p[2]+.7*wob(d*pi)),0,arm=(2.9,2.9),az=(.05,.05),leg=(.5*wob(t*12)*d-.6*(1-d),-.5*wob(t*12)*d+.9*(1-d)),brow=.4,wide=1.2,talk=.7,look=(.4,.6),tag=False)
        MIL.put(t,(-2.5,-.6,0),-.6,arm=(1.5,1.5),talk=.8,look=(.6,.9),tag=False,**fear); papy((2.8,3.4,0),1,'wave'); look(mv((-.4,-5.4,.75),(-.2,-4.6,.6),u),(-.1,.2,mix(1.7,2.6,u) if u<.55 else 2.6+(hz_-2.9)*.8),19,-.06+sh(3,.05),**RS)
    elif n in('rise1','rise2','sky'):
        world(*ST); siren(False); LS.data.energy=900; z={'rise1':mix(6,15.5,u),'rise2':mix(15,25,u),'sky':mix(25.2,27.2,ss(0,.7,u))}[n]; hx=mix(.8,-1.9,ss(.4,1,u)) if n=='rise2' else (-1.9 if n=='sky' else .8); sw=.10*wob(t*5); HN.at((hx,.1,z),1); N.put(t,(hx,.1,z),0,arm=(1.6,2.2),talk=.5 if n!='sky' else 0,look=(-.8,0),tag=False,leg=(.3*wob(t*9),-.3*wob(t*9)),**fear)
        kz=z-1.0; rc=ss(.45,.8,u) if n=='sky' else 0; K.put(t,(hx-1.80,-.25,kz),0,arm=(mix(2.9,2.95+.08*wob(t*7),rc),2.9),az=(.05+.12*rc,.05),leg=(.5*wob(t*8),-.5*wob(t*8)),roll=sw,look=(0,-.9) if n=='rise1' else (0,.9),talk=tk('k'),head=(.25 if n=='rise1' else -.35,0),tag=False,**fear)
        if n=='rise1': look(mv((-1.6,-4.6,z+2.2),(-3.8,-3.4,z+4.4),ss(0,1,u)),(-.3,.6,z-1.2),17,J*2,**AIR)
        elif n=='rise2': look((hx-1.0,-5.6,z-.9),(hx-.6,.2,z+.55),20,.05+sh(3,.05),**AIR)
        else: look(mv((hx-2.6,-4.2,z-.6),(hx-2.2,-2.9,z-.2),u),(hx-1.6,0,z+1.0),19,J,**AIR)
    elif n=='sky2':
        world(*ST); siren(False); LS.data.energy=0; HN.at((-1.9,.1,27.4),1); N.put(t,(-1.9,.1,27.4),0,arm=(.6,1.2),tag=False,**fear); K.put(t,(-3.55,-.3,mix(28.3,29.4,ss(0,.7,u))),.35,arm=(1.55+.1*wob(t*6),1.3),az=(.9,.1),look=(-.9,-.2+.4*u),head=(.05,-.45),brow=-.3,by=.05,wide=mix(1.1,1.4,u),smile=-.5,talk=tk('k'),tag=False); look(mv((-2.0,-3.6,30.4),(-2.6,-2.6,31.6),ss(0,1,u)),(-3.9,.2,30.5),20,J,**AIR)
    elif n=='reveal':
        q=1-(1-min(1,u/.80))**3; world('city','sky','room'); siren(False); em(SKYM,.7); LS.location=(20,-30,70); LS.rotation_euler=(-.45+.9,.25,0); LS.data.energy=20000; [setattr(g.location,'z',-15) for g in(SKY,)]
        G.put(t,(0,37,1),0,arm=(.7+.1*wob(t*2),1.15+.15*wob(t*2)),az=(.35,-.05),look=(.2*wob(t),-.9),head=(.30,.10*wob(t*1.2)),smile=.9); HN.show(False); [fz(x,p,0,.8) for x,p in((MAY,(-1.9,2,0)),(ZOE,(.6,5,0)),(LIN,(1.9,-3,0)),(K,(0,-1,0)))]
        look(mv((0,-13,13),(8,-52,44),q),mv((0,6,3),(0,19,12),q),mix(22,28,q),0,key=.6,rim=.4,top=.15,amb=.6,ambc=(.9,.88,1),rimc=(1,.9,.8),rimc2=(1,.8,.9))
    elif n=='shelf':
        world('shelf'); X0=300
        for j,x in enumerate(SH_X): x.put(1.0,(X0+j*SP,.05,.12),0,arm=(.05,.05),blink=False,smile=[-.5,-.8,-.5,-.8][j],look=(.7*wob(t*3+j),0))
        TOM.put(t,(X0+4*SP,.05,.12),0,arm=(1.45+.15*wob(t*16),1.45-.15*wob(t*16)),talk=.8,tag=False,**fear); hh=.12*wob(t*13); N.put(t,(X0+5*SP,.05,.12),0,arm=(1.5+hh,1.5-hh),talk=.5+.3*wob(t*9),look=(-.2,0),tag=False,**{**fear,'brow':-.45})
        q=ss(0,.72,u); x=X0+mix(1.0,5.0*SP+.5,q); LS.data.energy=0; k2=ss(.74,1,u); look((x+k2*.9,mix(-5.2,-4.0,q),1.75),(x+.15+k2*.8,0,1.52),21,J,key=1.0,rim=.35,top=.8,amb=.55,ambc=(.8,.75,1))
    elif n in('eye','still'):
        world('room','palm'); PALM.location=(0,27.0,22.0); em(WIN,2.2); LS.location=(0,0,60); LS.rotation_euler=(.6,0,0); LS.data.energy=22000; e=n=='eye'
        G.put(t,(0,37 if e else 35.6,0),0,arm=(.6,.6),look=(-.1+.05*wob(t*3),-.55) if e else (.0,-.25),head=(.12,.06*wob(t*1.5)),brow=.0,by=.03,wide=1.0+(.12 if e else .2),talk=tk('g') if e else 0,smile=.8)
        if e: K.put(t,(-.2,26.4,22.0),pi+.25+.35*wob(t*2.3)*(u<.7),arm=(1.0+.15*wob(t*11),1.0-.15*wob(t*11)),lean=-.12,sit=0,tag=False,**fear); look(mv((-3.4,18.0,24.6),(-1.6,19.8,24.4),ss(0,1,u)),(0,32,25.4),24,J,key=.65,rim=.3,top=.2,amb=.5,ambc=(.9,.88,1))
        else: q=ss(0,.22,u); K.put(t if u<.2 else 1.0,(-.2,26.4,22.0),0,arm=(mix(1.0,.1,q),mix(1.0,.1,q)),look=(.6*wob(t*9)*(1-q),0),blink=False,brow=-.3,wide=1.3,by=.04,smile=-.05,tag=False); look(mv((-.2,23.0,23.6),(-.2,24.1,23.72),u),(-.15,27,23.85),23,J,key=.65,rim=.45,top=.2,amb=.45,ambc=(.9,.88,1))
    elif n in('back','look','look2'):
        world(*ST); siren(True); P0=(-1.45,-.9,0)
        fz(MAY,(-1.9,2.0,0),.1,1); fz(ZOE,(-.75,4.2,0),0,-1); fz(LIN,(.75,5.6,0),pi,1); fz(SH_X[0],(-2.2,7.2,0),0,.9); fz(SH_X[1],(1.9,8.3,0),pi,-.9)
        KW=dict(arm=(-.62,.62),leg=(.55,-.55),blink=False,brow=-.3,wide=1.25,smile=-.15,tag=False)
        if n=='back': z=6.5*(1-ss(0,.42,u)); zh=z if u<.62 else 8*ss(.62,1,u)**1.4; HN.at((P0[0],P0[1],zh),1-ss(.46,.58,u)); K.put(1.0,(*P0[:2],z),.12,**KW); papy((2.55,2.6,0),1,'wave'); look(mv((-.6,-6.2,1.5),(-.8,-5.4,1.5),u),(-.8,.2,2.0+.25*z),20,J,**RS)
        elif n=='look': K.put(1.0,P0,.12,**{**KW,'look':(1.0*ss(.45,.65,u)-.6*ss(.12,.3,u)*(1-ss(.45,.65,u)),0)}); PAP.put(t,(.35,2.8,0),.0,arm=(.2,.2),head=(0,.3*wob(t*2)),smile=1,look=(.7*wob(t*2),0),tag=False); look(mv((-1.30,-3.4,1.6),(-1.38,-2.2,1.66),u),(-1.35,-.9,1.62),24,J,**RS)
        else: K.put(1.0,P0,.12,**KW); papy((2.55,2.6,0),1,'wave'); HN.at((mix(-1.5,1.3,ss(0,1,u)),3.6,3.9),.2,0,1,t); look(mv((-1.6,-4.2,1.5),(.6,-4.4,1.5),ss(0,1,u)),mv((-1.2,2,2.0),(.6,2,2.1),ss(0,1,u)),20,J,**RS)
    if n!='reveal': SKY.location.z=0
