# the cape: a coarse bell of 15 x 13 points swings by itself (weight, air, coat, legs), the folds are added on top -> film/d/cape.npy
import sys,os,time,math; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; sys.path[0:0]=[S+'film/py']
import numpy as np; from actor import *; import motion as mo; from scipy.spatial import cKDTree; from scipy.ndimage import gaussian_filter1d; from scipy.interpolate import make_interp_spline
E=lambda k,d:float(os.environ.get(k,d)); PRE=int(E('PRE',60)); END=int(E('N',mo.N)); SUB=int(E('SUB',14)); IT=int(E('IT',6)); VI=E('VI',.12); KL=E('KL',.8); KN=E('KN',1.4); WB=E('WB',8.6); LEN=E('LEN',14.3); GAP=E('GAP',.34); PHI=E('PHI',1.25); t0=time.time(); X=pickle.load(open(S+'film/d/rig.pkl','rb'))
class Num(Actor):
    def __init__(s): s.X=X; s.BN=X['BN']; s.BI={n:i for i,n in enumerate(s.BN)}; s.par=X['parent']; s.J={**X['RB'],**X['J']}
A=Num(); C=X['cape']; NU,NV=C['nu'],C['nv']; fr=np.arange(-PRE,END+1); T=[mo.body(A,f/mo.FPS) for f in fr]; z=np.array([mo.Z0-float(mo.dist(f/mo.FPS)) for f in fr])
def rel(P,i): P=np.array(P,float); P[:,2]-=z[i]; return P
low,Fl,Wl=X['low']; Fl=np.asarray(Fl); BV=[rel(A.skin(low,Wl,t),i) for i,t in enumerate(T)]; BN_=[vnormals(v,Fl) for v in BV]; SK=[]
for k in('skl','skr'):
    s=X[k]; V=[rel(A.skin(s['V'],s['W'],t),i) for i,t in enumerate(T)]; F=np.asarray(s['F']); N=[vnormals(v,F) for v in V]; sg=np.sign((N[0]*V[0]*np.array([1,0,1])).sum(1).mean()); SK.append((V,[m*sg for m in N]))
PV=[np.concatenate([BV[i],SK[0][0][i],SK[1][0][i]]) for i in range(len(T))]; PN=[np.concatenate([BN_[i],SK[0][1][i],SK[1][1][i]]) for i in range(len(T))]
# the coarse bell in rest, in the pose of the workshop (back = -z)
nu,nv=13,15; n=nu*nv; uu=np.linspace(-1,1,nu); tt=np.linspace(0,1,nv); top=C['V'][:NU].astype(float); us=np.linspace(-1,1,NU); tp=np.stack([np.interp(uu,us,top[:,i]) for i in range(3)],-1); W_=4.35+(WB-4.35)*ss(0,1,tt)**.8; R0=np.zeros((nv,nu,3))
for r in range(nv):
    ph=PHI*(.55+.45*ss(0,.25,tt[r])); rad=W_[r]/(2*ph); a=uu*ph; arc=np.stack([rad*np.sin(a),0*a,-rad*np.cos(a)+rad*math.cos(ph)*.0],-1); back=-(1.75+.55*tt[r]); arc[:,2]+=rad+back; k=ss(.0,.16,tt[r]); q=tp+np.array([0,-LEN*tt[r],0]); arc[:,1]=q[:,1]*(1-k)+(15.35-LEN*tt[r])*k; R0[r]=q*(1-k)+arc*k
