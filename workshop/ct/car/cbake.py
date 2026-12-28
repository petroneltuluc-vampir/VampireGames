# what lies under every point of the picture:  cbake.py car ...  -> low/<car>.hit.npz
import sys,os,subprocess,time,numpy as np,cv2; from scipy.ndimage import distance_transform_edt
D=os.path.dirname(os.path.abspath(__file__))+'/'; RES=2048; R2=RES*2; A=np.load(D+'low/all.npz')
HIT=[('m','f4'),('p','3f4'),('n','3f4'),('ao','f4'),('cav','f4'),('edge','f4'),('c','3f4'),('win','f4'),('m2','f4'),('c2','3f4'),('ao2','f4'),('t','f4')]
def spread(name): # sub-points of this part: pixel, place, soft normal
    U=A[name+'.U']*R2; F=A[name+'.F']; P=A[name+'.P']; N=A[name+'.N']; lo=np.floor(U.min(0)).astype(int)-8; hi=np.ceil(U.max(0)).astype(int)+8; w,h=hi-lo; ids=np.full((h,w),-1,np.int32); q=np.round((U-lo-.5)*16).astype(np.int32)
    for i,f in enumerate(F): cv2.fillConvexPoly(ids,q[f],i,cv2.LINE_8,4)
    d,ix=distance_transform_edt(ids<0,return_distances=True,return_indices=True); near=d<=3.5; ids=np.where(near,ids[ix[0],ix[1]],-1); ys,xs=np.nonzero(ids>=0); t=F[ids[ys,xs]]; pt=np.stack([xs+.5,ys+.5],1)+lo; a,b,c=U[t[:,0]],U[t[:,1]],U[t[:,2]]; v0,v1,v2=b-a,c-a,pt-a; den=v0[:,0]*v1[:,1]-v1[:,0]*v0[:,1]; den=np.where(np.abs(den)<1e-9,1e-9,den); k1=(v2[:,0]*v1[:,1]-v1[:,0]*v2[:,1])/den; k2=(v0[:,0]*v2[:,1]-v2[:,0]*v0[:,1])/den; k1=np.clip(k1,-1.5,2.5); k2=np.clip(k2,-1.5,2.5); k=np.stack([1-k1-k2,k1,k2],1)[...,None]
    n=(N[t]*k).sum(1); n/=np.linalg.norm(n,axis=1)[:,None]+1e-9; X=xs+lo[0]; Y=ys+lo[1]; ok=(X>=0)&(X<R2)&(Y>=0)&(Y<R2); return (Y*R2+X)[ok],((P[t]*k).sum(1))[ok],n[ok],(d[ys,xs]<.5)[ok]
def shoot(car,mode,p,n,c,rays=6):
    f='/tmp/cb_%s_%d'%(car,os.getpid()); I=np.concatenate([p,n,np.full((len(p),1),c)],1).astype(np.float32); o=open(f+'.i','wb'); o.write(np.int32(len(I)).tobytes()); o.write(I.tobytes()); o.close(); subprocess.check_call([D+car,mode,f+'.i',f+'.o',str(rays)]); H=np.fromfile(f+'.o',dtype=HIT); os.remove(f+'.i'); os.remove(f+'.o'); return H
if __name__=='__main__':
    for car in sys.argv[1:]:
        t=time.time(); out={}
        for k in range(3):
            px,p,n,own=spread(car+str(k)); H=shoot(car,'body',p,n,(.06,.08,.11)[k],(6,6,8)[k]); out[f'px{k}']=px; out[f'H{k}']=H; out[f'n{k}']=n.astype(np.float32); out[f'o{k}']=own; print(car,k,len(px),'points, missed %.2f%%'%(100*np.mean(H['m']<0)),'%.1fs'%(time.time()-t),flush=True)
        z,R,w,x,ty=[float(q) for q in open(D+car+'.info').readline().split()]
        px,p,n,own=spread(car+'w'); q=np.stack([np.full(len(p),w/2+.01),p[:,1],p[:,2]],1); H=shoot(car,'wheel',q,np.tile([1.,0,0],(len(q),1)),.03,8); out['pxw']=px; out['Hw']=H; out['nw']=np.tile(np.float32([1,0,0]),(len(q),1)); out['ow']=own
        px,p,n,own=spread(car+'t'); a=p[:,0]/R; r=np.stack([0*a,np.sin(a),np.cos(a)],1); q=r*R; q[:,0]=p[:,1]-w/2; H=shoot(car,'wheel',q,r,.02,8); out['pxt']=px; out['Ht']=H; out['nt']=r.astype(np.float32); out['ot']=own
        np.savez(D+'low/'+car+'.hit.npz',**out); print(car,'done %.1fs'%(time.time()-t),flush=True)
