exec(open('audio_base.py').read().split('# hook')[0].replace('groove(4.6,31.7)',''))
import tl; T_=tl.T; S=dict(SH); nx={n:e for (n,_),e in zip(SH,CUTS[1:])}
def env(n,a=.05,r=.2): x=np.arange(n)/sr; L=n/sr; return np.clip(x/a,0,1)*np.clip((L-x)/r,0,1)
def drone(a,e,f=41.2,g=.16):
    n=int((e-a)*sr); x=np.arange(n)/sr; add(mu,(np.sin(2*np.pi*f*x)+.6*np.sin(2*np.pi*f*1.498*x+1)+.35*np.tanh(2*np.sin(2*np.pi*f*2.01*x)))*env(n,.3,.4)*(.8+.2*np.sin(2*np.pi*.7*x)),a,g)
def rail(a,e,g=.16,sp=.52):
    n=int((e-a)*sr); add(fx,lp(rg.standard_normal(n),220)*env(n,.1,.15),a,g*5)
    for q in np.arange(a,e-.2,sp):
        for d in(0,.11): add(fx,lp(rg.standard_normal(int(.09*sr)),900)*np.exp(-T(.09)*55)[:int(.09*sr)],q+d,g*3.6)
def heart(a,e,st=.62,g=.5):
    for q in np.arange(a,e,st): add(fx,boom(.3,52,14),q,g); add(fx,boom(.3,46,14),q+.18,g*.7)
def rise(a,e,g=.2,f0=120,f1=900):
    l=e-a; x=T(l); add(fx,np.sin(2*np.pi*np.cumsum(f0+f1*(x/l)**2)/sr)*(x/l)**1.6,a,g); add(fx,hp(rg.standard_normal(len(x)),2500)*(x/l)**2,a,g*.5)
def shatter(a,g=1):
    add(fx,boom(1.6,44,3),a,1.1*g); add(fx,whoosh(.5),a,.5*g)
    for k in range(26): add(fx,pl(rg.uniform(900,3400),.16,32),a+rg.exponential(.16),.13*g)
    x=T(.5); add(fx,np.sin(2*np.pi*np.cumsum(1500*np.exp(-x*7)+90)/sr)*np.exp(-x*7),a,.45*g)
