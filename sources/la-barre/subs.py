L=[(0,1.0,"Dans ce monde…"),(1.0,2.84,"chacun naît\\Navec une barre"),(2.88,4.0,"La mienne…"),(4.05,5.46,"personne l'a\\Njamais soulevée"),(5.5,6.4,"Alors un jour…"),(6.42,7.4,"j'ai tiré"),(7.44,8.5,"Et en dessous…"),(8.58,9.17,"quelque chose"),(9.17,10.4,"a ouvert les yeux")]
f=lambda s:f"0:00:{s:05.2f}"
open('s.ass','w').write("""[Script Info]
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV
Style: D,Poppins SemiBold,112,&H00FFFFFF,&H30000000,&H90000000,0,1,4,3,2,90,90,430
[Events]
Format: Layer,Start,End,Style,Text
"""+"\n".join(f"Dialogue: 0,{f(a)},{f(b)},D,{{\\fscx88\\fscy88\\t(0,90,\\fscx100\\fscy100)}}{x}" for a,b,x in L)+"\n")
