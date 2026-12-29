exec(open('../fg/audio.py').read().split('# hook')[0].replace('groove(4.6,31.7)',''))
import tl; T_=tl.T
S=dict(SH); nx={n:e for (n,_),e in zip(SH,CUTS[1:])}
def cheer(a,e,g):
    n=int((e-a)*sr); x=np.arange(n)/sr; y=hp(lp(rg.standard_normal(n),2200),500)*(.75+.25*np.sin(2*np.pi*3.1*x))*np.clip(x/.25,0,1)*np.clip((e-a-x)/.35,0,1); add(fx,y,a,g)
def arp(a,e,seq,st=.62,g=.085):
    for k,q in enumerate(np.arange(a,e,st)): add(mu,pl(hz(seq[k%len(seq)]),1.4,2.6),q,g)
def rise(a,e,g=.2,f0=120,f1=700):
    l=e-a; x=T(l); add(fx,np.sin(2*np.pi*np.cumsum(f0+f1*(x/l)**2)/sr)*(x/l)**1.5,a,g)
# hook: falling bar
add(fx,boom(2.4,34,1.6),0,1.0); add(fx,metal(1.2),0,.14); pad([32,38,44,50],0,S['arrive'],.13); rise(0,S['gasp'],.18)
add(fx,whoosh(.8),S['drop'],.55); add(fx,metal(1.4),S['drop'],.10); add(fx,boom(),S['gasp'],.9)
for q in np.arange(S['dash'],S['hold'],.13): add(fx,lp(rg.standard_normal(1400),1500)*np.exp(-np.arange(1400)/260),q,.38)
for q in np.arange(S['dash'],S['arrive'],b): add(fx,boom(.25,55,15),q,.5)
add(fx,boom(2.2,34,1.6),S['hold'],1.1); add(fx,metal(1.8),S['hold'],.26); 
for q in np.arange(S['hold']+.5,S['arrive'],.9): add(fx,lp(rg.standard_normal(int(.5*sr)),260)*np.sin(np.pi*np.linspace(0,1,int(.5*sr))),q,.9)
rise(S['holdf'],S['arrive'],.14)
for q in np.arange(S['arrive'],S['heave'],.10): add(fx,lp(rg.standard_normal(1400),1100)*np.exp(-np.arange(1400)/300),q,.38)
groove(S['arrive'],S['ask']-.1); pad([45,49,52,57],S['heave'],S['ask'],.14); cheer(S['heave'],S['ask']+.2,.22); add(fx,metal(1.2),S['ask']-.25,.18); add(fx,boom(),S['ask']-.25,.9)
# truth
add(fx,pop(300),S['ask']+.1,.2); pad([33,45,48,52],S['ask'],S['turn'],.13); arp(S['truth'],S['turn']-.2,[69,72,76,72,67,71,74,71]); add(fx,boom(2.2,36,1.8),S['arms'],.6)
pad([32,38,44],S['turn'],S['finger'],.15); add(fx,boom(2.6,32,1.4),S['turn']+.3,.8); add(fx,boom(2.4,32,1.4),S['bitter'],.9)
for q in np.arange(S['turn']+.6,S['finger'],.62): add(fx,boom(.3,50,14),q,.35)
# comedy
groove(S['finger'],S['embar']); add(fx,whoosh(.35),S['finger2']-.1,.4); add(fx,pop(1100),S['finger2']+.08,.4); add(fx,pop(1500),S['finger2']+.2,.35)
x=T(.9); add(fx,np.sin(2*np.pi*np.cumsum(260-120*(x/.9))/sr)*np.exp(-x*2),S['embar']+.1,.25)
for k,q in enumerate(np.arange(S['embar']+1,S['laugh'],.33)): add(fx,pop(500 if k%2 else 380),q,.12)
groove(S['laugh'],S['pick']); cheer(S['laugh'],S['pick'],.10)
# real record
pad([45,49,52,57],S['pick'],S['press'],.13); arp(S['pick'],S['press'],[57,61,64,69,73,69,64,61],.31,.09); add(fx,metal(.7),S['pick']+1.0,.08)
top=S['press']+.62*(nx['press']-S['press']); pad([41,48,53,57],S['press'],top,.13); rise(S['press'],top,.10); arp(S['press'],top,[65,69,72,77],.155,.07)
add(fx,boom(),top,1.0); groove(top,S['fin']-.1,1.1); pad([45,52,57,61,64],top,S['fin'],.12); cheer(top,S['fin']+.2,.26)
# finale
Fz=S['fin']; add(fx,boom(2.6,32,1.3),Fz+.45,1.1); add(fx,whoosh(.6),Fz+.3,.4)
x=T(.6); add(fx,np.sin(2*np.pi*np.cumsum(120+380*(x/.6)**1.5+30*np.sin(2*np.pi*14*x))/sr)*np.sin(np.pi*x/.6),Fz+.5,.28)
f2=T_[13]+D[13]*Q['fin2']
for q in(0,.12,.28,.45): add(fx,zap(),f2+q,.35)
groove(Fz+.95,DUR-.3,.9); pad([45,49,52,57],Fz+.95,DUR-.2,.09)
for q in np.arange(Fz+1.4,DUR-.3,.31): add(fx,pop(rg.uniform(500,900)),q,.045)
for c in CUTS[6:21]: add(fx,whoosh(.3),c-.16,.12)
m=mu*.55+fx*.8; m=np.tanh(m*.9)*np.clip((DUR-t)/.3,0,1)
w=wave.open('bed.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((m/abs(m).max()*.88*32767).astype('<i2').tobytes())
