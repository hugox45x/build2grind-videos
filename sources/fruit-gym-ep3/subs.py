from tl import *
off={i:s for i,s,_ in V}
L=[(0,0,1.05,"{A}300 KILOS"),(0,1.08,1.82,"des {R}VRAIS"),(0,1.84,2.86,"en train\\Nde tomber…"),(0,2.88,3.95,"sur {A}ANANAS"),
(1,0,1.3,"Alors j'ai couru"),(1,1.4,2.35,"{F}Fraise{W} aussi"),(1,2.45,4.05,"Un {K}kiwi{W} et\\Nune {F}fraise…"),(1,4.1,5.7,"contre\\N{A}300 KILOS"),(2,.15,.9,"{F}« Kiwi…"),(2,.93,2.25,"{F}on va pas tenir ! »"),
(3,0,.82,"Et là…"),(3,.85,2.7,"{K}TOUTE LA SALLE\\Nest arrivée !"),(4,.1,.9,"{A}« Mais…"),(4,.93,2.6,"{A}pourquoi c'était\\N{A}si lourd ? »"),(5,.1,1.48,"{F}« Ananas…"),(5,1.5,3.75,"{F}ça fait un an que je\\N{F}VIDE tes disques »"),
(6,.2,1.6,"Silence total."),(6,1.72,3.25,"Il a regardé\\Nses bras"),(6,3.4,4.25,"Puis…"),(6,4.28,5.65,"il a regardé {R}Coco"),(7,.1,1.35,"{R}« Tout le monde\\N{R}l'admire"),(7,1.42,3.2,"{R}et il soulève\\N{R}du VIDE ! »"),
(8,.2,1.3,"Sauf que moi…"),(8,1.33,3.3,"j'ai soulevé la\\Nbarre de {R}Coco"),(8,3.8,5.5,"{K}avec un seul doigt !"),(9,.6,1.45,"{R}« C'est…"),(9,1.5,3.1,"{R}c'est pour\\N{R}l'échauffement »"),
(10,0,2.2,"{A}Ananas{W} a éclaté\\Nde rire"),(10,2.42,4.45,"Et il a pris une barre\\Ntoute vide"),(10,4.52,5.45,"{A}20 KILOS"),(10,5.5,6.4,"des {K}VRAIS"),(11,.1,1.5,"C'était presque rien"),(11,1.58,2.8,"Et pourtant…"),(11,2.85,4.65,"c'était son\\N{A}PLUS BEAU RECORD"),(12,.05,1.15,"{A}« Et demain…"),(12,1.2,2.35,"{A}VINGT ET UN ! »"),
(13,.05,.95,"Voilà…"),(13,1.0,1.95,"c'est fini"),(13,2.02,3.22,"Tu veux une\\N{F}SAISON 2{W} ?"),(13,3.25,4.17,"Dis-moi en\\N{K}commentaire"),(13,4.19,6.2,"quel {A}FRUIT{W} on inscrit\\Nà la salle !")]
C={'W':'&HFFFFFF&','K':'&H4DF08A&','A':'&H33C8FF&','F':'&H9A7BFF&','R':'&H4040FF&'}
def fm(x):
    for k,v in C.items(): x=x.replace('{'+k+'}','{\\c'+v+'}')
    return x
POS='\\an2\\pos(540,1640)'
def ts(s): return f"0:{int(s//60):02d}:{s%60:05.2f}"
open('s.ass','w').write("""[Script Info]
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV
Style: D,Poppins SemiBold,92,&H00FFFFFF,&H00100810,&H80000000,0,1,8,3,2,60,60,430
[Events]
Format: Layer,Start,End,Style,Text
"""+"\n".join(f"Dialogue: 0,{ts(off[o]+a)},{ts(off[o]+b)},D,{{{POS if o==13 else ""}\\fscx80\\fscy80\\t(0,90,\\fscx104\\fscy104)\\t(90,150,\\fscx100\\fscy100)}}{fm(x)}" for o,a,b,x in L)+"\n")
