import json,re,sys
sys.argv=['x','{}']; from gv import clean
from tl import *
W=json.load(open('words.json')); off={i:s for i,s,_ in V}
TX={0:"Dans cet|{Y}ASCENSEUR…|ne sors {R}JAMAIS|{R}LE PREMIER",1:"On était {Y}CINQ|Maintenant…|on est {R}QUATRE",2:"{F}Plus personne|{F}NE SORT !|{F}C'est clair ?",3:"Deuxième étage|De {Y}L'OR|{Y}PARTOUT",4:"Maya a juste voulu…|une {Y}PIÈCE",5:"Et là…|j'ai regardé|le {Y}MIROIR|On était {Y}TROIS|Mais dans|le miroir…|on était toujours|{R}CINQ",
6:"Troisième étage|Ma chambre|Et {Y}MA MÈRE…|qui m'attendait",7:"{G}« Léo…|{G}viens,|{G}mon cœur »",8:"J'ai avancé|{Y}UN PIED|Un seul",9:"{F}C'est {R}PAS|{F}ta mère !",10:"Ses bras se sont|{R}ALLONGÉS|Elle a attrapé|{Y}LINA",11:"Et l'ascenseur…|est {R}TOMBÉ",12:"{Y}DIX{W} étages|{Y}CINQUANTE|{R}CENT",13:"Et puis…|plus un bruit|Les portes se sont|{Y}OUVERTES",14:"En face…|c'était le {Y}MÊME|{Y}ascenseur|Avec {R}NOUS|dedans",15:"{R}« Sors…|{R}le premier »",16:"J'ai voulu prendre|la main de {F}NINA",17:"Elle {R}SOURIAIT|Comme {R}EUX",18:"Et {Y}TOI…|tu {R}SORS ?|Ou tu {G}RESTES ?"}
C={'W':'&HFFFFFF&','Y':'&H33D6FF&','F':'&HB08CFF&','R':'&H4B4BFF&','G':'&H7DF25A&'}
def ts(s): s=max(0,s); return f"{int(s//3600)}:{int(s//60)%60:02d}:{s%60:05.2f}"
def fm(x):
    for k,v in C.items(): x=x.replace('{'+k+'}','{\\c'+v+'}')
    return x
def wrap(x):
    p=re.sub(r'\{.\}','',x)
    if len(p)<=16: return x
    w=x.split(' '); best=min(range(1,len(w)),key=lambda i:abs(len(re.sub(r'\{.\}','',' '.join(w[:i])))-len(re.sub(r'\{.\}','',' '.join(w[i:]))))); a,b=' '.join(w[:best]),' '.join(w[best:]); c=re.findall(r'\{.\}',a); return a+'\\N'+(c[-1] if c else '')+b
EV=[]
for i,x in TX.items():
    ws=clean(W[str(i)]); k=0; ch=x.split('|'); 
    n=[len([w for w in re.sub(r'\{.\}','',c).split() if re.search(r'\w',w)]) for c in ch]
    assert sum(n)==len(ws),(i,sum(n),len(ws),ws)
    for j,c in enumerate(ch):
        a=ws[k][1]; k+=n[j]; b=ws[k][1] if k<len(ws) else min(D[i]+.25,ws[-1][2]+.35); b=min(b,ws[k-1][2]+.5)
        EV.append(f"Dialogue: 1,{ts(off[i]+a-.03)},{ts(off[i]+b-.03)},D,,0,0,0,,{{\\fscx70\\fscy70\\t(0,80,\\fscx108\\fscy108)\\t(80,140,\\fscx100\\fscy100)}}{fm(wrap(c))}")
open('s.ass','w').write("""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV
Style: D,Poppins SemiBold,104,&H00FFFFFF,&H00080408,&H80000000,0,1,9,4,2,60,60,520
Style: B,Poppins SemiBold,64,&H00FFFFFF,&H002A1AE0,&H002A1AE0,0,3,14,0,8,40,40,270
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""+"\n".join(EV)+"\n")
print(len(EV),'subs')
