import json,re,sys
sys.argv=['x','{}']; from gv import clean
from tl import *
W=json.load(open('words.json')); off={i:s for i,s,_ in V}
TX={0:"Dans cette ville,|quand la {R}SIRÈNE{W} sonne…|{Y}plus personne|{Y}ne bouge",1:"Tom…|a {R}ÉTERNUÉ",2:"{R}LA MAIN|l'a emporté là-haut|On l'a {R}JAMAIS{W} revu",3:"Et dès que|la sirène s'arrête…|tout le monde {Y}REPART|Comme si|de rien n'était",4:"{F}« T'es nouveau, toi.|{F}Alors écoute-moi.|{F}Quand ça sonne…|{F}même {R}TES YEUX,|{F}tu les bouges pas »",
5:"Le lendemain…|ça a {R}SONNÉ|en plein milieu|de la route",6:"Le petit frère|de {F}NINA…|a lâché|son {Y}BALLON|Et il a couru {R}APRÈS",7:"{F}MILO,|{R}NON !",8:"Elle l'a {Y}POUSSÉ|Et la {R}MAIN…|l'a prise, {F}ELLE",9:"Alors j'ai couru|Et j'ai {Y}SAUTÉ…|sur la {R}MAIN",10:"On est montés|Au-dessus|des {Y}TOITS|Au-dessus|des {Y}NUAGES",11:"Et là…|j'ai touché {Y}LE CIEL|C'était…|du {R}CARTON",12:"Notre ville…|c'était {R}UN JOUET",13:"Et tous ceux|qui avaient {Y}BOUGÉ…|étaient sur|{R}L'ÉTAGÈRE",14:"{G}« Oh…|{G}il bouge encore,|{G}celui-là »",15:"Alors j'ai arrêté|de {R}RESPIRER",16:"Elle m'a reposé|À ma place|Comme les {Y}AUTRES",17:"Mais depuis|le début…|y a {R}QUELQU'UN|qui {R}BOUGE|Et la main…|l'a {R}JAMAIS{W} pris",18:"Et {Y}TOI…|tu l'as {R}VU ?"}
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
