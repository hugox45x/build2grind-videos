import subprocess,numpy as np,json
from tl import *
A={c:np.zeros(int(DUR*FPS)+2) for c in'kfcg'}
import os
for i,st,c in V:
    if not os.path.exists(f'v/{i:02d}.mp3'): continue
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'v/{i:02d}.mp3','-ac','1','-ar','24000','-f','s16le','-'],capture_output=True).stdout,'<i2')/32768
    n=len(x)*FPS//24000; r=np.array([np.sqrt((x[k*1000:(k+1)*1000]**2).mean()) for k in range(n)]); r=np.clip(r/np.percentile(r,92),0,1.1)**.8; r[r<.14]=0
    s=round(st*FPS); A[c][s:s+n]=np.maximum(A[c][s:s+n],r)
json.dump({c:[round(float(q),3) for q in v] for c,v in A.items()},open('amp.json','w'))
