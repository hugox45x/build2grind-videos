# phrase table from the measured pauses -> one mp3 per line + word timings
import json,re,subprocess
L={0:[(0,.79,"Dans cette ville,"),(1.09,2.01,"quand la sirène sonne…"),(2.56,3.67,"plus personne ne bouge.")],1:[(4.24,4.54,"Tom…"),(4.91,5.53,"a éternué.")],2:[(6.02,7.20,"La main l'a emporté là-haut."),(7.62,8.31,"On l'a jamais revu.")],
3:[(8.77,9.96,"Et dès que la sirène s'arrête…"),(10.42,11.15,"tout le monde repart."),(11.59,12.51,"Comme si de rien n'était.")],5:[(12.96,13.52,"Le lendemain…"),(13.89,15.44,"ça a sonné en plein milieu de la route.")],6:[(15.84,16.80,"Le petit frère de Nina…"),(16.92,17.80,"a lâché son ballon."),(18.08,19.05,"Et il a couru après.")],
8:[(19.40,20.07,"Elle l'a poussé."),(20.20,20.83,"Et la main…"),(20.93,21.90,"l'a prise, elle.")],9:[(22.21,22.84,"Alors j'ai couru."),(22.96,23.74,"Et j'ai sauté…"),(23.87,24.39,"sur la main.")],10:[(24.71,25.25,"On est montés."),(25.41,26.32,"Au-dessus des toits."),(26.44,27.52,"Au-dessus des nuages.")],
11:[(27.84,28.18,"Et là…"),(28.73,29.68,"j'ai touché le ciel."),(30.10,30.57,"C'était…"),(30.96,31.50,"du carton.")],12:[(31.96,32.52,"Notre ville…"),(32.90,33.60,"c'était un jouet.")],13:[(34.15,35.19,"Et tous ceux qui avaient bougé…"),(35.54,36.45,"étaient sur l'étagère.")],
15:[(36.82,38.01,"Alors j'ai arrêté de respirer.")],16:[(38.48,39.12,"Elle m'a reposé."),(39.55,40.12,"À ma place."),(40.44,40.98,"Comme les autres.")],17:[(41.43,42.21,"Mais depuis le début…"),(42.61,43.52,"y a quelqu'un qui bouge."),(44.01,44.42,"Et la main…"),(44.78,45.40,"l'a jamais pris.")],18:[(45.92,46.23,"Et toi…"),(46.70,47.06,"tu l'as vu")]}
W=json.load(open('words.json'))
for i,ph in L.items():
    A=max(0,ph[0][0]-.10); B=ph[-1][1]+.16; w=[]
    for a,b,x in ph:
        ws=x.split(); n=[len(re.sub(r'\W','',q))+1 for q in ws]; p=a
        for q,k in zip(ws,n): e=p+(b-a)*k/sum(n); w.append(dict(text=q,start=round(p-A,3),end=round(e-A,3))); p=e
    W[str(i)]=w
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{A:.3f}','-to',f'{B:.3f}','-i','v/hugo.mp3','-af','afade=t=in:d=0.012,areverse,afade=t=in:d=0.05,areverse','-b:a','160k',f'v/{i:02d}.mp3'],check=True)
json.dump(W,open('words.json','w'),ensure_ascii=False)
from tl import *
f=lambda i,k:round((W[str(i)][k]['start'])/D[i],3)
idx=lambda i,t:next(k for k,q in enumerate(W[str(i)]) if q['text'].startswith(t))
S=dict(v4=f(4,idx(4,'Quand')),v5=f(5,idx(5,'ça')),v6=f(6,idx(6,'Et')),v8=f(8,idx(8,'Et')),v9=f(9,idx(9,'Et')),v10=f(10,idx(10,'Au-dessus')+2),v11=f(11,idx(11,"C'était")),v17=f(17,idx(17,'Et')))
open('segs.py','w').write('SEG='+repr(S)); print(S)
