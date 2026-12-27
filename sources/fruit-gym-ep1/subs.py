from tl import *
off={i:s for i,s,_ in V}
L=[(0,0,2.0,"Cette barre fait\\N{K}200 KILOS"),(0,2.0,4.07,"et je viens de\\Nla soulever"),(0,2.98,4.07,None),(0,4.5,5.6,"Le problème…"),(0,5.6,7.75,"je suis {K}le plus faible\\Nde toute la salle"),
(1,0,1.4,"Moi, c'est {K}Kiwi"),(1,1.5,3.8,"Ici, tout le monde\\Nsoulève {K}100 kilos"),(1,4.1,5.0,"Mon record à moi ?"),(1,5.2,6.2,"La {K}barre à vide"),(1,6.4,8.3,"et encore…\\Nle coach m'a aidé"),
(2,0,2.3,"Le roi de la salle,\\Nc'est {A}Ananas"),(2,2.35,4.0,"{K}200 kilos\\Nau couché"),(2,4.0,5.2,"il a la couronne"),(2,5.2,6.5,"il a les abdos…"),(2,6.65,8.1,"et il a {F}Fraise"),(2,8.3,10.5,"Hier, devant tout\\Nle monde, il m'a dit :"),
(3,0,2.25,"{A}« Kiwi… t'es pas\\N{A}un athlète »"),(3,2.3,4.2,"{A}« T'es un DESSERT ! »"),
(4,0,1.6,"Toute la salle\\Na rigolé"),(4,1.85,3.0,"même {F}Fraise"),(4,3.35,5.2,"Alors je suis resté\\Naprès la fermeture"),(4,5.4,6.7,"pour m'entraîner\\Ntout seul"),(4,6.95,9.05,"Et là… j'ai vu\\N{K}sa barre"),
(5,0,1.3,"J'ai posé\\Nma main dessus"),(5,1.5,2.7,"juste pour rêver"),(5,2.9,4.1,"et elle a\\N{K}DÉCOLLÉ"),(5,4.3,5.75,"Les disques\\Nétaient {R}VIDES"),(5,6.0,6.7,"{R}tous"),(5,6.9,7.9,"depuis le début"),
(6,0,1.9,"J'ai sorti mon\\Ntéléphone pour filmer"),(6,2.1,2.9,"et d'un coup…"),(6,3.0,4.2,"la lumière\\Ns'est allumée"),(6,4.4,5.5,"C'était {F}Fraise"),
(7,0,1.2,"{F}« Efface\\N{F}cette vidéo »"),(7,1.4,2.2,"{F}« Tout de suite »"),(8,0,.85,"Pourquoi ?"),(8,.9,2.6,"Attends… t'étais\\Nau courant ?"),(9,0,.85,"{F}« Kiwi…"),(9,.95,2.7,"{F}c'est MOI\\N{F}qui les ai vidés »"),
(10,0,1.3,"Et à ce\\Nmoment-là…"),(10,1.5,3.2,"quelqu'un a frappé\\Nà la porte"),(11,0,1.2,"{A}« Fraise ?…"),(11,1.5,2.9,"{A}T'es avec qui,\\N{A}là-dedans ? »"),(12,0,1.0,"{K}Abonne-toi"),(12,1.05,3.6,"si tu veux que je survive\\Njusqu'à l'épisode 2")]
L=[(o,a,(4.07 if (o,a)==(0,2.98) else b),x) for o,a,b,x in L]
L=[q for q in L if q[3]]; L[1]=(0,2.0,2.95,"et je viens de\\Nla soulever"); L.insert(2,(0,2.95,4.3,"d'{K}UNE SEULE\\N{K}MAIN !"))
C={'K':'&H4DF08A&','A':'&H33C8FF&','F':'&H9A7BFF&','R':'&H4040FF&'}
def fm(x):
    for k,v in C.items(): x=x.replace('{'+k+'}','{\\c'+v+'}')
    return x
def ts(s): return f"0:{int(s//60):02d}:{s%60:05.2f}"
open('s.ass','w').write("""[Script Info]
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV
Style: D,Poppins SemiBold,92,&H00FFFFFF,&H00100810,&H80000000,0,1,8,3,2,60,60,430
[Events]
Format: Layer,Start,End,Style,Text
"""+"\n".join(f"Dialogue: 0,{ts(off[o]+a)},{ts(off[o]+b)},D,{{\\fscx80\\fscy80\\t(0,90,\\fscx104\\fscy104)\\t(90,150,\\fscx100\\fscy100)}}{fm(x)}" for o,a,b,x in L)+"\n")
