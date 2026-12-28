# the hero for the title picture: title.py out.png width height samples hairdensity ; posed, transparent background
import sys; sys.path.insert(0,'.')
from fig import *
import figs_met as mod
OUTF,W_,H_,SP,HQ=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); T0=time.time(); CELL=float(os.environ.get('CELL','.05'))
mod.CURL=eval(os.environ.get('CURL','[.16,.27,.27,.30,.35]')); mod.SPREAD=float(os.environ.get('SPREAD','.27')); os.environ['CLAW']='1.45'
nz=lambda v:np.asarray(v,float)/np.linalg.norm(v)
def swing(a,b): a,b=nz(a),nz(b); v=np.cross(a,b); c=a@b; s=np.linalg.norm(v); return np.eye(3) if s<1e-8 else axis(v/s,math.atan2(s,c))
def frame(d,n): d=nz(d); n=nz(n-np.dot(n,d)*d); return np.stack([d,n,np.cross(d,n)],1)
def gpose(f,G,move=(0,0,0)):
    par=PP.J['parent']; J=f.b.J; T=[None]*len(BN)
    for i,n in enumerate(BN):
        a=np.asarray(J.get(n,f.b.RB[n]),float); P=np.eye(4) if par[i]<0 else T[par[i]]; o=P[:3,:3]@a+P[:3,3]; R=G[n](P[:3,:3]) if n in G else P[:3,:3]; M=np.eye(4); M[:3,:3]=R; M[:3,3]=o-R@a; T[i]=M
    f.T=np.array(T); f.T[:,:3,3]+=np.asarray(move,float); f.posed=True
def arm(f,sd,up,fore,hd,back,twist=.6):
    "goal directions: upper arm, forearm, fingers, back of the hand"
    J=f.b.J; l=sd.lower(); S_,E_,W0=[np.asarray(J[sd+k]) for k in('_UpperArm','_Forearm','_Hand')]; w=f.b.h.center('joint-%s-hand'%l); i2,i5,i3=[f.fing(k,1,l) for k in(2,5,3)]; sg=1 if sd=='L' else -1; b0=np.cross(i2-w,i5-w)*sg; Gh=frame(hd,np.asarray(back,float))@frame(i3-w,b0).T; r1=E_-S_; r2=W0-E_
    def ga(P): return swing(P@r1,up)@P
    def gf(P): A=swing(P@r2,fore)@P; B=swing(Gh@r2,fore)@Gh; D=B@A.T; t=nz(fore); x=nz(np.cross(t,[.3,.9,.2])); y=np.cross(t,x); q=D@x; return axis(t,math.atan2(q@y,q@x)*twist)@A
    return {sd+'_UpperArm':ga,sd+'_Forearm':gf,sd+'_Hand':lambda P:Gh}
if os.environ.get('KEEP'): Fig.sculpt=lambda s,*a,**q:None # the sculpt of the last run
reset(W_,H_,SP); f=mod.build(); f.gaze=(0,15.4,60.); f.sculpt('me',CELL,'met_p'); mod.mats_(f); mod.sheets(f)
exec(open('titlepose.py').read())
if os.environ.get('HAND'): exec(os.environ['HAND'])
gpose(f,G); f.cloth(1); f.parts('met_p')
exec(CAMX) if 'CAMX' in dir() else None; _T=f.T[BN.index('Head')]; _c=np.array([c[0]+OFF[0],c[1]+OFF[1],c[2]+DIST]); f.gaze=tuple(_T[:3,:3].T@(_c+np.array([.1,.35,0])-_T[:3,3])); print('gaze',np.round(f.gaze,2)); mod.head(f,HQ); print('scene %.1f'%(time.time()-T0),flush=True)
s=bpy.context.scene; s.render.resolution_x=W_; s.render.resolution_y=H_; s.cycles.samples=SP
hc=(f.T[BN.index('R_Hand')][:3,:3]@np.asarray(f.b.J['R_Hand'],float)+f.T[BN.index('R_Hand')][:3,3]); print('hand',hc.round(2))
OFF=(0,0); exec(open('titlecam.py').read())
if 'CAMX' in dir(): exec(CAMX)
from passes import render2
camera(c,HH,dist=DIST,off=OFF); render2(OUTF); import resource; print('done %.1f, memory %.1f GB'%(time.time()-T0,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6))
