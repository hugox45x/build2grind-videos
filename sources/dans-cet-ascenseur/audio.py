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

def arm(a,l=.9,g=.6): x=T(l); add(fx,lp(rg.standard_normal(len(x)),350)*np.sin(np.pi*x/l)**2,a,g*2.2); add(fx,np.sin(2*np.pi*np.cumsum(70-25*x/l)/sr)*np.sin(np.pi*x/l),a,g*.5)
def slam(a,g=1.2): add(fx,boom(1.8,40,2.6),a,g); add(fx,lp(rg.standard_normal(int(.35*sr)),700)*np.exp(-T(.35)*14)[:int(.35*sr)],a,g*1.3); add(fx,knock(),a,g); add(fx,whoosh(.35),a-.22,g*.7)
def box_(a,e,g=.10):   # music box: innocent melody that belongs to the bedroom
    N_=[76,79,84,83,79,76,74,76,72,76,79,81,79,76,74,71]
    for k,q in enumerate(np.arange(a,e-.1,.30)): add(mu,pl(hz(N_[k%16]),1.3,3.2)+.35*pl(hz(N_[k%16]+12),1.3,7),q,g)
def crowdn(a,e,g=.05):
    for q in np.arange(a,e,.21): add(fx,knock(),q+rg.random()*.08,g*(1+rg.random()))

