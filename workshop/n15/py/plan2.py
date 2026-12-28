import pickle,numpy as np
from PIL import Image,ImageDraw
L=[]
for k in (1,2,3):
    try: L+=[(k,i,b) for i,b in enumerate(pickle.load(open(f'c2_{k}.pkl','rb')))]
    except Exception as e: print(e)
L.sort(key=lambda t:-t[2][0]); L=L[:8]
W=Image.new('RGB',(4*400,2*520),'white'); d=ImageDraw.Draw(W)
for q,(k,i,b) in enumerate(L):
    x,z,c,T=b[5],b[6],b[7],b[8]; ox=(q%4)*400+200; oy=(q//4)*520+200; pts=[(ox+a*.52,oy+e*.52) for a,e in zip(x,z)]; d.line(pts+[pts[0]],fill=(90,60,40),width=9); d.line(pts+[pts[0]],fill=(240,220,190),width=5)
    for t in T: d.line(pts[t:t+90],fill=(220,40,40),width=5); d.ellipse([pts[t][0]-4,pts[t][1]-4,pts[t][0]+4,pts[t][1]+4],fill=(120,0,0))
    d.ellipse([pts[0][0]-5,pts[0][1]-5,pts[0][0]+5,pts[0][1]+5],fill=(0,160,0))
    for s in range(0,len(x),100): d.text((pts[s][0]+5,pts[s][1]),str(s),fill=(0,0,200))
    n=len(x); base=oy+262
    for s in range(0,n,5): X=ox-190+s*380/n; d.line([(X,base),(X,base-c[s]*1800)],fill=(200,60,40) if abs(c[s])>1/50 else (60,120,60))
    d.text((ox-190,oy-196),f'{k}/{i} L{n} tight {b[3]:.0f} m, {b[1]:.1f} rad, lips {T}',fill=(0,0,0))
W.save('../plan2.png')
