import json,re,sys
sys.argv=['x','{}']; from gv import clean
from tl import *
W=json.load(open('words.json')); off={i:s for i,s,_ in V}
TX={0:"Dans ce train,|si tu {R}T'ASSOIS…|tu {R}DISPARAIS",1:"Au-dessus de la porte,|le compteur est passé|de {Y}12…|à {R}11",2:"Et moi…|j'allais m'asseoir|{R}AUSSI",3:"{F}« RESTE DEBOUT !|{F}Et quand les lumières|{F}s'éteignent…|{F}ACCROCHE-TOI »",
4:"Premier {Y}TUNNEL.|{R}NOIR TOTAL|Quand ça s'est rallumé…|on n'était plus|que {R}QUATRE",5:"{R}« Asseyez-vous…|{R}s'il vous plaît »",6:"Il n'avait pas|de {R}VISAGE|Et à chaque pas|qu'il faisait…|{R}UN SIÈGE|sortait du sol",7:"{F}COURS !",
8:"{Y}UN wagon.|{Y}DEUX wagons.|Les sièges surgissaient|de partout|pour nous {R}ATTRAPER !",9:"Plus {R}D'ISSUE.|Alors on est montés…|{Y}SUR LE TOIT",10:"{F}TUNNEL !|{F}BAISSE-TOI !",11:"On a sauté dans|la {Y}LOCOMOTIVE|Et là…|{R}PERSONNE|aux commandes",12:"Juste un bouton|{R}STOP|Sauf que pour|appuyer dessus…|il fallait|{R}S'ASSEOIR",13:"{F}« Non…|{F}fais pas ça »",14:"Je me suis|{R}ASSIS",
15:"Et je me suis|réveillé…|{Y}SUR LE QUAI|Avec tous|les autres.|{G}VIVANTS",16:"On {R}disparaissait{W} pas|On {G}DESCENDAIT",17:"Le vrai {R}PIÈGE…|c'était de rester|{R}DEBOUT",18:"Et {F}NINA…|était encore|{R}DEDANS",19:"Et {Y}TOI…|tu te serais|{R}ASSIS ?"}
C={'W':'&HFFFFFF&','Y':'&H33D6FF&','F':'&HB08CFF&','R':'&H4B4BFF&','G':'&H7DF25A&'}
def ts(s): s=max(0,s); return f"{int(s//3600)}:{int(s//60)%60:02d}:{s%60:05.2f}"
def fm(x):
    for k,v in C.items(): x=x.replace('{'+k+'}','{\\c'+v+'}')
    return x
def wrap(x):
    p=re.sub(r'\{.\}','',x)
    if len(p)<=15: return x
    w=x.split(' '); best=min(range(1,len(w)),key=lambda i:abs(len(re.sub(r'\{.\}','',' '.join(w[:i])))-len(re.sub(r'\{.\}','',' '.join(w[i:]))))); a,b=' '.join(w[:best]),' '.join(w[best:]); c=re.findall(r'\{.\}',a); return a+'\\N'+(c[-1] if c else '')+b
EV=[]
for i,x in TX.items():
    ws=clean(W[str(i)]); k=0; ch=x.split('|'); 
    n=[len([w for w in re.sub(r'\{.\}','',c).split() if re.search(r'\w',w)]) for c in ch]
    assert sum(n)==len(ws),(i,sum(n),len(ws),ws)
    for j,c in enumerate(ch):
        a=ws[k][1]; k+=n[j]; b=ws[k][1] if k<len(ws) else min(D[i]+.25,ws[-1][2]+.35); b=min(b,ws[k-1][2]+.5)
        EV.append(f"Dialogue: 1,{ts(off[i]+a-.03)},{ts(off[i]+b-.03)},D,,0,0,0,,{{\\fscx70\\fscy70\\t(0,80,\\fscx108\\fscy108)\\t(80,140,\\fscx100\\fscy100)}}{fm(wrap(c))}")
def toast(a,x): return f"Dialogue: 2,{ts(a)},{ts(a+2.1)},T,,0,0,0,,{{\\move(-500,560,60,560,0,160)\\fad(0,250)}}{x}"
tb=dict(SH); c2=(tb['chase2']+CUTS[[n for n,_ in SH].index('chase2')+1])/2
EV+=[toast(B0+.12,"Tom_07 a disparu"),toast(tb['four']+.35,"7 joueurs ont disparu"),toast(c2+.1,"Sam et Lina ont disparu"),toast(BS+.2,"Léo a disparu")]
EV.append(f"Dialogue: 0,{ts(0)},{ts(DUR)},B,,0,0,0,,{{\\fad(0,0)}} TU T'ASSOIS = TU DISPARAIS ")
open('s.ass','w').write("""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV
Style: D,Poppins SemiBold,104,&H00FFFFFF,&H00080408,&H80000000,0,1,9,4,2,60,60,520
Style: B,Poppins SemiBold,64,&H00FFFFFF,&H002A1AE0,&H002A1AE0,0,3,14,0,8,40,40,270
Style: T,Poppins SemiBold,56,&H00FFFFFF,&H50201010,&H50201010,0,3,16,0,7,40,40,0
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""+"\n".join(EV)+"\n")
print(len(EV),'subs')
