# the cape as heavy velvet: own calculation (points with fixed distances, small time steps), falls, swings, rests on the coat and the legs -> film/d/cape.npy
import sys,os,time,math; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; sys.path[0:0]=[S+'film/py']
import numpy as np; from actor import *; import motion as mo; from scipy.spatial import cKDTree; from scipy.ndimage import gaussian_filter1d
PRE=int(os.environ.get('PRE','60')); END=int(os.environ.get('N',mo.N)); SUB=int(os.environ.get('SUB','16')); IT=int(os.environ.get('IT','3')); t0=time.time(); X=pickle.load(open(S+'film/d/rig.pkl','rb'))
class Num(Actor):
    def __init__(s): s.X=X; s.BN=X['BN']; s.BI={n:i for i,n in enumerate(s.BN)}; s.par=X['parent']; s.J={**X['RB'],**X['J']}
KL=float(os.environ.get("KL",".5")); KN=float(os.environ.get("KN","1.0")); A=Num(); C=X['cape']; nu,nv=C['nu'],C['nv']; n=nu*nv; fr=np.arange(-PRE,END+1); T=[mo.body(A,f/mo.FPS) for f in fr]; z=np.array([mo.Z0-float(mo.dist(f/mo.FPS)) for f in fr]) # everything in the room that walks with him; the air then blows from the front
def rel(P,i): P=np.array(P,float); P[:,2]-=z[i]; return P
Cs=[rel(A.skin(C['V'],C['W'],t),i) for i,t in enumerate(T)]; low,Fl,Wl=X['low']; Fl=np.asarray(Fl); keep=np.ones(len(low),bool)
BV=[rel(A.skin(low,Wl,t),i) for i,t in enumerate(T)]; BN_=[vnormals(v,Fl) for v in BV]; SK=[]
for k in('skl','skr'):
    s=X[k]; V=[rel(A.skin(s['V'],s['W'],t),i) for i,t in enumerate(T)]; F=np.asarray(s['F']); N=[vnormals(v,F) for v in V]; c=s['V']-np.array([0,0,.15]); sg=np.sign((N[0]*(V[0]-V[0].mean(0)*np.array([1,0,1])*0-np.array([0,0,.15]))*np.array([1,0,1])).sum(1).mean()); SK.append((V,[m*sg for m in N]))
PV=[np.concatenate([BV[i],SK[0][0][i],SK[1][0][i]]) for i in range(len(T))]; PN=[np.concatenate([BN_[i],SK[0][1][i],SK[1][1][i]]) for i in range(len(T))]; print('figure %.1f'%(time.time()-t0),flush=True)
ix=np.arange(n).reshape(nv,nu); rest=np.asarray(C['V'],float); G=[]
# the cut: narrow at the shoulders, wide at the floor; the first rows keep the old shape
WB=float(os.environ.get('WB','10.')); LEN=float(os.environ.get('LEN','14.35')); tt=np.linspace(0,1,nv); uu=np.linspace(-1,1,nu); W_=4.35+(WB-4.35)*tt**.85; pat=np.stack([uu[None]*W_[:,None]/2,-LEN*tt[:,None]*(1+.012*np.cos(uu*1.5))[None],0*tt[:,None]*uu[None]],-1).reshape(-1,3); mixk=ss(.08,.26,C['t'])
def con(a,b,colours,stiff):
    a,b=a.ravel(),b.ravel()
    for q in colours: q=q.ravel(); i,j=a[q],b[q]; L0=np.linalg.norm(rest[i]-rest[j],axis=1); L1=np.linalg.norm(pat[i]-pat[j],axis=1); km=np.maximum(mixk[i],mixk[j]); G.append((i,j,L0*(1-km)+L1*km,stiff))
