from tl import *
off={i:s for i,s,_ in V}
L=[(0,0,2.0,"Si {A}Ananas{W} ouvre\\Ncette porte…"),(0,2.25,3.75,"je finis en\\N{K}SMOOTHIE"),
(1,0,2.1,"J'avais {K}3 secondes\\Npour me cacher"),(1,2.1,4.4,"Alors j'ai fait la seule\\Nchose que je sais faire"),(1,4.75,5.6,"J'ai fait…"),(1,5.9,6.9,"{K}LA BOULE"),
(2,0,1.2,"{A}« Fraise…"),(2,1.35,2.6,"{A}tu parlais à qui ? »"),(3,0,1.7,"{F}« À personne !"),(3,2.0,3.4,"{F}je rangeais\\N{F}les ballons »"),(4,0,.85,"{A}« Tiens…"),(4,.9,2.4,"{A}il est nouveau,\\N{A}celui-là ? »"),
(5,0,1.6,"Il m'a pris\\Npour {K}un ballon"),(5,1.9,3.55,"Et il a fait\\N{K}10 répétitions"),(5,3.8,5.2,"{K}avec moi."),(6,0,2.5,"Quand il est enfin parti,\\Nj'ai regardé {F}Fraise"),(6,3.0,4.8,"Pourquoi t'as vidé\\Nses disques ?"),
(7,.15,2.2,"{F}« Parce qu'il\\N{F}s'est blessé"),(7,2.2,2.95,"{F}l'an dernier"),(7,2.95,4.3,"{F}Il peut plus\\N{F}rien soulever"),(7,4.4,5.2,"{F}Et…"),(7,5.25,6.4,"{F}il le SAIT PAS »"),
(8,0,.75,"Attends…"),(8,.78,2.8,"{A}Ananas{W} croit\\Nqu'il est fort ?!"),(9,0,2.05,"{F}« S'il l'apprend,\\N{F}ça va le détruire"),(9,2.2,4.0,"{F}Promets-moi\\N{F}de rien dire »"),(10,0,1.0,"J'ai promis"),(10,1.25,3.9,"Mais le lendemain,\\Ndevant toute la salle…"),
(11,0,2.1,"{A}« Aujourd'hui, je bats\\N{A}mon record !"),(11,2.25,3.7,"{A}300 KILOS ! »"),(12,0,1.4,"Tout le monde criait"),(12,1.55,2.6,"sauf {F}Fraise"),(12,2.68,4.1,"Elle était\\Ntoute pâle"),(12,4.2,5.75,"Parce que ces\\Ndisques-là…"),(12,5.8,7.5,"c'est pas elle qui\\Nles avait mis"),
(13,.15,1.25,"{R}« C'est MOI"),(13,1.3,2.35,"{R}Et ceux-là…"),(13,2.4,3.6,"{R}sont VRAIS »"),(14,0,2.2,"{A}ANANAS{W} !\\NLâche cette barre !"),(15,0,1.1,"{K}Abonne-toi"),(15,1.15,2.25,"ou l'{K}épisode 3"),(15,2.28,4.4,"ce sera du\\N{A}jus d'ananas")]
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
"""+"\n".join(f"Dialogue: 0,{ts(off[o]+a)},{ts(off[o]+b)},D,{{{POS if o==15 else ""}\\fscx80\\fscy80\\t(0,90,\\fscx104\\fscy104)\\t(90,150,\\fscx100\\fscy100)}}{fm(x)}" for o,a,b,x in L)+"\n")
