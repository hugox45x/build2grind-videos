O=/home/user/build2grind-videos/dans-cet-ascenseur.mp4
ffmpeg -v error -y -framerate 24 -i full/%04d.png -i mix.wav -vf "scale=1080:1920:flags=lanczos,eq=saturation=1.15:contrast=1.04:gamma=1.12,unsharp=5:5:0.5,ass=s.ass:fontsdir=fonts" -c:v libx264 -crf 22 -preset fast -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart $O
