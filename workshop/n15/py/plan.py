# draws some of the found courses with the bends along the way
import pickle,numpy as np,sys
from PIL import Image,ImageDraw
sys.argv=[sys.argv[0]]
exec(open('course.py').read().split('N=0')[0])
L=[]
for k in (1,2,3): L+=[(k,i,b) for i,b in enumerate(pickle.load(open(f'course{k}.pkl','rb')))]
pickW=[(1,0),(1,2),(1,5),(2,0),(2,2),(2,4),(3,1),(3,5)]
W=Image.new('RGB',(4*400,2*560),'white'); d=ImageDraw.Draw(W); q=0
for k,i,b in L:
    if (k,i) not in pickW: continue
    x,z,Ln=path(b[5],b[6],b[7]); ox=(q%4)*400+200; oy=(q//4)*560+200; q+=1
    c=curv(x,z); pts=[(ox+a*.5,oy+e*.5) for a,e in zip(x,z)]; d.line(pts+[pts[0]],fill=(90,60,40),width=8); d.line(pts+[pts[0]],fill=(240,220,190),width=4)
    for s in range(0,len(x),100): d.text((ox+x[s]*.5+4,oy+z[s]*.5),str(s),fill=(0,0,200))
    cs=np.concatenate([[0],np.cumsum(np.abs(np.concatenate([c,c])))]); n=len(x)
    base=oy+300
    for s in range(0,n,5):
        X=ox-190+s*380/n; d.line([(X,base),(X,base-c[s]*2200)],fill=(200,60,40) if abs(c[s])>1/60 else (60,120,60))
    for s in range(0,n,200): d.text((ox-190+s*380/n,base+48),str(s),fill=(0,0,0))
    d.text((ox-190,oy-196),f'{k}/{i} L{n} tight {b[3]:.0f} m',fill=(0,0,0))
W.save('../plan.png')
