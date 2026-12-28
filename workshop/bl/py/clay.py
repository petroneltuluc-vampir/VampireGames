import sys; sys.path.insert(0,'.')
from studio import *
import mh
from PIL import Image
def rotY(P,a,c=(0,0,.35)): c=np.array(c); q=P-c; s,k=math.sin(a),math.cos(a); return np.stack([q[:,0]*k+q[:,2]*s,q[:,1],-q[:,0]*s+q[:,2]*k],1)+c
def clay(variants,out,W=300,spp=20,yaws=(.0,.55),H=3.0,cy=8.05,eyes=True):
    ims=[]
    for name,h in variants:
        for yaw in yaws:
            reset(W,W*5//4,spp,exposure=.0); V,F,ids,fi=h.part('body'); keep=V[:,1]>6.2; fk=keep[F].all(1); used=np.unique(F[fk]); re=-np.ones(len(V),int); re[used]=np.arange(len(used)); 
            g=G('clay'); g.out(g.pbr(base=(.42,.33,.29),rough=.5,spec=.4)); mesh('h',rotY(V[used],yaw),re[F[fk]],g.mat,sub=2)
            if eyes:
                for s in 'lr':
                    v=h.V[h.verts(f'helper-{s}-eye')]; ce=(v.min(0)+v.max(0))/2; R=(v[:,0].max()-v[:,0].min())/2; ce[2]=v[:,2].max()-R*1.02; q=rotY(ce[None],yaw)[0]; eye(q,R,rotY(np.array([[0,8.2,14.]]),yaw)[0] if yaw==0 else rotY(ce[None]+np.array([[0,0,9.]]),yaw)[0],rgb('b0101a'))
            area((-4,11,7),(0,8,.5),3,650,(1,.95,.9)); area((6,8,5),(0,8,.5),5,130,(.7,.8,1.)); area((4,9.5,-5),(0,8,.5),3,700); area((-5,9,-5),(0,8,.5),3,400); world(k=1.); camera([0,cy,.6],H); render('/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/bl/_c.png')
            im=Image.open('/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/bl/_c.png').convert('RGBA'); bg=Image.new('RGBA',im.size,'#5b6c86'); bg.alpha_composite(im); ims.append(bg.convert('RGB'))
    n=len(yaws); S=Image.new('RGB',(W*min(len(ims),6),W*5//4*((len(ims)+5)//6)))
    for i,m in enumerate(ims): S.paste(m,(i%6*W,i//6*W*5//4))
    S.save(out)
