import subprocess,numpy as np
N=1080; raw=np.frombuffer(subprocess.run('ffmpeg -v error -i pp/0000.png -f rawvideo -pix_fmt rgba -'.split(),capture_output=True).stdout,np.uint8).reshape(N,N,4)/255.
y,x=np.mgrid[0:N,0:N]/N-.5; r=np.clip(np.hypot(x,y-.02)/.62,0,1)[...,None]
bg=np.array([1,.20,.22])*(1-r)**1+np.array([.36,.0,.07])*r
a=raw[...,3:]; o=raw[...,:3]*a+bg*(1-a)
subprocess.run(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {N}x{N} -i - -vf eq=saturation=1.15:contrast=1.06:gamma=1.05 -frames:v 1 photo-profil.png'.split(),input=(np.clip(o,0,1)*255).astype(np.uint8).tobytes())
m=(np.hypot(x,y)<.5)[...,None]; c=np.where(m,o,1)
subprocess.run(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {N}x{N} -i - -filter_complex split[a][b];[a]scale=600:600[p];[b]scale=110:110,pad=600:600:245:245:white[q];[p][q]hstack -frames:v 1 ppc.png'.split(),input=(np.clip(c,0,1)*255).astype(np.uint8).tobytes())
