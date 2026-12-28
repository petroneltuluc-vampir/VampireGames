# quick pose test with the light copy: posel.py out.png W H
import sys; sys.path.insert(0,'.')
from fig import *
import importlib, texp
OUTF,W_,H_=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); T0=time.time(); src=open('title.py').read(); i=src.index("nz=lambda"); j=src.index("reset(W_,H_,SP)"); exec(src[i:j])
import figs_met as mod
mod.CURL=[.30,.52,.55,.60,.66]; mod.SPREAD=.17
reset(W_,H_,6); f=Fig('met',__import__('faces').vlad(2),'m',curl=mod.CURL,spread=mod.SPREAD,headk=1.04,shape=slim(waist=.13,belly=.20,chest=.03))
z=np.load(OUT+'me.low.npz'); P=z['P']*10; W=np.zeros((len(P),len(BN)),np.float32); [np.add.at(W,(np.arange(len(P)),z['B'][:,k]),z['W'][:,k]) for k in range(3)]
from lib import G as GN
VAR=open('titlepose.py').read().split('#----\n'); cam=open('titlecam.py').read(); from PIL import Image; ims=[]
for vi,v_ in enumerate(VAR):
    reset(W_,H_,6); exec(v_); gpose(f,G); Q=np.einsum('ni,ijk,nk->nj',W,f.T[:,:3,:4],np.concatenate([P,np.ones((len(P),1))],1))
    g=GN('t'); t=g.n('ShaderNodeTexImage',Vector=g.n('ShaderNodeUVMap',{'uv_map':'uv'}).outputs[0]); t.image=bpy.data.images.load(os.path.abspath(OUT+'me-c.png')); t.image.alpha_mode='CHANNEL_PACKED'; m=g.out(g.pbr(base=t.outputs[0],rough=.6)); U=z['U']; F=z['F']; o_=mesh('low',Q,F,m,uv=U[F.ravel()])
    OFF=(0,0); exec(cam); exec(CAMX) if 'CAMX' in dir() else 0; camera(c,HH,dist=DIST,off=OFF); fl=OUTF[:-4]+'-%d.png'%vi; render(fl,bloom=0.); im=Image.open(fl).convert('RGBA'); b=Image.new('RGBA',im.size,(70,40,50,255)); b.alpha_composite(im); ims.append(b.convert('RGB'))
o=Image.new('RGB',(W_*2,H_*((len(ims)+1)//2)))
for i,x in enumerate(ims): o.paste(x,(i%2*W_,i//2*H_))
o.save(OUTF); print('done %.1f'%(time.time()-T0))
