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

def siren(a,e,g=.12,wind=.0,far=False):   # hand-cranked town siren
    n=int((e-a)*sr); x=np.arange(n)/sr; L=n/sr; f=300+150*np.clip(x/.9,0,1)+28*np.sin(2*np.pi*.42*x); 
    if wind: f=f*np.clip((L-x)/wind,.35,1)
    ph=2*np.pi*np.cumsum(f)/sr; y=np.tanh(1.4*np.sin(ph))+.5*np.tanh(1.4*np.sin(ph*1.335+1)); y=lp(y,900 if far else 2200); add(mu,y*env(n,.12,max(.15,wind*.8)),a,g)
def arm(a,l=.9,g=.6): x=T(l); add(fx,lp(rg.standard_normal(len(x)),350)*np.sin(np.pi*x/l)**2,a,g*2.2); add(fx,np.sin(2*np.pi*np.cumsum(70-25*x/l)/sr)*np.sin(np.pi*x/l),a,g*.5)
def slam(a,g=1.2): add(fx,boom(1.8,40,2.6),a,g); add(fx,lp(rg.standard_normal(int(.35*sr)),700)*np.exp(-T(.35)*14)[:int(.35*sr)],a,g*1.3); add(fx,knock(),a,g); add(fx,whoosh(.35),a-.22,g*.7)
def box_(a,e,g=.10):   # music box: innocent melody that belongs to the bedroom
    N_=[76,79,84,83,79,76,74,76,72,76,79,81,79,76,74,71]
    for k,q in enumerate(np.arange(a,e-.1,.30)): add(mu,pl(hz(N_[k%16]),1.3,3.2)+.35*pl(hz(N_[k%16]+12),1.3,7),q,g)
def crowdn(a,e,g=.05):
    for q in np.arange(a,e,.21): add(fx,knock(),q+rg.random()*.08,g*(1+rg.random()))
