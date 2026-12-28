import sys; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; src=open(S+'film/py/cape2.py').read(); src=src.replace("np.save(S+'film/d/cape.npy',R[PRE:].astype(np.float32))","None"); exec(compile(src,'c','exec'))
from PIL import Image,ImageDraw; FR=[int(a) for a in sys.argv[2:]]; W=300; o=Image.new('RGB',(W*len(FR),2*360),(16,16,22)); d=ImageDraw.Draw(o)
for k,f in enumerate(FR):
    i=f+PRE; P=out[i].reshape(nv,nu,3)
    for row,(ax,sg,off) in enumerate(((2,1,110),(0,1,150))):
        X_=lambda p:(W*k+off+sg*p[...,ax]*20,360*row+350-p[...,1]*20)
        for V,cl in((BV[i],(90,90,110)),(SK[0][0][i],(150,70,70)),(SK[1][0][i],(70,130,90))):
            a,b=X_(V)
            for q in range(0,len(a),2): o.putpixel((int(np.clip(a[q],0,o.width-1)),int(np.clip(b[q],0,o.height-1))),cl)
        for j in range(0,nu,10): a,b=X_(P[:,j]); d.line(list(zip(a,b)),fill=(255,210,90) if j==30 else (170,130,60))
        for j in range(0,nv,12): a,b=X_(P[j]); d.line(list(zip(a,b)),fill=(120,160,255))
    d.text((W*k+6,4),'frame %d'%f,fill=(255,255,255))
o.save(sys.argv[1])