r,c=np.meshgrid(np.arange(nv),np.arange(nu),indexing='ij'); par=lambda M,k:[M%2==j for j in range(2)] if k==1 else [(M//2)%2==j for j in range(2)]
con(ix[:-1],ix[1:],par(r[:-1],1),1.); con(ix[:,:-1],ix[:,1:],par(c[:,:-1],1),1.); con(ix[:-1,:-1],ix[1:,1:],par(r[:-1,:-1],1),.35); con(ix[1:,:-1],ix[:-1,1:],par(r[1:,:-1],1),.35); con(ix[:-2],ix[2:],par(r[:-2],2),.16); con(ix[:,:-2],ix[:,2:],par(c[:,:-2],2),.10); con(ix[:-4],ix[4:],[(r[:-4]//4)%2==j for j in(0,1)],.05); con(ix[:,:-4],ix[:,4:],[(c[:,:-4]//4)%2==j for j in(0,1)],.03)
t=C['t']; u=C['u']; edge=0; w=np.where(t<.03,0.,1.); goal=np.where(t<.03,1.,.55*ss(.16,.03,t)); x=Cs[0].copy(); top=x[:nu].copy(); ti=np.repeat(tt,nu); ui=np.tile(uu,nv); st=top[np.tile(np.arange(nu),nv)]+np.stack([ui*(WB*.5*.62-2.1)*ti+.30*ti*np.cos(ui*21),-(LEN)*ti,.9*ss(0,.12,ti)+.9*ti+.45*ti*np.sin(ui*21)],-1); kk=ss(.10,.30,ti)[:,None]; x=x*(1-kk)+st*kk; v=np.zeros_like(x); dt=1/mo.FPS/SUB; out=np.zeros((len(T),n,3),np.float32); g=np.array([0,-98.1,0]); GAP=.13; VI=float(os.environ.get('VI','.18')); F=C['F']; wsp=lambda f:float(mo.V if f<mo.TA else 0)
for f in range(len(T)):
    f1=min(f+1,len(T)-1); air=np.array([0,0,(z[f]-z[f1])*mo.FPS]); out[f]=x; K=cKDTree((PV[f]+PV[f1])*.5)
    N=vnormals(x,F)
    for s in range(SUB):
        a=(s+1)/SUB; tg=Cs[f]*(1-a)+Cs[f1]*a; px=x; vr=v-air; vn=(vr*N).sum(1,keepdims=True); v=v+dt*g*(w[:,None]>0)-dt*(KL*vr+KN*vn*N); x=x+dt*v*w[:,None]; x+=(tg-x)*(goal*(1 if s==SUB-1 else .25))[:,None] if True else 0; x[w==0]=tg[w==0]
        for _ in range(IT):
            for i,j,L,k in G:
                d=x[j]-x[i]; l=np.sqrt((d*d).sum(1))+1e-9; wi,wj=w[i],w[j]; q=(k*(l-L)/l/np.maximum(wi+wj,1e-9))[:,None]*d; x[i]+=q*wi[:,None]; x[j]-=q*wj[:,None]
        d,i=K.query(x,k=3); B0=PV[f]*(1-a)+PV[f1]*a; wt=1/(d+.03); wt/=wt.sum(1,keepdims=True); bp=(B0[i]*wt[...,None]).sum(1); bn=nz(((PN[f][i])*wt[...,None]).sum(1)); h=((x-bp)*bn).sum(1); hit=(h<GAP)&(d[:,0]<1.5)&(h>-1.6)&(w>0); pu=np.where(hit,GAP-h,0); pu=np.minimum(pu,.10); x+=bn*pu[:,None]
        nvv=(x-px)/dt; vb=((PV[f1]-PV[f])[i[:,0]])*mo.FPS; tv=nvv-vb; tn=(tv*bn).sum(1,keepdims=True)*bn; nvv=np.where(hit[:,None],vb+(tv-tn)*.985,nvv); nvv=np.where((pu>0)[:,None],nvv,nvv)
        # cloth is soft inside: neighbours share their speed
        q=nvv.reshape(nv,nu,3); m=q.copy(); m[1:-1]+=.5*(q[:-2]+q[2:])-q[1:-1]; m2=q.copy(); m2[:,1:-1]+=.5*(q[:,:-2]+q[:,2:])-q[:,1:-1]; q=q*(1-VI)+(m+m2)*.5*VI; nvv=q.reshape(-1,3); sp=np.linalg.norm(nvv-air,axis=1,keepdims=True); v=air+(nvv-air)*np.minimum(1,32/(sp+1e-9))
    if f in(0,5,12,20,30,45,60) or f%60==0: P=x.reshape(nv,nu,3); print('frame',fr[f],'%.0fs'%(time.time()-t0),'behind/height',' '.join('%.1f/%.1f'%(P[q,30,2],P[q,30,1]) for q in(0,6,12,18,24,30,36,42,48)),'stretch %.3f'%(np.linalg.norm(x[ix[1:]]-x[ix[:-1]],axis=-1).sum(0).max()/np.linalg.norm(rest[ix[1:]]-rest[ix[:-1]],axis=-1).sum(0).max()),flush=True)
R=gaussian_filter1d(out,.8,axis=0,mode='nearest'); q=R.reshape(len(T),nv,nu,3); s_=q.copy(); s_[:,1:-1,1:-1]=(q[:,1:-1,1:-1]*4+q[:,:-2,1:-1]+q[:,2:,1:-1]+q[:,1:-1,:-2]+q[:,1:-1,2:])/8; R=s_.reshape(len(T),n,3); R[...,2]+=z[:,None]; np.save(S+'film/d/cape.npy',R[PRE:].astype(np.float32)); print('done %.1f s'%(time.time()-t0),R[PRE:].shape)
