# quick look: prev.py who cell views(front:yaw,bust:yaw..) [w] [spp] ; pictures go to tmp/p-<who>-<i>.png, joined to tmp/p-<who>.png
import sys,importlib; sys.path.insert(0,'.')
from fig import *
from PIL import Image
who,cell,views=sys.argv[1],float(sys.argv[2]),sys.argv[3].split(','); W_=int(sys.argv[4]) if len(sys.argv)>4 else 520; SP=int(sys.argv[5]) if len(sys.argv)>5 else 12; T0=time.time()
mod=importlib.import_module('figs_'+who); reset(64,64,4); f=mod.build()
if 'nosculpt' not in sys.argv: f.sculpt(mod.PROG if hasattr(mod,'PROG') else who,cell,who+'_p')
mod.mats_(f); 
if hasattr(mod,'sheets'): mod.sheets(f)
P={}; exec('P='+(os.environ.get('POSE') or 'getattr(mod,"POSE",{})')); f.pose(P); f.cloth(1); f.parts(who+'_p')
if 'nohead' in sys.argv: o=f.put('body',f.b.V,f.b.F,G('sk').out(G('sk').pbr(base=(.5,.36,.30),rough=.5)) if 0 else (lambda g:g.out(g.pbr(base=(.5,.36,.30),rough=.5)))(G('sk')),f.b.WT,sub=1)
else: mod.head(f,float(os.environ.get('HQ','.12')))
print('scene %.1f'%(time.time()-T0),flush=True); ims=[]
for i,v in enumerate(views):
    a=v.split(':'); what=a[0]; yaw=float(a[1]) if len(a)>1 else 0.; fl='%sp-%s-%d.png'%(TMP,who,i); full=what in('front','legs'); shoot(fl,what,yaw,W_,int(W_*(1.42 if full else 1.2)),SP); im=Image.open(fl).convert('RGBA'); b=Image.new('RGBA',im.size,(46,48,58,255)); b.alpha_composite(im); ims.append(b.convert('RGB'))
H=max(i.height for i in ims); o=Image.new('RGB',(sum(i.width for i in ims),H),(46,48,58)); x=0
for i in ims: o.paste(i,(x,0)); x+=i.width
o.save(TMP+'p-%s.png'%who); print('done %.1f'%(time.time()-T0))
