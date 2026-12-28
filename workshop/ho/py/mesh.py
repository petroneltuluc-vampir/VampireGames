# plan -> corners, faces, places in the light map.  mesh.py no [size of the light map]  -> d/h<no>.npz + .pkl
import sys,time,pickle; no=int(sys.argv[1]); LMS=int(sys.argv[2]) if len(sys.argv)>2 else 2048; from plan import *; import xatlas
t0=time.time(); s=[storey1,storey2,storey3][no-1](); s.build(); D=S+'ho/d/'; os.makedirs(D,exist_ok=True)
rooms=list(s.R); P=[];N=[];U=[];C=[];M=[];I=[];PI_=[]; nv=0; dens=[]
def dn(p): # small things need fewer light points
    V=p['V']; e=(V.max(0)-V.min(0)); m=e.max(); a=np.sort(e)[-2]
    if p['glow']>0 and p['b']&2: return .25
    if m<.05: return .16
    if m<.16: return .28
    if m<.45: return .44
    if m<1.3: return .66 if a>.12 else .52
    return .92 if a>.6 else .84 if a>.10 else .66
for p in s.P:
    V=p['V']; F=p['F']; n=[normal(V,f) for f in F]; L=[np.linalg.norm(q) for q in n]; ok=[i for i in range(len(F)) if L[i]>1e-9]
    if not ok: continue
    nu=[n[i]/max(L[i],1e-12) for i in range(len(F))]; key=[tuple(q) for q in np.round(V*4000).astype(int)]; ids={}; vid=[ids.setdefault(q,len(ids)) for q in key]; adj={}
    for i in ok:
        for v in F[i]: adj.setdefault(vid[v],[]).append(i)
    cc=math.cos(math.radians(p['crease'])); loc={}; col=np.clip(p['t'],0,4.); d=dn(p)
    for i in ok:
        f=F[i]; b=[]
        for j,v in enumerate(f):
            m=np.zeros(3); 
            for a in adj[vid[v]]:
                if nu[a]@nu[i]>cc: m+=n[a]
            m=m/(np.linalg.norm(m)+1e-12); uv=p['UV'][i][j]; k=(vid[v],*np.round(m*100).astype(int),*np.round(uv*2048).astype(int))
            if k not in loc: loc[k]=nv; nv+=1; P.append(V[v]); N.append(m); U.append(uv); C.append((*col,p['glow'])); M.append((p['lay'],p['b']&7,rooms.index(p['room']))); dens.append(d); PI_.append(len(I))
            b.append(loc[k])
        for j in range(1,len(b)-1): I.append((b[0],b[j],b[j+1]))
P=np.array(P,np.float32);N=np.array(N,np.float32);U=np.array(U,np.float32);C=np.array(C,np.float32);M=np.array(M,np.int32);I=np.array(I,np.uint32);dens=np.array(dens,np.float32)
a=np.linalg.norm(np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]),axis=1); I=I[a>1e-7]; print(no,'corners',len(P),'triangles',len(I),'area',round(a.sum()/2),'%.0fs'%(time.time()-t0),flush=True)
# keep the picture places small: whole steps do not change a repeated picture
rep=np.array([LAY[l] not in('pics1','pics2','bits','bits2','doors') for l in range(len(LAY))]); 
# ---- places in the light map: every density is its own group, scaled before unfolding
at=xatlas.Atlas(); G=[]
for d in np.unique(dens):
    f=dens[I[:,0]]==d; J=I[f]; u,inv=np.unique(J,return_inverse=True); at.add_mesh(P[u]*d,inv.reshape(-1,3).astype(np.uint32)); G.append((d,u))
co=xatlas.ChartOptions(); co.max_iterations=1; co.max_cost=3.; co.normal_deviation_weight=2.; po=xatlas.PackOptions(); po.padding=2; po.bilinear=True; po.resolution=LMS; po.bruteForce=False; po.create_image=False; po.rotate_charts=True
lo,hi,best=6.,40.,None
at.compute_charts(co) if hasattr(at,'compute_charts') else None
tpu=(LMS*LMS*.62/(a.sum()/2*.70))**.5
for it in range(9):
    po.texels_per_unit=tpu; at.generate(co,po) if it==0 or not hasattr(at,'pack_charts') else at.pack_charts(po); ok=at.atlas_count==1; print('  %.1f points per metre, sheets %d, filled %.2f'%(tpu,at.atlas_count,at.utilization if not hasattr(at.utilization,'__len__') else 0),'%.0fs'%(time.time()-t0),flush=True)
    if ok: best=tpu; res=[at[i] for i in range(len(G))]; size=(at.width,at.height); lo=tpu; tpu=tpu*1.05
    elif best: break
    else: tpu*=.93
P2=[];src=[];I2=[];UV2=[]; b=0
for (d,u),(vm,idx,uv) in zip(G,res): src.append(u[vm]); I2.append(idx.astype(np.int64)+b); UV2.append(uv*np.array(size)/LMS); b+=len(vm)
src=np.concatenate(src); I2=np.concatenate(I2); UV2=np.concatenate(UV2).astype(np.float32); print('  size',size,'corners now',len(src),'uv',UV2.min(0),UV2.max(0))
np.savez(D+f'h{no}.npz',P=P[src],N=N[src],U=U[src],C=C[src],M=M[src],I=I2,L=UV2,tpu=best)
pickle.dump(dict(rooms={k:{a:getattr(r,a) for a in('x0','x1','z0','z1','h')} for k,r in s.R.items()},names=rooms,opens=[{k:v for k,v in o.items() if k!='P'} for o in s.O],wins=s.wins,walls=s.walls,solid=s.solid,lights=s.lights,flames=s.flames,items=s.items,moon=s.moon,floors={k:(r.floor or getattr(r,'floor2',None)) for k,r in s.R.items()}),open(D+f'h{no}.pkl','wb')); print('done %.0fs'%(time.time()-t0))
