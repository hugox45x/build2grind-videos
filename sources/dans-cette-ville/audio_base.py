import numpy as np,wave
from tl import *
sr=48000;N=int(sr*DUR);t=np.arange(N)/sr;rg=np.random.default_rng(3);mu=np.zeros(N);fx=np.zeros(N)
def lp(x,fc): X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/sr);return np.fft.irfft(X/(1+(f/fc)**4)**.5,len(x))
def hp(x,fc): return x-lp(x,fc)
def add(o,x,at,g=1):
    i=int(at*sr);n=min(len(x),N-i);o[i:i+n]+=g*x[:n]
T=lambda l:np.arange(int(l*sr))/sr
kick=(lambda x:np.sin(2*np.pi*(48*x+7*(1-np.exp(-x*32))))*np.exp(-x*9))(T(.4))
clap=(lambda x:hp(lp(rg.standard_normal(len(x)),6000),900)*np.exp(-x*26))(T(.2)); hat=(lambda x:hp(rg.standard_normal(len(x)),7000)*np.exp(-x*75))(T(.07))
def pl(f,l=.28,d=11): x=T(l); return (np.sin(2*np.pi*f*x)+.4*np.sin(4*np.pi*f*x)*np.exp(-x*15)+.15*np.sin(6*np.pi*f*x))*np.exp(-x*d)*np.minimum(1,x/.004)
def bass(f,l=.3): x=T(l); return np.tanh(1.8*np.sin(2*np.pi*f*x))*np.exp(-x*5)*np.minimum(1,x/.005)
b=60/112; R=[45,41,48,43]; hz=lambda m:440*2**((m-69)/12)
def groove(a,e,g=1,mel=True):
    k=0
    while a+k*b/2<e:
        q=a+k*b/2; r=R[(k//8)%4]
        if k%4==0: add(mu,kick,q,.75*g)
        if k%4==2: add(mu,clap,q,.35*g)
        add(mu,hat,q,.12*g*(1+k%2)); 
        if k%8 in(0,3,6): add(mu,bass(hz(r)),q,.30*g)
        if mel and k%8 in(0,2,3,5,6): add(mu,pl(hz(r+24+[0,0,7,12,0,10,7,3][k%8])),q,.17*g)
        k+=1
groove(4.6,31.7)
def pad(ms,a,e,g):
    y=sum(np.sin(2*np.pi*hz(m)*d*t+p) for m in ms for d,p in((1,0),(1.004,1),(.996,2)))/len(ms); mu[:]+=y*g*np.clip((t-a)/.6,0,1)*np.clip((e-t)/.6,0,1)
def boom(l=1.8,f=42,k=2.4): x=T(l);return np.sin(2*np.pi*(f*x+5*(1-np.exp(-x*14))))*np.exp(-x*k)
def whoosh(l=.4): x=T(l)/l;return hp(lp(rg.standard_normal(len(x)),3000),400)*np.sin(np.pi*x)**2
def metal(l=.9): x=T(l);return sum(np.sin(2*np.pi*f*x)*np.exp(-x*d) for f,d in((523,7),(1177,9),(1760,12),(2630,17)))
def knock(): x=T(.22);return (np.sin(2*np.pi*(95*x+3*(1-np.exp(-x*60))))*np.exp(-x*24)+.4*lp(rg.standard_normal(len(x)),900)*np.exp(-x*50))
def zap(l=.12): x=T(l);return hp(np.sign(np.sin(2*np.pi*100*x))*.5+rg.standard_normal(len(x))*.5,900)*np.exp(-x*14)
def pop(f=420): x=T(.12);return np.sin(2*np.pi*(f*x+f*1.8*x*x))*np.exp(-x*30)
# hook
add(fx,boom(),.0,.8); add(fx,metal(),.05,.10); pad([33,45,52,57],0,4.7,.10)
for q in np.arange(.0,4.3,b): add(mu,kick,q,.35)
# record scratch
x=T(.35); add(fx,hp(lp(rg.standard_normal(len(x)),4000),500)*(.5+.5*np.sin(2*np.pi*(9*x-14*x*x)*3)),4.42,.45)
for c in CUTS[3:14]: add(fx,whoosh(.3),c-.16,.16)
add(fx,pop(),8.2,.35); add(fx,metal(.7),12.3,.06); add(fx,pop(300),15.4,.3); add(fx,boom(1.2,50,4),16.45,.6)
for q in(19.0,20.2): add(fx,metal(.5),q,.05)
for q in(20.9,21.6): add(fx,pop(600),q,.2)
add(fx,boom(1,46,4),29.38,.55)
# crowd laugh: synthetic voiced bursts
for v in range(9):
    f0=rg.uniform(150,330); q=31.0+rg.random()*.4; e=34.9
    while q<e:
        x=T(.13); f=f0*(1+.12*np.exp(-x*14)); s=np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))*.5; s=lp(hp(s,500),1700)*np.sin(np.pi*x/.13)
        add(fx,s,q,.055*np.clip((e-q)/1.2,.1,1)); q+=.19+rg.random()*.05+(rg.random()<.12)*.4
