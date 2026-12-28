HH=8.8; c=np.array([-.15,15.0,0.]); DIST=17.; face_=np.array([0,16.7,1.]); k=1.
ar=lambda p,t,size,power,color=(1,1,1),**q: area(np.asarray(p,float),np.asarray(t,float),size,power,color,**q)
ar((-7.6,21.6,7.6),face_,2.2,1500*k,(1.,.92,.84)); ar((8.5,15.5,8.),face_,6.,150*k,(.42,.55,1.)) # key from the left, cool fill
ar((-7.,18.,-6.),(-1.,16.,0),2.2,2600*k,(1.,.17,.06),size_y=8.); ar((7.,18.5,-6.),(1.,16.,0),2.2,3300*k,(1.,.20,.08),size_y=8.); ar((0,27.,-5.),(0,17,0),3.6,900*k,(1.,.36,.18)) # the moon behind
ar((-1.,5.,10.),(0,14,0),6.,110*k,(1.,.34,.24)); ar((-1.7,17.6,13.),face_,.8,60*k,vis_diffuse=False); ar((-2.,14.,14.),(0,13.5,0),4.,150*k,(.62,.74,1.),vis_diffuse=False); world(k=1.4)
if 'hc' in dir(): ar((-9.5,12.5,10.),hc,1.6,150*k,(1.,.66,.52),spread=math.radians(34)); ar((-7.,21.,-3.),hc,1.4,420*k,(1.,.30,.12),spread=math.radians(40)) # the claw
