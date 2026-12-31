FPS=24
D=[4.3,1.8,3.2,4.6,6.2,3.2,4.2,1.2,3.2,3,3.8,3.8,2.6,3.4,3,2,3.2,4.6,1.7]
C_='kkkkfkkfkkkkkkgkkkk'
G=[.1,.45,1.75,.5,.4,.8,.3,.15,.95,.25,.45,.4,.75,.3,.5,.35,.6,.55,.55]
import os,subprocess
_h=os.path.dirname(os.path.abspath(__file__))
for i in range(len(D)):
    f=f'{_h}/v/{i:02d}.mp3'
    if os.path.exists(f): D[i]=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
Q=dict(v4=.42,v5=.38,v6=.55,v8=.36,v9=.52,v10=.52,v11=.50,v17=.52)
try: from segs import SEG; Q.update(SEG)
except ImportError: pass
T=[];q=0
for d,g in zip(D,G): q+=g; T.append(round(q,3)); q+=d
DUR=round(q+1.0,2)
V=[(i,T[i],c) for i,c in enumerate(C_)]
at=lambda i,f:T[i]+D[i]*f
B0=T[1]+D[1]+.38      # sneeze -> hand hits
B1=at(8,Q['v8'])+.25  # hand takes Nina
SH=[('hook',0),('tom',T[1]-.15),('grab',B0-.18),('up',T[2]-.05),('resume',T[3]-.15),('nina',T[4]-.1),('nina2',at(4,Q['v4'])),('siren',T[5]-.6),('mid',at(5,Q['v5'])),('ball',T[6]-.1),('milo',at(6,Q['v6'])),('scream',T[7]-.1),('push',T[7]+D[7]+.05),('taken',B1+.55),('run',T[9]-.1),('jump',at(9,Q['v9'])),('rise1',T[10]-.05),('rise2',at(10,Q['v10'])),('sky',T[11]-.1),('sky2',at(11,Q['v11'])),('reveal',T[12]-.55),('shelf',T[13]-.1),('eye',T[14]-.3),('still',T[15]-.15),('back',T[16]-.25),('look',T[17]-.25),('look2',at(17,Q['v17'])),('end',T[18]-.35)]
CUTS=[s for _,s in SH]+[DUR]
