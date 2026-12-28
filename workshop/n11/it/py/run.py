# renders things: run.py [-px N] [-spp N] [-t threads] name name ...
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); A=sys.argv[1:]; opt=lambda k,d:(lambda i:(A.pop(i),int(A.pop(i)))[1])(A.index(k)) if k in A else d
px=opt('-px',512); spp=opt('-spp',36); th=opt('-t',0)
import th1; from kit import *; import post
T=dict(th1.T)
for m in('th2','th3','th4','th5'):
    try: T.update(__import__(m).T)
    except ModuleNotFoundError as e:
        if e.name!=m: raise
from passes import render2; O=S+'n11/it/out/'; KEEP_=('Depth','Normal','Diffuse_Color','Glossy_Color','Emission','Object_Index','Diffuse_Direct','Diffuse_Indirect','Glossy_Direct')
open(O+'paper.txt','w').write(' '.join(k for k in T if T[k][2]))
def one(n):
    f,cam,paper,k=T[n]; t=time.time(); begin(px,spp,th); f(); [setattr(o,'pass_index',900+i if o.get('noink') else i+1) for i,o in enumerate(bpy.context.scene.objects)]; stage(**cam,**({'side':'#fff1e0','cool':'#b9a8ff'} if paper else {}),**k); q=os.dup(1); null=os.open(os.devnull,os.O_WRONLY); sys.stdout.flush(); os.dup2(null,1); p=O+n+'.png'
    try: render2(p)
    finally: sys.stdout.flush(); os.dup2(q,1); os.close(null); os.close(q)
    im=post.load(p); z=np.load(p[:-4]+'.npz'); post.save(post.real(im),O+n+'.r.webp'); post.save(post.comic(im,z,paper),O+n+'.c.webp'); np.savez(p[:-4]+'.npz',**{k:z[k][...,:3].astype(np.float16) if k!='Depth' else z[k] for k in KEEP_ if k in z.files}); print(n,'%.1fs'%(time.time()-t),os.path.getsize(O+n+'.r.webp'),os.path.getsize(O+n+'.c.webp'),flush=True)

import traceback
for n in A or list(T):
    try: one(n)
    except Exception: print('FAILED',n,traceback.format_exc()[-700:],flush=True)
