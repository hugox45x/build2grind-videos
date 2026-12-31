_old=pose
def pose(f):
    _old(20)
    for x in ALL: x.show(False)
    v=f%2; world(); sc_=.56
    HN.at((0,.06,1.40),.55,.0); HN.r.scale=(sc_,)*3; K.head.scale=(1.42,)*3
    K.put(1.0,(0,0,0),0,arm=(.3,.3),az=(.1,.1),look=(0,.95),head=(-.06,0),brow=-.42,by=.05,wide=1.22,smile=-.9,talk=.85,blink=False,tag=False)
    LX.location=(-1.6,-1.6,3.0); LX.data.energy=60
    bs(SKYM).inputs['Emission Color'].default_value=(.55,.015,.05,1) if v==0 else (.20,.05,.50,1); em(SKYM,.9); em(CLD,.0)
    look((0,-6.5,1.80),(0,0,2.27),74,-.04,rim=1.6,key=.62,top=.25,amb=.28,ambc=(.8,.7,1),rimc=(1,.45,.35),rimc2=(.5,.55,1))
    for o in WLD['sky']:
        if o.data and o.data.materials and o.data.materials[0].name=='cld': o.hide_render=True

sc.render.film_transparent=True; sc.render.image_settings.color_mode='RGBA'
