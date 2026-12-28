# lying in the ambulance: what he sees when he opens his eyes. wake.py out.png size samples [threads] ; env CLAY=1 quick look, HQ
import sys,importlib.util; sys.path.insert(0,'.'); sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/n12/py')
from fig import *
import figs_scrubs as mod, bag5; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'
sp=importlib.util.spec_from_file_location('ikit',S+'n11/it/py/kit.py'); K=importlib.util.module_from_spec(sp); sp.loader.exec_module(K)
from passes import render2
OUTF,PX,SP=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); TH=int(sys.argv[4]) if len(sys.argv)>4 else 0; T0=time.time(); CLAY=os.environ.get('CLAY'); nz=lambda v:np.asarray(v,float)/np.linalg.norm(v)
RX=lambda a:rotv([1,0,0],a); RY=lambda a:rotv([0,1,0],a); RZ=lambda a:rotv([0,0,1],a)
def swing(a,b): a,b=nz(a),nz(b); v=np.cross(a,b); c=a@b; s=np.linalg.norm(v); return np.eye(3) if s<1e-8 else axis(v/s,math.atan2(s,c))
def frame(d,n): d=nz(d); n=nz(n-np.dot(n,d)*d); return np.stack([d,n,np.cross(d,n)],1)
def gpose(f,G,move=(0,0,0)):
    par=PP.J['parent']; J=f.b.J; T=[None]*len(BN)
    for i,n in enumerate(BN): a=np.asarray(J.get(n,f.b.RB[n]),float); P=np.eye(4) if par[i]<0 else T[par[i]]; o=P[:3,:3]@a+P[:3,3]; R=G[n](P[:3,:3]) if n in G else P[:3,:3]; M=np.eye(4); M[:3,:3]=R; M[:3,3]=o-R@a; T[i]=M
    f.T=np.array(T); f.T[:,:3,3]+=np.asarray(move,float); f.posed=True
def arm(f,sd,up,fore,hd,back,twist=.6):
    J=f.b.J; l=sd.lower(); S_,E_,W0=[np.asarray(J[sd+k]) for k in('_UpperArm','_Forearm','_Hand')]; w=f.b.h.center('joint-%s-hand'%l); i2,i5,i3=[f.fing(k,1,l) for k in(2,5,3)]; sg=1 if sd=='L' else -1; b0=np.cross(i2-w,i5-w)*sg; Gh=frame(hd,np.asarray(back,float))@frame(i3-w,b0).T; r1=E_-S_; r2=W0-E_
    def ga(P): return swing(P@r1,up)@P
    def gf(P): A=swing(P@r2,fore)@P; B=swing(Gh@r2,fore)@Gh; D=B@A.T; t=nz(fore); x=nz(np.cross(t,[.3,.9,.2])); y=np.cross(t,x); q=D@x; return axis(t,math.atan2(q@y,q@x)*twist)@A
    return {sd+'_UpperArm':ga,sd+'_Forearm':gf,sd+'_Hand':lambda P:Gh}
Fig.sculpt=lambda s,*a,**q:None # the sculpt is there already
reset(PX,PX,SP,exposure=.35,threads=TH); f=mod.build(); mod.mats_(f); mod.sheets(f); J=f.b.J
LEAN=-50.
def leg(sd,th,ca,out):
    k=np.asarray(J[sd+'_Calf'],float)-np.asarray(J[sd+'_Thigh'],float); a=np.asarray(J[sd+'_Foot'],float)-np.asarray(J[sd+'_Calf'],float); return {sd+'_Thigh':lambda P:swing(P@k,th)@P,sd+'_Calf':lambda P:swing(P@a,ca)@P,sd+'_Foot':lambda P:RZ(out)@RX(-26)@P}
Gp={'Root':lambda P:RY(180)@RX(LEAN)@P,'Pelvis':lambda P:P}
Gp.update(leg('L',(-.20,.045,-1),(-.05,-.07,-1),24)); Gp.update(leg('R',(.17,.10,-1),(.09,-.13,-1),-19))
BAGP=(-.86,-.30,-5.95)
Gp.update(arm(f,'L',(-.42,-.36,-.83),(.30,.72,-.62),(.27,.96,-.02),(-.40,.10,.90)))
Gp.update(arm(f,'R',(.20,-.62,-.76),(-.55,.10,-.83),(-.62,-.10,-.78),(.28,.93,-.10)))
gpose(f,Gp); h=BI['Head']; eye=f.hv.T(np.array([[0,8.13,1.1]]))[0]; e=f.T[h][:3,:3]@eye+f.T[h][:3,3]; f.T[:,:3,3]-=e; at_=lambda n:(f.T[BI[n]][:3,:3]@np.asarray(J.get(n,f.b.RB[n]),float)+f.T[BI[n]][:3,3])
for n in('Root','L_UpperArm','L_Forearm','L_Hand','R_Forearm','R_Hand','L_Calf','L_Foot','R_Foot'): print(n,at_(n).round(2))
f.cloth(1); f.parts('scrubs_h')
s=f.port(1); b=s.b; b.grid(); b.with_dress(f.full) if getattr(f,'full',None) is not None else 0
sk=skin_mat('skin',rgb('9c6a62'),veins=.28,mottle=.70,lines=.32,lipgloss=.42,pores=.62); skinpart(f,sk,rgb('dac6ba'),only=lambda V:((np.abs(V[:,0])>2.0)&(V[:,1]<14.2))|((V[:,1]<14.75)&(V[:,1]>12.)&(V[:,2]>.0)),flush=.28,flushcol=rgb('b8706a'))
print('figure %.1f'%(time.time()-T0),flush=True)
exec(open(S+'n12/py/room.py').read())
c=bpy.data.cameras.new('cam'); o=bpy.data.objects.new('cam',c); bpy.context.collection.objects.link(o); c.sensor_fit='VERTICAL'; c.sensor_height=24; c.lens=24/(2*math.tan(math.radians(FOV/2))); look_at(o,(0,0,0),(0,math.tan(math.radians(PITCH)),-1)); c.clip_start=.35; c.clip_end=200; bpy.context.scene.camera=o
[setattr(o,'pass_index',900+i if o.get('noink') else i+1) for i,o in enumerate(bpy.context.scene.objects)]
print('scene %.1f'%(time.time()-T0),flush=True); render2(OUTF); print('done %.1f'%(time.time()-T0))
