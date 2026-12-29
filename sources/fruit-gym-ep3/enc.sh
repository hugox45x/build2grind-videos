O=/home/user/build2grind-videos/fruit-gym-ep3.mp4
ffmpeg -v error -y -framerate 24 -i full/%04d.png -i mix.wav -vf "scale=1080:1920:flags=lanczos,eq=saturation=1.15:contrast=1.04:gamma=1.12,unsharp=5:5:0.5,ass=s.ass:fontsdir=fonts" -c:v libx264 -crf 21 -preset fast -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart $O
ffprobe -v error -show_entries stream=codec_name,width,height,duration:format=size -of csv=p=0 $O
ffmpeg -v error -y -i $O -vf "select='not(mod(n-14,37))',scale=180:-1,tile=11x4" -fps_mode passthrough -frames:v 1 f1.png & ffmpeg -v error -y -ss 56 -i $O -vf "fps=1.3,scale=270:-1,tile=7x2" -frames:v 1 f2.png & ffmpeg -hide_banner -nostats -i $O -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | grep -E "I:|Peak:" & wait
