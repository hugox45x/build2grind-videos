# gv.py '{"session":line}' : downloads takes + word timings found in the session transcript
import re,urllib.request,json,sys,os,subprocess
def clean(ws):
    o=[];tag=False
    for w in ws:
        x=w['text']
        if x.startswith('['): tag=True
        if not tag and re.search(r'\w',x): o.append((x,w['start'],w['end']))
        if x.endswith(']'): tag=False
    return o
NW={}
for q in open('lines.txt'): i,_,x=q.split(' ',2); NW[int(i)]=len([w for w in re.sub(r'\[.*?\]','',x).split() if re.search(r'\w',w)])

F='/root/.claude/projects/-home-user-build2grind-videos/997fc17d-d65a-5847-a412-048d4cac07d0.jsonl'
M=json.loads(sys.argv[1]); W=json.load(open('words.json')) if os.path.exists('words.json') else {}
def strs(o):
    if isinstance(o,str): yield o
    elif isinstance(o,dict):
        for v in o.values(): yield from strs(v)
    elif isinstance(o,list):
        for v in o: yield from strs(v)
for ln in open(F):
    if not any(x in ln for x in M) or 'generation_links' not in ln: continue
    for t in strs(json.loads(ln)):
        if '"generation_links"' not in t or '"media"' not in t: continue
        try: d=json.JSONDecoder().raw_decode(t[t.index('{'):])[0]
        except ValueError: continue
        for l in d.get('generation_links',[]):
            for x,ids in M.items():
                if x in l['fallback_download_url']:
                    open('v/take.mp3','wb').write(urllib.request.urlopen(l['fallback_download_url']).read())
                    ws=[w for m in d['media'] if m['generation_id']==l['generation_id'] for w in m['words']]; ws=[dict(text=x_,start=p,end=q) for x_,p,q in clean(ws)]; k=0
                    ns=[NW[i] for i in ids]; assert sum(ns)==len(ws),(ids,sum(ns),len(ws),[w['text'] for w in ws])
                    for i,n in zip(ids,ns):
                        g=ws[k:k+n]; pre=ws[k-1]['end'] if k else 0; nxt=ws[k+n]['start'] if k+n<len(ws) else g[-1]['end']+.35
                        A=max((pre+g[0]['start'])/2 if k else 0,g[0]['start']-.12); B=min(g[-1]['end']+.25,max(g[-1]['end']+.02,nxt-.04)); k+=n
                        subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{A:.3f}','-to',f'{B:.3f}','-i','v/take.mp3','-af',f'afade=t=in:d=0.015,areverse,afade=t=in:d=0.04,areverse','-b:a','160k',f'v/{i:02d}.mp3'],check=True)
                        W[str(i)]=[dict(text=w['text'],start=round(w['start']-A,3),end=round(w['end']-A,3)) for w in g]
json.dump(W,open('words.json','w'),ensure_ascii=False)
if __name__=='__main__':
    for i in sorted(W,key=int): print(i,' '.join(f"{x}@{a:.2f}" for x,a,b in clean(W[i])))