def beat(a,e,g=1,bpm=150):
    st=60/bpm/2; ro=[40,40,43,38]
    for k,q in enumerate(np.arange(a,e-.05,st)):
        if k%4==0: add(mu,kick,q,.95*g)
        if k%8==4: add(mu,clap,q,.5*g)
        add(mu,hat,q,.13*g*(1+k%2)); add(mu,bass(hz(ro[(k//16)%4]),st*1.3),q,.34*g)
        if k%2==0: add(mu,pl(hz(ro[(k//16)%4]+[24,27,31,27,36,31,27,24][(k//2)%8]),.22,14),q,.16*g)
def stab(q,g=.2):
    for m in(40,46,52,58): x=T(1.0); add(mu,np.tanh(2*np.sin(2*np.pi*hz(m)*x))*np.exp(-x*3.2),q,g)
tb=dict(SH); c2=(S['chase2']+nx['chase2'])/2; END_=S['end']
# hook
stab(0,.22); add(fx,boom(2,38,2),0,1.0); drone(0,S['chase']); rail(0,S['roof']); rise(max(0,B0-1.3),B0,.24); shatter(B0,1.25); stab(B0,.16)
for q in(N11-.16,N11-.06,N11): add(fx,zap(),q,.35)
add(fx,metal(1.0),N11,.14); add(fx,boom(),N11,.8); heart(S['count'],S['nina']); add(fx,whoosh(.3),S['leo']+.62*(nx['leo']-S['leo']),.5); stab(S['leo']+.7*(nx['leo']-S['leo']),.08)
for q in(S['nina']+.62*(nx['nina']-S['nina'])+np.array([0,.2,.5,.7])): add(fx,zap(),q,.25)
# tunnel dark
add(fx,boom(2.6,32,1.3),S['dark']+.4,1.1); n=int((nx['dark2']-S['dark'])*sr); add(fx,lp(rg.standard_normal(n),420)*env(n,.4,.05),S['dark'],1.0); heart(S['dark2'],S['four'],.5,.7); rise(S['dark2'],S['four'],.16)
add(fx,zap(),S['four'],.4); add(fx,boom(),S['four'],.9); [add(fx,pl(rg.uniform(900,2600),.16,32),S['four']+.1+k*.09,.08) for k in range(14)]
# controller
for q in np.arange(S['ctrl'],nx['ctrl'],.6): add(fx,boom(.5,58,8),q,.9); add(fx,metal(.3),q,.05)
stab(S['ctrl'],.12); drone(S['ctrl'],S['cours'],34.6,.18); heart(S['ctrl2'],S['steps']); q0=S['steps']; L_=nx['steps']-q0
for j in range(6): add(fx,boom(.6,62,7),q0+L_*(.10+.14*j),1.0); add(fx,metal(.5),q0+L_*(.12+.14*j),.12); add(fx,whoosh(.2),q0+L_*(.09+.14*j),.4)
# chase
stab(S['cours'],.22); add(fx,boom(),S['cours'],1.0); beat(S['chase'],S['trap'],1.05)
for q in np.arange(S['chase'],S['trap'],.18): add(fx,lp(rg.standard_normal(1400),1500)*np.exp(-np.arange(1400)/260),q,.3)
for q in np.arange(S['chase']+.3,S['trap'],.36): add(fx,whoosh(.18),q,.22); add(fx,pop(170),q+.05,.4)
shatter(c2,1.0); drone(S['trap'],S['roof'],36.7,.2); rise(S['trap'],S['roof'],.18)
n=int((S['loco']-S['roof'])*sr); wd=lp(hp(rg.standard_normal(n),250),1300)*env(n,.1,.05)*(1+.3*np.sin(np.arange(n)/sr*9)); add(fx,wd,S['roof'],.42); beat(S['roof'],S['loco'],1.1)
x=T(1.5); horn=(np.tanh(1.5*np.sin(2*np.pi*233*x))+np.tanh(1.5*np.sin(2*np.pi*277*x)))*env(len(x),.04,.3); add(fx,horn,S['tunnel'],.12); rise(S['tunnel'],nx['tunnel']-.1,.3,90,1100); add(fx,boom(2.4,34,1.6),nx['tunnel']-.15,1.3)
# cab
rail(S['loco'],S['white'],.12,.45); drone(S['loco'],BS,38.9,.18); add(fx,boom(.5,60,7),S['loco']+.24*(nx['loco']-S['loco']),.9); add(fx,boom(.5,60,7),S['loco']+.36*(nx['loco']-S['loco']),.8); stab(S['empty'],.12)
for q in np.arange(S['empty'],BS,.698): add(fx,pl(1250,.10,20),q,.10)
heart(S['chair'],BS,.55,.65); 
for k,q in enumerate(np.arange(S['plead'],BS-.3,.5)): add(mu,pl(hz([64,67,71,67][k%4]),1.2,3),q,.10)
rise(S['sit'],BS+.1,.28); shatter(BS+.12,1.35); x=T(2.2); add(fx,np.sin(2*np.pi*3100*x)*np.exp(-x*1.5)*np.minimum(1,x/.05),BS+.35,.06)
# platform: calm, then the twist
pad([45,52,57,61,64],S['quai'],S['truth'],.16)
for k,q in enumerate(np.arange(S['quai']+.2,S['truth']-.2,.42)): add(mu,pl(hz([69,73,76,81,76,73][k%6]),1.4,2.6),q,.09)
[add(fx,pop(600+100*k),S['crowd']+.1*k,.08) for k in range(5)]
add(fx,boom(2.8,32,1.3),S['truth'],1.2); stab(S['truth'],.14); drone(S['truth'],DUR,34.6,.22); heart(S['truth'],END_,.55,.7); 
for q in np.arange(S['window']+.1,nx['window']-.2,.39): add(fx,lp(rg.standard_normal(int(.12*sr)),500)*np.exp(-T(.12)*30)[:int(.12*sr)],q,1.4)
rail(S['window']+1.2,END_,.14,.5); add(fx,boom(2.6,30,1.2),END_,1.2); add(fx,metal(1.6),END_,.14); rail(END_,DUR,.12); heart(END_+.4,DUR-.3,.6,.6); rise(DUR-1.5,DUR-.05,.2)
for c in CUTS[1:-1]: add(fx,whoosh(.25),c-.13,.09)
m=mu*.6+fx*.75; m=np.tanh(m*.85)*np.clip((DUR-t)/.06,0,1)
w=wave.open('bed.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((m/abs(m).max()*.88*32767).astype('<i2').tobytes())
