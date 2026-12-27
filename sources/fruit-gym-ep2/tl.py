FPS=24
D={11:4.4,12:9.0,13:3.6,15:4.3}   # estimates, replaced once the takes exist
import os,subprocess
_h=os.path.dirname(os.path.abspath(__file__))
for i in list(D):
    f=f'{_h}/v/{i:02d}.mp3'
    if os.path.exists(f): D[i]=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
try: from segs import SEG
except Exception: SEG={}
T11=51.35; T12=T11+D[11]+.25; T13=T12+D[12]+.25; T14=T13+D[13]+.15; END=T14+4.3; T15=END+1.75; DUR=round(T15+D[15]+1.3,2)
V=[(0,.35,'k'),(1,4.5,'k'),(2,13.1,'a'),(3,15.95,'f'),(4,19.75,'a'),(5,22.75,'k'),(6,28.45,'k'),(7,33.6,'f'),(8,40.1,'k'),(9,42.95,'f'),(10,47.25,'k'),(11,T11,'a'),(12,T12,'k'),(13,T13,'c'),(14,T14,'k'),(15,T15,'k')]
a,b,c,e=SEG.get('cuts',(.52,.24,.50,.74))  # fractions: v11 split ; v12 splits
SH=[('door',0),('panic',2.25),('run',4.4),('idea',6.95),('boule',9.85),('enter',11.75),('loom',13.05),('nerv',15.8),('find',19.4),('lift',22.5),('reps',24.65),('deadpan',26.5),('dizzy',28.3),('why',31.45),('sad',33.4),('flash',35.2),('sad2',38.0),('shock',40.0),('beg',42.8),('promise',47.0),('stage',48.5),('shout',T11-.1),('plate',T11+D[11]*a),('cheer',T12-.12),('pale',T12+D[12]*b),('plate2',T12+D[12]*c),('eyes',T12+D[12]*e),('coco',T13-.1),('kshout',T14-.08),('unrack',T14+1.75),('fin',END)]
CUTS=[s for _,s in SH]+[DUR]
