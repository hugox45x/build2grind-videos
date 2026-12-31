python3 audio.py
python3 - <<'P'
from tl import *
import subprocess
a=['ffmpeg','-v','error','-y','-i','bed.wav'];fl=''
for i,s,c in V: a+=['-i',f'v/{i:02d}.mp3']; ms=round(s*1000); fl+=f"[{i+1}]aresample=48000,aformat=channel_layouts=mono,loudnorm=I=-16:TP=-2{',asetrate=48000*.88,aresample=48000,atempo=1.08,aecho=0.8:0.6:60|130:0.35|0.2' if c=='d' else ''},aresample=48000,adelay={ms}[v{i}];"
fl+=''.join(f'[v{i}]' for i,_,_ in V)+f"amix={len(V)}:normalize=0,apad=whole_dur={DUR},asplit[v][k];[0]volume=0.75[b];[b][k]sidechaincompress=threshold=0.03:ratio=5:attack=8:release=220[d];[d][v]amix=2:normalize=0,alimiter=limit=0.85,atrim=0:{DUR}[o]"
subprocess.run(a+['-filter_complex',fl,'-map','[o]','-ac','2','mix.wav'],check=True)
P
ffmpeg -hide_banner -i mix.wav -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | grep -E "I:|Peak:|Duration"
