FPS=24
D=[3.4,2.6,2.2,2.9,1.9,6.6,4.6,1.8,2,1.4,3.2,1.8,2.4,3.2,3.6,1.9,2,2,2.7]
C_='kkfkkkkmkfkkkkkdkkk'
G=[.1,1.75,.35,.75,.3,1.55,.75,.35,.4,.3,.35,.7,.35,.7,.5,.5,.45,.35,.6]
import os,subprocess
_h=os.path.dirname(os.path.abspath(__file__))
for i in range(len(D)):
    f=f'{_h}/v/{i:02d}.mp3'
    if os.path.exists(f): D[i]=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
Q=dict(v0=.42,v3=.45,v5=.52,v6=.55,v10=.55,v13=.45,v14=.60)
try: from segs import SEG; Q.update(SEG)
except ImportError: pass
T=[];q=0
for d,g in zip(D,G): q+=g; T.append(round(q,3)); q+=d
DUR=round(q+.8,2)
V=[(i,T[i],c) for i,c in enumerate(C_)]
at=lambda i,f:T[i]+D[i]*f
B0=T[0]+D[0]+.22      # shark
B1=T[4]+D[4]+.25      # chest
SH=[('hook',0),('run',at(0,Q['v0'])),('shark',B0-.22),('four',T[1]-.1),('nobody',T[2]-.1),('gold',T[3]-.4),('gold2',at(3,Q['v3'])),('maya',T[4]-.12),('snap',B1-.10),('mir1',T[5]-.15),('mir2',at(5,Q['v5'])),('room',T[6]-.4),('room2',at(6,Q['v6'])),('mum',T[7]-.15),('step',T[8]-.1),('scream',T[9]-.1),('evil',T[10]-.25),('grab',at(10,Q['v10'])),('drop',T[11]-.4),('shaft',T[11]+D[11]+.0),('float',T[12]+.45),('dark',T[13]-.35),('open',at(13,Q['v13'])),('same',T[14]-.1),('same2',at(14,Q['v14'])),('dbl',T[15]-.15),('hand',T[16]-.15),('smile',T[17]-.15),('end',T[18]-.3)]
CUTS=[s for _,s in SH]+[DUR]
