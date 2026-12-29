import json,sys,numpy as np; from PIL import Image,ImageDraw
o=json.load(open(sys.argv[1])); n=o['LOOP']; X=np.array(o['X']); Z=np.array(o['Z']); s=2.0; W=1240; im=Image.new('RGB',(W,W),'#f4e6d0'); d=ImageDraw.Draw(im)
P=lambda x,z:(W/2+x*1.1,W/2+z*1.1)
TX=np.roll(X,-1)-np.roll(X,1); TZ=np.roll(Z,-1)-np.roll(Z,1); l=np.hypot(TX,TZ); TX/=l; TZ/=l
for i in range(0,n,2):
    for w,c in ((o['stepL'][i],'#d8a070'),):
        a=P(X[i]+TZ[i]*(o['stepL'][i]+13),Z[i]-TX[i]*(o['stepL'][i]+13)); b=P(X[i]-TZ[i]*(o['stepR'][i]+13),Z[i]+TX[i]*(o['stepR'][i]+13)); d.line([a,b],fill='#e0b48a',width=4)
for i in range(0,n,1):
    a=P(X[i]+TZ[i]*o['WL'][i],Z[i]-TX[i]*o['WL'][i]); b=P(X[i]-TZ[i]*o['WR'][i],Z[i]+TX[i]*o['WR'][i]); h=o['H'][i]; g=int(np.clip(120+h*6,40,255)); d.line([a,b],fill=(g,g,255-g//2),width=3)
for i in range(0,n,50): d.text(P(X[i],Z[i]),str(i),fill='#000')
im.save(sys.argv[2])