def ding(q,g=.22,f=1): add(fx,pl(1046*f,1.6,2.6),q,g); add(fx,pl(784*f,1.8,2.2),q+.28,g*.9)
def door(q,l=.8,g=.5): x=T(l); add(fx,lp(hp(rg.standard_normal(len(x)),300),1600)*np.sin(np.pi*x/l)**.7,q,g); add(fx,knock(),q+l,.5); add(fx,metal(.3),q+l,.05)
def muz(a,e,g=.07):   # cheesy lift music
    N_=[72,76,79,83,81,79,76,74,71,74,77,81,79,77,74,71]
    for k,q in enumerate(np.arange(a,e-.15,.24)): add(mu,pl(hz(N_[k%16]),.5,6),q,g); (k%4==0) and add(mu,bass(hz([48,45,50,43][(k//4)%4]),.5),q,g*1.6); (k%2) and add(mu,hat,q,g*.6)
def chew(q,g=1): add(fx,knock(),q,1.3*g); add(fx,boom(.8,55,7),q,g); [add(fx,pl(rg.uniform(500,1300),.12,34),q+rg.random()*.06,.12*g) for _ in range(6)]
def hum(a,e,g=.10): n=int((e-a)*sr); x=np.arange(n)/sr; add(fx,(np.sin(2*np.pi*58*x)+.5*np.sin(2*np.pi*116.5*x)+.25*np.sin(2*np.pi*233*x))*env(n,.2,.2),a,g); add(fx,lp(rg.standard_normal(n),180)*env(n,.2,.2),a,g*4)
def creak(q,l=.7,g=.25): x=T(l); f=320+170*np.sin(2*np.pi*2.1*x)+90*x/l; add(fx,lp(np.sign(np.sin(2*np.pi*np.cumsum(f)/sr)),1500)*np.sin(np.pi*x/l)*(.6+.4*np.sin(2*np.pi*31*x)),q,g)
def waves(a,e,g=.5): n=int((e-a)*sr); x=np.arange(n)/sr; add(fx,lp(rg.standard_normal(n),900)*env(n,.1,.15)*(.55+.45*np.sin(2*np.pi*.35*x-1)),a,g)
E=S['end']
# floor 1 : beach
ding(.02,.2); door(.0,.7,.5); add(fx,boom(1.6,40,2.5),0,.8); muz(.05,B0-.35,.085); waves(.1,S['four']+1.2,.55)
for q in np.arange(S['run'],B0-.25,.2): add(fx,lp(rg.standard_normal(1800),1200)*np.exp(-np.arange(1800)/330),q,.5)
rise(S['run']+.4,B0-.12,.24,90,900); slam(B0-.12,1.3); add(fx,lp(rg.standard_normal(int(.9*sr)),2200)*np.exp(-T(.9)*5),B0-.1,1.1); stab(B0-.1,.24); chew(B0+.26,1.5); slam(B0+.28,.8); add(fx,whoosh(.8),B0+.75,.9); add(fx,boom(1.6,34,2.4),B0+1.25,.8)
drone(B0+.3,S['gold'],36.7,.17); heart(S['four'],S['nobody'],.5,.7); door(S['four']+.55*(nx['four']-S['four']),.6,.5); stab(S['nobody'],.10); hum(S['nobody'],S['gold']+.2,.10)
# floor 2 : gold
ding(S['gold'],.24); door(S['gold']+.05,.8,.5); muz(S['gold']+.5,B1-.7,.06)
for q in np.arange(S['gold']+.4,B1-.5,.13): add(fx,pl(rg.uniform(2200,4200),.22,18),q+rg.random()*.08,.035)
for q in np.arange(S['maya'],S['maya']+.6*(nx['maya']-S['maya']),.27): add(fx,knock(),q,.4); add(fx,metal(.15),q,.03)
add(fx,metal(.8),B1-.75,.12); rise(B1-1.1,B1-.03,.22); creak(B1-.42,.36,.2); slam(B1,1.4); stab(B1,.22); creak(B1,.35,.3); add(fx,whoosh(.4),B1+.1,1.0); chew(B1+.60,1.6); slam(B1+.60,1.0); [chew(B1+.95+.24*k,.55) for k in range(2)]
# mirror
hum(S['mir1'],S['room'],.13); drone(S['mir1'],S['room'],34.6,.19); heart(S['mir1'],S['mir2'],.7,.55); [add(fx,zap(),q,.22) for q in S['mir2']+np.array([.05,.35,.9,1.5])]
q=S['mir2']+.42*(nx['mir2']-S['mir2']); add(fx,boom(2.6,32,1.3),q,1.2); stab(q,.16); x=T(1.8); add(fx,np.sin(2*np.pi*2350*x+3*np.sin(2*np.pi*5*x))*np.sin(np.pi*x/1.8)**2,q,.03)
# floor 3 : home
ding(S['room'],.22); door(S['room']+.05,.7,.5); box_(S['room']+.6,S['mum']+.55*(nx['mum']-S['mum']),.10); pad([48,55,60,64],S['room'],S['mum']+.5,.12)
q=S['mum']+.55*(nx['mum']-S['mum']); [add(fx,zap(),q+d,.25) for d in(0,.18,.3)]; drone(q,S['drop'],35.6,.2); heart(q,S['scream'],.45,.7); creak(S['step']+.5,.6,.10); stab(S['scream'],.22); add(fx,boom(),S['scream'],1.1)
q=S['evil']; stab(q+.2,.2); rise(q+.2,S['grab']+.1,.28,80,900); creak(q+.45,.9,.28); [add(fx,knock(),q+.5+.09*k,.5) for k in range(9)]; slam(S['grab']+.16,1.2); add(fx,whoosh(.8),S['grab']+.45,1.0); beat(S['evil']+.2,S['drop'],.8); door(nx['grab']-.75,.55,.8)
# the fall
q=S['drop']+.42*(nx['drop']-S['drop']); hum(S['drop'],q,.12); slam(q,1.3); x=T(.9); add(fx,np.sin(2*np.pi*np.cumsum(1900*np.exp(-x*3)+200)/sr)*np.exp(-x*4),q,.3); add(fx,metal(1.2),q,.3)
n=int((S['dark']-q)*sr); x=np.arange(n)/sr; L_=n/sr; add(fx,lp(hp(rg.standard_normal(n),180),1500)*env(n,.3,.02)*(.5+.6*x/L_),q,.75); add(fx,np.sin(2*np.pi*np.cumsum(620-430*x/L_+12*np.sin(2*np.pi*6*x))/sr)*env(n,.3,.02),q,.08)
for d in np.arange(q+.3,S['dark']-.1,.17): add(fx,metal(.18),d,.10*rg.random()+.03); add(fx,knock(),d,.35*rg.random())
beat(S['shaft'],S['dark']-.1,1.0,165); slam(S['dark'],1.8); add(fx,metal(1.8),S['dark'],.25)
# silence, then the twin lift
x=T(1.5); add(fx,lp(rg.standard_normal(len(x)),200)*np.exp(-x*2),S['dark']+.1,1.0); [creak(S['dark']+d,.5,.08) for d in(.5,1.2)]; heart(S['dark']+.5,S['open'],.9,.45)
ding(S['open'],.16,.5); door(S['open']+.05,1.1,.45); drone(S['open'],DUR,33.5,.21); q=S['same']+.45; add(fx,boom(2.8,31,1.2),q,1.2); stab(q,.15); hum(S['same'],E,.08); muz(S['same2'],S['dbl'],.022)
add(fx,boom(2.2,33,1.6),S['dbl'],1.0); [creak(S['dbl']+d,.4,.06) for d in(.1,)]; heart(S['dbl']+.6,S['smile'],.55,.6); rise(S['hand'],S['smile']+.35*(nx['smile']-S['smile']),.2)
q=S['smile']+.35*(nx['smile']-S['smile']); add(fx,boom(2.4,34,1.6),q,1.4); stab(q,.24); [add(fx,zap(),q+d,.25) for d in(.1,.4,.7)]
heart(E,DUR-.2,.42,.75); add(fx,boom(2.4,30,1.3),E,1.0); rise(DUR-1.7,DUR-.03,.26)
for c in CUTS[1:-1]: add(fx,whoosh(.25),c-.13,.08)
m=mu*.6+fx*.75; m=np.tanh(m*.85)*np.clip((DUR-t)/.05,0,1)
w=wave.open('bed.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((m/abs(m).max()*.88*32767).astype('<i2').tobytes())
