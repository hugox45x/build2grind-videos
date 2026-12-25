import numpy as np,wave
sr=48000;D=10.4;N=int(sr*D);t=np.arange(N)/sr;rg=np.random.default_rng(1);o=np.zeros(N)
def lp(x,fc):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/sr);return np.fft.irfft(X/(1+(f/fc)**4)**.5,len(x))
def hp(x,fc): return x-lp(x,fc)
def add(x,at,g=1):
    i=int(at*sr);n=min(len(x),N-i);o[i:i+n]+=g*x[:n]
def env(a,b,fi,fo): return np.clip((t-a)/fi,0,1)*np.clip((b-t)/fo,0,1)
no=rg.standard_normal(N)
wind=lp(hp(no,250),900)*(.6+.4*np.sin(2*np.pi*.23*t)); o+=wind*.10*env(0,7.6,.3,.4)
def pad(fs,a,b,g):
    global o
    x=sum(np.sin(2*np.pi*f*d*t+p) for f in fs for d,p in((1,0),(1.004,1),(.997,2),(2,.5))); o+=x*g*env(a,b,.5,.6)/len(fs)
pad([110,164.8,220,261.6],0,3.1,.035); pad([87.3,130.8,174.6,261.6],2.7,5.8,.035); pad([73.4,110,146.8,220],5.3,7.7,.045); pad([36.7,55,58.3],7.3,10.9,.07)
def boom(l=1.6,f=48,k=3):
    x=np.arange(int(l*sr))/sr;return np.sin(2*np.pi*(f*x+18*(1-np.exp(-x*14))/14*3))*np.exp(-x*k)
def whoosh(l=.45):
    n=int(l*sr);x=np.linspace(0,1,n);return hp(lp(rg.standard_normal(n),2600),300)*np.sin(np.pi*x)**2
for c in(2.84,5.48): add(whoosh(),c-.25,.35)
# strain riser + rumble
u=np.clip((t-5.5)/1.92,0,1)*(t<7.42); o+=lp(rg.standard_normal(N),120)*u**1.5*1.6
ph=2*np.pi*np.cumsum(90+260*u**2)/sr; o+=np.sin(ph)*u**2*.10
for i in range(26): 
    n=int(.05*sr);x=np.arange(n)/sr; add(hp(rg.standard_normal(n),700)*np.exp(-x*110),6.2+rg.random()*1.2,.22*rg.random()+.05)
x=np.arange(int(.9*sr))/sr; add(sum(np.sin(2*np.pi*f*x)*np.exp(-x*d) for f,d in((410,7),(873,9),(1312,12),(2210,16))),6.42,.07) # metal
add(boom(2.6,40,1.7),7.42,.95)
for h in(7.75,8.0,8.75,9.0,9.75,10.0): add(boom(.35,52,13),h,.5)
n=int(.6*sr);xx=np.arange(n)/sr; add(lp(rg.standard_normal(n),700)*np.sin(np.pi*xx/.6),8.45,.45) # lids
add(boom(1.4,34,2.5),8.6,.6)
o=np.tanh(o*.9)*env(0,10.4,.02,.25)
w=wave.open('bed.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((o/max(1e-9,abs(o).max())*.85*32767).astype('<i2').tobytes())
