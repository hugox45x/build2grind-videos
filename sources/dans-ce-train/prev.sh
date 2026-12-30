# prev.sh outdir framelist cols
export X="exec(open(HERE+'/opt.py').read())"; rm -rf $1; for k in 0 1; do taskset -c $((k*2)),$((k*2+1)) ../venv/bin/python scene.py 288 512 3 $1 "$2[$k::2]" > $1_$k.log 2>&1 & done; wait; grep -hE "Error|line " $1_*.log | grep -v WARN; bash sheet.sh $1 s1.png $3 1 $(ls $1 | wc -l)
