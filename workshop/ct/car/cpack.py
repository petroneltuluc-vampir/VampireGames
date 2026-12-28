# all cars on one picture: unfold, pack, and list what has to be painted ->  low/all.npz
import sys,os,time,numpy as np,xatlas; D=os.path.dirname(os.path.abspath(__file__))+'/'; T0=time.time()
RES=2048; NAMES='city sedan pickup hearse ambu bus'.split()
DENS=dict(city=1.,sedan=1.,pickup=.86,hearse=.90,ambu=.66,bus=.46); LOD=(1.,.52,.24); WH=dict(city=1.05,sedan=1.05,pickup=.9,hearse=.95,ambu=.8,bus=.72)
def vn(V,F): # soft normals, straight ahead at the mirror line
    n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); N=np.zeros_like(V)
    for k in range(3):
        a=V[F[:,(k+1)%3]]-V[F[:,k]]; b=V[F[:,(k+2)%3]]-V[F[:,k]]; w=np.arccos(np.clip((a*b).sum(1)/(np.linalg.norm(a,axis=1)*np.linalg.norm(b,axis=1)+1e-12),-1,1)); np.add.at(N,F[:,k],n/(np.linalg.norm(n,axis=1)[:,None]+1e-12)*w[:,None])
    N[np.abs(V[:,0])<1e-6,0]=0; return N/(np.linalg.norm(N,axis=1)[:,None]+1e-12)
M=[] # name, positions, triangles, scale
for n in NAMES:
    d=np.load(D+'low/'+n+'.npz')
    for k in range(3): M.append((n+str(k),d[f'V{k}'],d[f'F{k}'],DENS[n]*LOD[k]))
    z,R,w,x,ty=[float(q) for q in open(D+n+'.info').readline().split()]
    Q=np.array([[0,-R,-R],[0,-R,R],[0,R,R],[0,R,-R]])*1.02; M.append((n+'w',Q,np.array([[0,2,1],[0,3,2]]),WH[n])) # the face of the wheel, seen from outside (+x)
    l=2*np.pi*R/6; M.append((n+'t',np.array([[0,0,0],[l,0,0],[l,w,0],[0,w,0]]),np.array([[0,1,2],[0,2,3]]),WH[n]*.62))
M.append(('sign',np.array([[0,0,0],[1.60,0,0],[1.60,1.20,0],[0,1.20,0]]),np.array([[0,1,2],[0,2,3]]),1.5)) # number plates and writing
def atlas(t=None):
    at=xatlas.Atlas()
    for n,V,F,s in M: at.add_mesh((V*s).astype(np.float32),F.astype(np.uint32))
    co=xatlas.ChartOptions(); co.max_cost=2.2; co.max_iterations=2; co.normal_deviation_weight=1.6; co.roundness_weight=.01; co.straightness_weight=6.; po=xatlas.PackOptions(); po.padding=3; po.resolution=RES; po.bruteForce=t is None; po.rotate_charts=True; po.bilinear=True; po.texels_per_unit=t or 1.; at.generate(co,po); return at
if __name__=='__main__':
    lo,hi=100.,320.
    for i in range(7):
        t=(lo*hi)**.5; a=atlas(t); ok=a.atlas_count==1 and a.width<=RES and a.height<=RES; print('%.0f %s %dx%d x%d %.1fs'%(t,ok,a.width,a.height,a.atlas_count,time.time()-T0),flush=True)
        if ok: lo=t; at=a
        else: hi=t
    print('points per metre',round(lo),'pieces',at.chart_count,'used %.0f%%'%(100*np.mean(at.utilization)),'%.1fs'%(time.time()-T0)); O=dict(density=lo)
    for i,(n,V,F,s) in enumerate(M):
        vm,ix,uv=at[i]; uv=uv*np.array([at.width,at.height])/RES if uv.max()<=1.001 else uv/RES; O[n+'.P']=V[vm]; O[n+'.N']=vn(V,F)[vm]; O[n+'.U']=uv; O[n+'.F']=ix.reshape(-1,3).astype(np.int32)
    np.savez(D+'low/all.npz',**O); print({n:len(O[n+'.P']) for n in [m[0] for m in M]})
