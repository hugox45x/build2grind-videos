# go.sh framelist-expression
export X="exec(open(HERE+'/opt.py').read())"; S=$(date +%s)
for k in 0 1; do taskset -c $((k*2)),$((k*2+1)) ../venv/bin/python scene3.py 576 1024 3 full "($1)[$k::2]" >> full_$k.log 2>&1 & done; wait; echo "done $(( $(date +%s)-S )) s, $(ls full | wc -l) images"; grep -h Error full_?.log
