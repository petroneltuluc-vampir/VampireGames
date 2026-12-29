import pickle,numpy as np; from PIL import Image,ImageDraw
i=np.arange(2970); W=np.interp(i,[0,40,72,300,345,378,452,490,560,650,742,830,1430,1474,1556,1690,1730,1775,1805,1880,1930,2300,2390,2490,2576,2700,2742,2935,2970],[25,21,12.5,13,13,27,25,12,12,30,30,13,13,18,20,20,13,13,28,28,13,13,30,30,13,14,28,28,25])
L=[(k,j,b) for k in (1,2,3,4) for j,b in enumerate(pickle.load(open(f'f{k}.pkl','rb'))[0][:3])]
T=440; im=Image.new('RGB',(T*4,T*3),'#f4e6d0'); d=ImageDraw.Draw(im)
for n,(k,j,b) in enumerate(L):
    ox,oy=T*(n%4)+T/2,T*(n//4)+T/2; x,z=b[4],b[5]; s=T/1000
    for a in range(0,2970,6):
        w=W[a]; c='#7a7ac8'
        if 596<=a<796 or 2342<=a<2542: c='#c06030'
        if 324<=a<346 or 1426<=a<1448 or 1745<=a<1775 or 2680<=a<2704: c='#d8c020'
        r=w*s; d.ellipse([ox+x[a]*s-r,oy+z[a]*s-r,ox+x[a]*s+r,oy+z[a]*s+r],fill=c)
    d.ellipse([ox+x[0]*s-4,oy+z[0]*s-4,ox+x[0]*s+4,oy+z[0]*s+4],fill='#000'); d.text((ox-T/2+6,oy-T/2+6),f'{k}.{j} score {b[0]:.1f} room {b[1]:.0f} size {b[2]:.0f}',fill='#000')
    for a in range(200,2970,400): d.text((ox+x[a]*s,oy+z[a]*s),str(a),fill='#fff')
im.save('maps.png')