rest=R0.reshape(-1,3); wS=np.zeros((n,len(A.BN))); wS[:,A.BI['Spine2']]=1.; drive=[rel(A.skin(rest,wS,t),i) for i,t in enumerate(T)]; G=[]; ix=np.arange(n).reshape(nv,nu); r_,c_=np.meshgrid(np.arange(nv),np.arange(nu),indexing='ij')
def con(a,b,M,k,st):
    for j in range(2): q=((M//k)%2==j).ravel(); i1,i2=a.ravel()[q],b.ravel()[q]; G.append((i1,i2,np.linalg.norm(rest[i1]-rest[i2],axis=1),st))
con(ix[:-1],ix[1:],r_[:-1],1,1.); con(ix[:,:-1],ix[:,1:],c_[:,:-1],1,.8); con(ix[:-1,:-1],ix[1:,1:],r_[:-1,:-1],1,.35); con(ix[1:,:-1],ix[:-1,1:],r_[1:,:-1],1,.35); con(ix[:-2],ix[2:],r_[:-2],2,.05); con(ix[:,:-2],ix[:,2:],c_[:,:-2],2,E('BH',.25)); con(ix[:,:-4],ix[:,4:],c_[:,:-4],4,E('BH',.25)*.7); con(ix[:,:-6],ix[:,6:],c_[:,:-6],6,E('BH',.25)*.5)
t=np.repeat(tt,nu); w=np.where(t<.01,0.,1.); goal=np.where(t<.01,1.,.35*ss(.22,.04,t)); x=drive[0].copy(); v=np.zeros_like(x); dt=1/mo.FPS/SUB; out=np.zeros((len(T),n,3)); g=np.array([0,-98.1,0]); F=np.stack([ix[:-1,:-1],ix[1:,:-1],ix[1:,1:],ix[:-1,1:]],-1).reshape(-1,4)
for f in range(len(T)):
    f1=min(f+1,len(T)-1); air=np.array([0,0,(z[f]-z[f1])*mo.FPS]); 
    if f==0: v[:]=0
    out[f]=x; K=cKDTree((PV[f]+PV[f1])*.5); N=vnormals(x,F)
    for s in range(SUB):
        a=(s+1)/SUB; tg=drive[f]*(1-a)+drive[f1]*a; px=x; vr=v-air; vn=(vr*N).sum(1,keepdims=True); v=v+dt*g-dt*(KL*vr+KN*vn*N); x=x+dt*v*w[:,None]; x=x+(tg-x)*(goal*.2)[:,None]; x[w==0]=tg[w==0]
        for _ in range(IT):
            for i,j,L,k in G: d=x[j]-x[i]; l=np.sqrt((d*d).sum(1))+1e-9; wi,wj=w[i],w[j]; q=(k*(l-L)/l/np.maximum(wi+wj,1e-9))[:,None]*d; x[i]+=q*wi[:,None]; x[j]-=q*wj[:,None]
        d,i=K.query(x,k=4); B0=PV[f]*(1-a)+PV[f1]*a; wt=1/(d+.05)**2; wt/=wt.sum(1,keepdims=True); bp=(B0[i]*wt[...,None]).sum(1); bn=nz((PN[f][i]*wt[...,None]).sum(1)*np.array([1,.35,1])); h=((x-bp)*bn).sum(1); hit=(h<GAP)&(d[:,0]<1.6)&(h>-2.)&(w>0); pu=np.minimum(np.where(hit,GAP-h,0),.08); x=x+bn*pu[:,None]; fl=np.maximum(0,.35-x[:,1]); x[:,1]+=fl
        nvv=(x-px)/dt; vb=((PV[f1]-PV[f])[i[:,0]])*mo.FPS; tv=nvv-vb; nn=(tv*bn).sum(1,keepdims=True); nvv=np.where(hit[:,None],vb+tv-np.maximum(nn,0)*bn*.9-tv*.01,nvv); q=nvv.reshape(nv,nu,3); m=q.copy(); m[1:-1]+=.5*(q[:-2]+q[2:])-q[1:-1]; m2=q.copy(); m2[:,1:-1]+=.5*(q[:,:-2]+q[:,2:])-q[:,1:-1]; q=q*(1-VI)+(m+m2)*.5*VI; nvv=q.reshape(-1,3)-air; sp=np.linalg.norm(nvv,axis=1,keepdims=True); v=air+nvv*np.minimum(1,30/(sp+1e-9))
    if f%60==0: P=x.reshape(nv,nu,3); print('frame',fr[f],'%.0fs'%(time.time()-t0),'behind/height',' '.join('%.1f/%.1f'%(P[q,6,2],P[q,6,1]) for q in range(0,nv,2)),'hem width %.1f'%np.linalg.norm(np.diff(P[-1],axis=0),axis=1).sum(),flush=True)
out=gaussian_filter1d(out,1.1,axis=0,mode='nearest').reshape(len(T),nv,nu,3)
# fine sheet with folds
U=np.linspace(-1,1,NU); Tt=np.linspace(0,1,NV); fine=np.stack([make_interp_spline(tt,make_interp_spline(uu,out[f],k=3,axis=1)(U),k=3,axis=0)(Tt) for f in range(len(T))]).reshape(len(T),-1,3); FF=C['F']; u=np.tile(U,NV); tq=np.repeat(Tt,NU); first=C['V'][:].astype(float); sec=np.array([f/mo.FPS for f in fr]); 
topw=[rel(A.skin(C['V'],C['W'],t_),i) for i,t_ in enumerate(T)]; kt=ss(.05,.015,tq)[:,None]; mx=0
for f in range(len(T)):
    P=fine[f]; N=vnormals(P,FF); N*=np.sign((N*np.array([0,0,1.])).sum()); s=sec[f]; am=ss(.05,.95,tq)**.9; sway=.35*math.sin(2*math.pi*s/(2*mo.TS))*(1-mo.ease(s,mo.TA,mo.TB)); ph=u*20.5+.55*np.sin(u*3.1+1.)+.5*sway*tq+.25*np.sin(s*1.3+tq*2.4); fold=np.cos(ph)+.30*np.cos(u*43.+tq*2.2+.7)+.18*np.cos(u*9.+2.); D=.36*am*fold+.05*ss(.02,.10,tq)*ss(.45,.15,tq)*np.cos(u*31.)+.05*np.sin(tq*16-s*4.2+u*4.)*tq
    P=P+N*D[:,None]; K=cKDTree(PV[f]); 
    for _ in range(2): d,i=K.query(P,k=3); wt=1/(d+.05)**2; wt/=wt.sum(1,keepdims=True); bp=(PV[f][i]*wt[...,None]).sum(1); bn=nz((PN[f][i]*wt[...,None]).sum(1)); h=((P-bp)*bn).sum(1); p=np.where((d[:,0]<1.3)&(h>-1.5),np.clip(.10-h,0,.4),0); mx=max(mx,p.max()); q=(bn*p[:,None]).reshape(NV,NU,3); q[1:-1,1:-1]=(q[1:-1,1:-1]*2+q[:-2,1:-1]+q[2:,1:-1]+q[1:-1,:-2]+q[1:-1,2:])/6*1.15; P=P+q.reshape(-1,3)
    fine[f]=P*(1-kt)+topw[f]*kt
R=gaussian_filter1d(fine,.7,axis=0,mode='nearest'); Rel=R.copy(); R[...,2]+=z[:,None]; np.save(S+'film/d/cape.npy',R[PRE:].astype(np.float32)); print('done %.1f s'%(time.time()-t0),R[PRE:].shape,'pushed at most %.2f'%mx)