# night
pad([33,40,45,48],35.0,45.3,.13); pad([32,39,44,47],45.2,53,.15)
for q in np.arange(35.4,43.4,b*2): add(mu,pl(hz(69+[0,3,7,2][int(q*2)%4]),1.0,3.5),q,.06)
for q in np.arange(38.7,43.3,.8): add(fx,boom(.3,50,14),q,.30); add(fx,boom(.3,46,14),q+.2,.2)
x=T(1.9); add(fx,np.sin(2*np.pi*np.cumsum(140+500*(x/1.9)**2)/sr)*(x/1.9)**2,41.7,.09)
add(fx,whoosh(.5),43.5,.5); add(fx,metal(1.3),43.6,.12); add(fx,boom(),43.6,.7); add(fx,boom(2.4,36,1.6),45.35,.9); add(fx,pop(200),46.9,.3)
add(fx,pop(900),49.6,.18); add(fx,pop(1200),49.72,.18)
for q in(52.1,52.25,52.35): add(fx,zap(),q,.30)
add(fx,knock(),52.35,.6); x=T(1.0); add(fx,(np.sin(2*np.pi*hz(56)*x)+np.sin(2*np.pi*hz(62)*x)+np.sin(2*np.pi*hz(68)*x))*np.exp(-x*2.5),53.45,.10); add(fx,boom(),53.45,.7)
pad([33,39,45,51],53.4,70.2,.13)
for q in np.arange(54.5,65.8,1.0): add(fx,boom(.3,50,14),q,.36); add(fx,boom(.3,46,14),q+.22,.25)
add(fx,boom(2.6,34,1.5),61.0,.8)
for q in(64.25,64.5,66.1,66.36,66.62): add(fx,knock(),q,1.0)
for q in(64.2,64.35): add(fx,zap(.08),q,.12)
x=T(.7); add(fx,(np.sin(2*np.pi*hz(69)*x)+np.sin(2*np.pi*hz(75)*x)+np.sin(2*np.pi*hz(80)*x))*np.exp(-x*3),66.75,.10)
for q in(69.0,69.2,69.4,69.65,69.85): add(fx,metal(.12),q,.06)
add(fx,boom(2.8,32,1.3),70.15,1.0)
for q in(70.5,70.62,70.78,70.95): add(fx,zap(),q,.35)
x=T(.6); add(fx,np.sin(2*np.pi*np.cumsum(120+380*(x/.6)**1.5+30*np.sin(2*np.pi*14*x))/sr)*np.sin(np.pi*x/.6),70.9,.28)
for q in np.arange(71.6,76.2,.31): add(fx,pop(rg.uniform(500,900)),q,.05)
groove(71.45,DUR-.25,.95)
m=mu*.55+fx*.8; m=np.tanh(m*.9)*np.clip((DUR-t)/.3,0,1)
w=wave.open('bed.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((m/abs(m).max()*.88*32767).astype('<i2').tobytes())