R_=S['resume']+.16*(nx['resume']-S['resume']); S0=S['siren']+.45
# 1 - hook : siren from frame 0, frozen street
stab(0,.2); add(fx,boom(2.2,36,1.8),0,1.0); siren(0,S['tom']-.05,.13); siren(S['tom'],R_+.9,.07,1.0,True); drone(0,R_,36.7,.16)
arm(.2); arm(1.7); arm(3.1); heart(S['tom'],B0-.3,.5,.7); rise(S['tom']+.3,B0-.25,.26)
x=T(.30); add(fx,hp(lp(rg.standard_normal(len(x)),5200),700)*np.exp(-((x-.10)/.05)**2),B0-.42,1.1); add(fx,pop(330),B0-.36,.3)     # sneeze
slam(B0,1.4); stab(B0,.2); add(fx,whoosh(.9),B0+.45,.9); rise(B0+.5,B0+2.2,.14,200,700); add(fx,boom(2,38,2),S['up'],.7)
q=S['up']+.80*(nx['up']-S['up']); add(fx,knock(),q,1.1); add(fx,knock(),q+.14,.5); x=T(1.1); add(fx,np.sin(2*np.pi*np.cumsum(1500-900*x/1.1)/sr)*(x/1.1)*.5,q-1.1,.12)
# 2 - everybody walks again : too cheerful
crowdn(R_+.25,S['nina'],.10); box_(R_+.3,S['nina']-.1,.10); drone(R_+.5,S0,34.6,.10); heart(S['nina'],S0-.2,.7,.38); crowdn(S['nina'],S['siren'],.04)
# 3 - second siren
stab(S0,.16); add(fx,boom(),S0,1.0); siren(S0,S['scream'],.12); siren(S['scream'],S['rise1'],.06,.9,True); drone(S0,S['push'],38.9,.17); arm(S['mid']+.3); arm(S['milo']+.2,1.4)
for k in range(5): add(fx,knock(),S['ball']+.15+k*.40*(.86**k)*1.0,.75*.8**k); add(fx,pop(190),S['ball']+.15+k*.40*(.86**k),.3)
heart(S['ball']+.8,S['milo'],.42,.6); 
for q in np.arange(S['milo'],S['scream'],.16): add(fx,pop(260),q,.18)
rise(S['milo'],S['scream'],.24); add(fx,boom(),S['scream'],1.0); stab(S['scream'],.18)
for q in np.arange(S['push'],B1-.55,.14): add(fx,knock(),q,.5)
add(fx,whoosh(.35),B1-.60,.9); rise(S['push'],B1-.05,.25); slam(B1,1.6); stab(B1,.24); add(fx,whoosh(.9),B1+.5,.9); drone(B1+.2,S['run'],34.6,.2)
# 4 - chase and jump
beat(S['run'],S['rise1'],1.05); 
for q in np.arange(S['run'],S['jump']+.5,.15): add(fx,lp(rg.standard_normal(1400),1500)*np.exp(-np.arange(1400)/260),q,.4)
j=S['jump']+.55*(nx['jump']-S['jump']); add(fx,whoosh(.45),j-.45,.9); add(fx,knock(),j,1.2); add(fx,boom(1.2,50,4),j,.9); stab(j,.12)
n=int((S['reveal']-S['rise1'])*sr); add(fx,lp(hp(rg.standard_normal(n),200),1200)*env(n,.3,.4)*(1+.3*np.sin(np.arange(n)/sr*6)),S['rise1'],.42); beat(S['rise1'],S['sky'],.8); pad([45,52,57,60,64],S['rise1'],S['sky2']+.5,.2); rise(S['rise2'],S['sky'],.16)
add(fx,knock(),S['sky']+.75*(nx['sky']-S['sky']),.8); 
for q in(.35,.55,.95): add(fx,hp(lp(rg.standard_normal(int(.16*sr)),2600),500)*np.exp(-T(.16)*16)[:int(.16*sr)],S['sky2']+q,.7)
rise(S['sky2']+.6,S['reveal'],.24,90,500)
# 5 - bedroom : music box, slow and wrong
add(fx,boom(3,30,1.1),S['reveal'],1.4); stab(S['reveal'],.16); box_(S['reveal']+.35,S['still'],.13); pad([33,40,45,48,51],S['reveal'],S['back'],.2); x=T(2.2); add(fx,lp(rg.standard_normal(len(x)),160)*np.sin(np.pi*x/2.2)**2,S['reveal']+.4,2.2)
for k in range(9): add(fx,knock(),S['shelf']+1.4+k*.23+.03*(k%3),.35)
add(fx,boom(2.6,32,1.3),S['shelf']+.78*(nx['shelf']-S['shelf']),1.1); stab(S['shelf']+.78*(nx['shelf']-S['shelf']),.10)
add(fx,boom(2.4,30,1.4),S['eye'],1.0); heart(S['eye']+.3,S['still']+.4,.45,.7); heart(S['still']+.6,S['back'],.95,.55); add(fx,lp(rg.standard_normal(int(1.6*sr)),260)*np.sin(np.pi*T(1.6)[:int(1.6*sr)]/1.6)**2,S['still']+.3,1.6)
# 6 - back in the street, somebody moves
arm(S['back'],1.4,.9); add(fx,knock(),S['back']+.42*(nx['back']-S['back']),.8); arm(S['back']+.62*(nx['back']-S['back']),1.2,.8); siren(S['back'],S['end'],.05,0,True); drone(S['look'],DUR,34.6,.2); heart(S['look'],S['end'],.6,.65); stab(S['look2'],.10); add(fx,boom(2.4,34,1.5),S['look2'],.9); arm(S['look2']+.3,1.5)
add(fx,boom(2.6,30,1.2),S['end'],1.1); siren(S['end'],DUR,.12); rise(DUR-1.6,DUR-.03,.2)
for c in CUTS[1:-1]: add(fx,whoosh(.25),c-.13,.08)
m=mu*.6+fx*.75; m=np.tanh(m*.85)*np.clip((DUR-t)/.05,0,1)
w=wave.open('bed.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((m/abs(m).max()*.88*32767).astype('<i2').tobytes())
