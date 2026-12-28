# colour and shine picture out of the painted numbers: texp.py who.. ; writes out/<who>-c.png (RGB + shine in alpha)
import sys,importlib; import numpy as np; from PIL import Image
OUT='../out/'
def ss_(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def noise1(x,seed): i=np.floor(x).astype(int); f=x-i; f=f*f*(3-2*f); h=lambda k: np.modf(np.abs(np.sin((k+seed*17)*127.1)*43758.5453))[0]; return h(i)*(1-f)+h(i+1)*f
def texels(L,sel,R):
    "texels of some triangles and the place on the figure that each one shows"
    P=L['P']*10; U=L['U']; a=[];b=[];c=[]
    for t in L['F'][sel]:
        u=U[t]*R; u=np.stack([u[:,0],R-u[:,1]],1); x0,y0=np.floor(u.min(0)-1).astype(int).clip(0); x1,y1=np.ceil(u.max(0)+1).astype(int).clip(0,R); xx,yy=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1)); D=(u[1]-u[0]); E=(u[2]-u[0]); de=D[0]*E[1]-D[1]*E[0]
        if abs(de)<1e-6: continue
        px=xx+.5-u[0,0]; py=yy+.5-u[0,1]; s=(px*E[1]-py*E[0])/de; r=(D[0]*py-D[1]*px)/de; e=.8/max(np.abs(de)**.5,1.); ok=(s>-e)&(r>-e)&(s+r<1+e); a.append(yy[ok]); b.append(xx[ok]); c.append(P[t[0]]+s[ok][:,None]*(P[t[1]]-P[t[0]])+r[ok][:,None]*(P[t[2]]-P[t[0]]))
    return np.concatenate(a),np.concatenate(b),np.concatenate(c)
def brows(who,col,li):
    L=np.load(OUT+who+'.low.npz')
    if 'brow' not in L.files or not len(L['brow']): return
    bp=L['brow']; hd=L['hd']; H=(L['P']*10-hd[1:])/hd[0]; ok=(H[:,1]>7.9)&(H[:,1]<9.1)&(H[:,2]>.45)&(np.abs(H[:,0])<1.05); F=L['F']; n0=int(L['n0']); sel=np.where(ok[F].all(1)&(F<n0).all(1))[0]
    if not len(sel): return
    y,x,p=texels(L,sel,col.shape[0]); p=(p-hd[1:])/hd[0]; X=np.abs(p[:,0]); Y=p[:,1]; best=np.full(len(X),9.); T=np.zeros(len(X)); D=np.zeros(len(X)); l=np.linalg.norm(np.diff(bp,axis=0),axis=1); cum=np.concatenate([[0],np.cumsum(l)])
    for i in range(len(l)):
        a=bp[i]; e=bp[i+1]-a; t=((X-a[0])*e[0]+(Y-a[1])*e[1])/(e@e); t=np.clip(t,0,1); dx=X-a[0]-e[0]*t; dy=Y-a[1]-e[1]*t; d=np.hypot(dx,dy); g=d<best; best=np.where(g,d,best); T=np.where(g,cum[i]+t*l[i],T); D=np.where(g,np.sign(e[0]*dy-e[1]*dx)*d,D)
    u=T/cum[-1]; w=np.interp(u,[0,.10,.45,.75,1],[.034,.046,.050,.036,.010]); side=(p[:,0]>0)*5.; c=T*(1.-.45*(1-u))-D*(.55+.9*(1-u)); h=noise1(c*85,3+side)*.6+noise1(c*170,9+side)*.4; k=w*(.78+.50*h); m=ss_(1.12,.70,best/k)*(.88+.12*h)*ss_(.55,.75,p[:,2]); m=m*(.72+.28*ss_(0,.16,u)); m=np.clip(m,0,.95)[:,None]; col[y,x]=col[y,x]*(1-m)+L['browc']*m; li[y,x]=li[y,x]*(1-.12*m[:,0])
def make(who,shade=1.,gain=1.,lift=.10):
    z=np.load(OUT+who+'.bake.npz'); col=(z['col']/255.)**2; li=z['li']/200.; mi=z['mi']/255.; gl=z['gl']; mt=z['mt']/255.; cv=z['cv']; from scipy.ndimage import gaussian_filter as gf; m_=(cv&~gl).astype(np.float32); li=np.where(m_>0,gf((li*m_).astype(np.float32),2.6)/np.maximum(gf(m_,2.6),1e-3),li); k=np.percentile(li[cv&~gl],88); brows(who,col,li); l=np.clip(li/k,0,1.2)**shade; l=np.where(gl,1.,lift+(1-lift)*l); C=col*l[...,None]*gain; mx=col.max(-1); sat=(mx-col.min(-1))/np.maximum(mx,1e-4); C=C*(1-mt*(.52-.62*np.clip(sat*1.6-.5,0,1)))[...,None]; tn=z['tn'] if 'tn' in z.files else np.zeros(gl.shape,bool); mx=C.max(-1); mn=C.min(-1); sat=(mx-mn)/(mx+1e-4); lu=C@np.array([.2126,.7152,.0722]); w=np.clip((.20-sat)/.20,0,1)[...,None]*np.clip(mx*30,0,1)[...,None]; cast=np.where((C[...,2]>C[...,0])[...,None],np.array([.80,.92,1.08]),np.array([1.05,.96,.80])); C=np.where(tn[...,None],lu[...,None],C*(1-w)+C*cast*w); C=np.clip(C,0,1); A=np.where(gl,1.,np.clip(mi*(.35+.65*np.clip(l,0,1)),0,1)*.80)
    dn=lambda a:(a[0::2,0::2]+a[1::2,0::2]+a[0::2,1::2]+a[1::2,1::2])/4; C=dn(C); A=dn(A); s=np.where(C<=.0031308,C*12.92,1.055*np.power(np.maximum(C,1e-9),1/2.4)-.055); im=np.concatenate([np.clip(s,0,1),A[...,None]],-1); Image.fromarray((im*255+.5).astype(np.uint8),'RGBA').save(OUT+who+'-c.png'); return im
if __name__=='__main__':
    for w in sys.argv[1:]: make(w)
