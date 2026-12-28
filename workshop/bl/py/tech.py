# circuits as a height map: lines with 45 degree bends that end in rings; no line crosses another
import numpy as np, sys
from PIL import Image, ImageDraw, ImageFilter
def circuit(f,w=2048,h=1024,g=40,lw=13,seed=4,n=70,prev=None):
    r=np.random.RandomState(seed); nx,ny=w//g,h//g; occ=np.zeros((ny+2,nx+2),bool); im=Image.new('L',(w,h),0); d=ImageDraw.Draw(im); D=[(1,0),(1,1),(0,1),(-1,1),(-1,0),(-1,-1),(0,-1),(1,-1)]
    for _ in range(n*12):
        x,y=r.randint(1,nx),r.randint(1,ny)
        if occ[y,x]: continue
        k=r.choice([0,2,2,4,6]); P=[(x,y)]; L=r.randint(4,16); q={(x,y)}
        for i in range(L):
            if r.rand()<.28: k=(k+r.choice([-1,1]))%8
            a,b=x+D[k][0],y+D[k][1]
            if a<1 or b<1 or a>=nx or b>=ny or occ[b,a] or (a,b) in q: break
            if k%2 and (occ[y,a] and occ[b,x]): break
            x,y=a,b; P.append((x,y)); q.add((x,y))
        if len(P)<4: continue
        for a,b in q: occ[b,a]=True
        S=[(a*g,b*g) for a,b in P]; d.line(S,fill=255,width=lw,joint='curve')
        for (a,b),big in ((S[0],r.rand()<.5),(S[-1],True)):
            R=g*.36 if big else lw*.8; d.ellipse([a-R,b-R,a+R,b+R],fill=255); 
            if big: d.ellipse([a-R*.42,b-R*.42,a+R*.42,b+R*.42],fill=0)
    a=np.array(im.filter(ImageFilter.GaussianBlur(2.2)))
    with open(f,'wb') as o: np.array([w,h],np.int32).tofile(o); a.tofile(o)
    if prev: Image.fromarray(a).resize((w//2,h//2)).save(prev)
circuit('../cc/circ.tex',g=64,lw=21,n=60,prev='../circ.png')
