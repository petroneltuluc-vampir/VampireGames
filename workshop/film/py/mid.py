# a picture between two pictures: the church through depth and camera, the man through his movement
import numpy as np,cv2,math
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def grid(n): x=(np.arange(n)+.5)/n*2-1; X,Y=np.meshgrid(x,-x); return X.astype(np.float32),Y.astype(np.float32)
def rem(a,u,v,b=cv2.BORDER_REPLICATE,i=cv2.INTER_CUBIC): return cv2.remap(a,u.astype(np.float32),v.astype(np.float32),i,borderMode=b)
def midcam(A,B): # half way between two cameras
    from scipy.spatial.transform import Rotation as R,Slerp
    q=Slerp([0,1],R.from_matrix(np.stack([A[:3,:3],B[:3,:3]]).astype(float)))(.5).as_matrix(); M=np.eye(4); M[:3,:3]=q; M[:3,3]=(A[:3,3].astype(float)+B[:3,3])/2; return M.astype(np.float32)
def to(P,M,fv,n): V=P@np.linalg.inv(M).T.astype(np.float32); z=-V[...,2]; k=math.tan(fv/2); return ((V[...,0]/(z*k)*.5+.5)*n-.5).astype(np.float32),((.5-V[...,1]/(z*k)*.5)*n-.5).astype(np.float32),z
def tone(im): return (np.clip(im,0,1)**.5*255).astype(np.uint8)
_d=None; import os; MODE=os.environ.get('MIDMODE','')
def flow(a,b):
    global _d
    if _d is None: _d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); _d.setFinestScale(0); _d.setPatchSize(9); _d.setPatchStride(3); _d.setGradientDescentIterations(28); _d.setVariationalRefinementIterations(8)
    g=lambda x: cv2.createCLAHE(3.,(8,8)).apply(cv2.cvtColor(tone(x),cv2.COLOR_RGB2GRAY)); return _d.calc(g(a),g(b),None)
def between(p,q):
    "p,q: (picture, depth, matte, camera, view angle) of the pictures before and after -> the same for the one between"
    I0,D0,m0,M0,f0=p; I1,D1,m1,M1,f1=q; n=I0.shape[0]; X,Y=grid(n); M=midcam(M0,M1); fv=(f0+f1)/2; k=math.tan(fv/2); J,Ii=np.meshgrid(np.arange(n,dtype=np.float32),np.arange(n,dtype=np.float32)); out=[]
    # the church, seen from the camera between
    for (Is,Ds,ms,Ms,fs) in(p,q):
        Dm=Ds.copy()
        for _ in range(4):
            P=np.stack([X*k*Dm,Y*k*Dm,-Dm,np.ones_like(Dm)],-1)@M.T; u,v,z=to(P,Ms,fs,n); d=rem(Ds,u,v,i=cv2.INTER_NEAREST); Dm=np.where((d>0)&(z>0),Dm*d/np.maximum(z,1e-3),Dm)
        P=np.stack([X*k*Dm,Y*k*Dm,-Dm,np.ones_like(Dm)],-1)@M.T; u,v,z=to(P,Ms,fs,n); d=rem(Ds,u,v,i=cv2.INTER_LINEAR); mm=rem(ms,u,v,i=cv2.INTER_LINEAR); ok=(u>-1)&(u<n)&(v>-1)&(v<n); e=np.abs(d-z)/np.maximum(z,1); w=ok*np.exp(-(e/.02)**2)*(1-ss(.02,.25,mm))+1e-4*(1-ss(.2,.8,mm))+1e-7; out.append((np.clip(rem(Is,u,v),0,None),Dm,w,mm))
    (a,da,wa,ma),(b,db,wb,mb)=out; s=wa+wb; bg=(a*wa[...,None]+b*wb[...,None])/s[...,None]; Dbg=np.where(wa>wb,da,db)
    # the man: his movement from picture to picture, the camera already taken out of it
    F=flow(I0,I1); B=flow(I1,I0); Fm=F
    for _ in range(4): Fm=.5*(rem(F,J-.5*Fm[...,0],Ii-.5*Fm[...,1],i=cv2.INTER_LINEAR)-rem(B,J+.5*Fm[...,0],Ii+.5*Fm[...,1],i=cv2.INTER_LINEAR))
    Fm=cv2.GaussianBlur(Fm,(0,0),1.2); u0,v0,u1,v1=J-.5*Fm[...,0],Ii-.5*Fm[...,1],J+.5*Fm[...,0],Ii+.5*Fm[...,1]; A0,A1=np.clip(rem(I0,u0,v0),0,None),np.clip(rem(I1,u1,v1),0,None); n0,n1=rem(m0,u0,v0,i=cv2.INTER_LINEAR),rem(m1,u1,v1,i=cv2.INTER_LINEAR); er=lambda f,g,uu,vv: np.linalg.norm(rem(f,uu,vv,i=cv2.INTER_LINEAR)+rem(g,uu+rem(f,uu,vv,i=cv2.INTER_LINEAR)[...,0],vv+rem(f,uu,vv,i=cv2.INTER_LINEAR)[...,1],i=cv2.INTER_LINEAR),axis=-1); e0,e1=er(F,B,u0,v0),er(B,F,u1,v1); w0,w1=np.exp(-(e0/1.5)**2)+1e-3,np.exp(-(e1/1.5)**2)+1e-3; w0,w1=[cv2.GaussianBlur(x.astype(np.float32),(0,0),1.5) for x in(w0,w1)]
    s=(w0+w1)[...,None]; fg=(A0*w0[...,None]+A1*w1[...,None])/s; mm=((n0*w0+n1*w1)/s[...,0]); zf=np.median(D0[m0>.6]) if (m0>.6).sum()>500 else 33.; c=n/2*(.012/k/.56)*np.abs(1/zf-1/np.maximum(cv2.erode(Dbg,np.ones((9,9))),2.))/k; bl=ss(1.0,2.6,cv2.GaussianBlur(c.astype(np.float32),(0,0),3.)) # where the lens is not sharp the depth has harder edges than the picture: there the movement seen in the picture counts
    if MODE=='flow': bl=bl*0+1
    if MODE=='geo': bl=bl*0
    t=ss(.03,.35,cv2.GaussianBlur(mm,(0,0),1.))[...,None]; t=np.maximum(t,bl[...,None]); Dfg=(rem(D0,u0,v0,i=cv2.INTER_NEAREST)+rem(D1,u1,v1,i=cv2.INTER_NEAREST))/2
    return (fg*t+bg*(1-t)).astype(np.float32),np.where(mm>.5,Dfg,Dbg).astype(np.float32),mm.astype(np.float32),M,fv
