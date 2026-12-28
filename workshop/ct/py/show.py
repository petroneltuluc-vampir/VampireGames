# show.py out.jpg cell... : colour, relief, glass of rendered cells side by side
import sys,numpy as np; from PIL import Image
S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/ct/'; out=sys.argv[1]; R=[]
def srgb(x): x=np.clip(x,0,1); return np.where(x<.0031308,x*12.92,1.055*x**(1/2.4)-.055)
for n in sys.argv[2:]:
    d=np.load(S+'cells/'+n+'.npz'); a=d['alb'].astype(np.float32); N=d['nor'].astype(np.float32); m=d['msc'].astype(np.float32); z=d['dep'].astype(np.float32)[...,0]
    ao=m[...,1:2]; L=np.array([-.5,.55,.67]); sh=np.clip((N*L).sum(-1,keepdims=True),0,1)*1.15+.35; lit=srgb(a*ao*sh*1.3); col=srgb(a*(.35+.65*ao)*1.0); zz=np.clip((z+.3)/.6,0,1)[...,None].repeat(3,-1)
    R.append(np.concatenate([col,lit,srgb(np.stack([m[...,0],m[...,1],m[...,2]],-1)),zz],1))
w=max(r.shape[1] for r in R); im=np.concatenate([np.pad(r,((0,8),(0,w-r.shape[1]),(0,0))) for r in R],0); im=Image.fromarray((im*255).astype(np.uint8)); k=min(1.,2000/max(im.size)); im.resize((int(im.width*k),int(im.height*k)),Image.LANCZOS).save(out,quality=92); print(im.size)
