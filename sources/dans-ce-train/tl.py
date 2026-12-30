FPS=24
D=[3.6,4.4,2.4,4.3,6.6,3,5.8,1,5,4,2,5,5.2,2,1.6,5.6,3,3.2,2.6,2.6]
C_='kkkfkckfkkfkkfkkkkkk'
G=[.05,.55,.25,.15,.3,.7,.35,.25,.25,.75,1.1,1.6,.35,.35,.4,1.4,.4,.5,.6,1.2]
import os,subprocess
_h=os.path.dirname(os.path.abspath(__file__))
for i in range(len(D)):
    f=f'{_h}/v/{i:02d}.mp3'
    if os.path.exists(f): D[i]=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
Q=dict(v0=.42,b0=.80,n11=.78,v4a=.30,v4b=.52,v6=.36,v8=.45,v9=.55,v11=.58,v12=.42,v15=.60)
try: from segs import SEG; Q.update(SEG)
except ImportError: pass
T=[];q=0
for d,g in zip(D,G): q+=g; T.append(round(q,3)); q+=d
DUR=round(q+.7,2)
V=[(i,T[i],c) for i,c in enumerate(C_)]
at=lambda i,f:T[i]+D[i]*f
B0=at(0,Q['b0']); N11=at(1,Q['n11']); BS=T[14]+D[14]+.15
SH=[('hook1',0),('hook2',at(0,Q['v0'])),('count',T[1]-.12),('leo',T[2]-.1),('nina',T[3]-.1),('dark',T[4]-.1),('dark2',at(4,Q['v4a'])),('four',at(4,Q['v4b'])),('ctrl',T[4]+D[4]+.1),('ctrl2',T[5]-.05+D[5]*.45),('steps',at(6,Q['v6'])),('cours',T[7]-.12),('chase',T[8]-.1),('chase2',at(8,Q['v8'])),('trap',T[9]-.1),('roof',at(9,Q['v9'])),('tunnel',T[10]-.1),('loco',T[11]-.25),('empty',at(11,Q['v11'])),('stop',T[12]-.1),('chair',at(12,Q['v12'])),('plead',T[13]-.1),('sit',T[14]-.1),('white',BS+.35),('quai',T[15]-.1),('crowd',at(15,Q['v15'])),('down',T[16]-.1),('truth',T[17]-.1),('window',T[18]-.1),('end',T[19]-.55)]
CUTS=[s for _,s in SH]+[DUR]
