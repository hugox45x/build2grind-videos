FPS=24
D=[5.0,6.5,2.0,2.8,3.0,3.8,4.8,3.8,4.6,3.0,6.2,4.2,2.6,6.6]   # estimates until the takes exist
C_='kkfkafkckckkak'
G=[.15,.2,.2,.2,1.5,.35,.35,.3,.35,.3,1.5,.25,.35,2.6]          # silence before each line
import os,subprocess
_h=os.path.dirname(os.path.abspath(__file__))
for i in range(len(D)):
    f=f'{_h}/v/{i:02d}.mp3'
    if os.path.exists(f): D[i]=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
Q={'v0':(.42,.70),'v1':(.36,),'v6':(.30,.66),'v8':(.42,),'v10':(.40,),'fin2':.38}
try: from segs import SEG; Q.update(SEG)
except ImportError: pass
T=[];q=0
for d,g in zip(D,G): q+=g; T.append(round(q,3)); q+=d
DUR=round(q+1.9,2); END=round(T[12]+D[12]+.35,2)
V=[(i,T[i],c) for i,c in enumerate(C_)]
at=lambda i,f:T[i]+D[i]*f
SH=[('fall',0),('drop',at(0,Q['v0'][0])),('gasp',at(0,Q['v0'][1])),('dash',T[1]-.1),('hold',at(1,Q['v1'][0])),('holdf',T[2]-.1),('arrive',T[3]-.1),('heave',T[3]+D[3]),('ask',T[4]-.12),('truth',T[5]-.12),('arms',T[6]-.12),('arms2',at(6,Q['v6'][0])),('turn',at(6,Q['v6'][1])),('bitter',T[7]-.12),('finger',T[8]-.12),('finger2',at(8,Q['v8'][0])),('embar',T[9]-.12),('laugh',T[9]+D[9]+.05),('pick',at(10,Q['v10'][0])),('press',T[11]-.12),('win',T[12]-.12),('fin',END)]
CUTS=[s for _,s in SH]+[DUR]
