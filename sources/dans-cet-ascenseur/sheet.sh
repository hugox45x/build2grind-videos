# sheet.sh dir out cols startidx count
ls $1/*.png | tail -n +$4 | head -$5 | sed "s/.*/file '&'/;s#file '#file '$PWD/#" > l.txt; ffmpeg -v error -y -f concat -safe 0 -i l.txt -vf "tile=$3x$(( ($5+$3-1)/$3 ))" -frames:v 1 $2
