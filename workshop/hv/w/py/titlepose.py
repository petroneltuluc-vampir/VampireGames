G={}; turn=lambda *r:(lambda P:(rotv([0,1,0],r[1])@rotv([1,0,0],r[0])@rotv([0,0,1],r[2] if len(r)>2 else 0)@P))
G.update(arm(f,'L',(.62,-.86,-.10),(.05,-.72,.70),(-.25,-.85,.50),(.75,.35,.55)))
G['Spine2']=turn(4,7); G['Neck']=turn(2,-4); G['Head']=turn(1.5,-5,-3); G['R_Clavicle']=turn(0,0,-4)
G.update(arm(f,'R',(-.54,-.46,.70),(.30,.74,.60),(.20,.90,.38),(-.45,.32,-.83)))
CAMX='c=np.array([-.55,15.0,0.]); HH=8.6; OFF=(-1.0,-1.6); DIST=14.'
