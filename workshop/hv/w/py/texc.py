# plain pictures for the comic style, from the same painted numbers: texc.py who.. -> out/<who>-k.png
import sys,cv2,numpy as np; from PIL import Image; from scipy.ndimage import median_filter as mf,gaussian_filter as gf,distance_transform_edt as edt
import texp; from texp import OUT,texels,ss_
def srgb(C): return np.where(C<=.0031308,C*12.92,1.055*np.power(np.maximum(C,1e-9),1/2.4)-.055)
def flat(S,lam=.016,ch=4.):
    "one colour for each piece: differences of tone count little, differences of hue count much"
    A=cv2.cvtColor(np.clip(srgb(S.astype(np.float32)**2),0,1).astype(np.float32),cv2.COLOR_RGB2Lab); q=np.array([1/100.,ch/128.,ch/128.],np.float32); o=np.array([0,.5/q[1]*q[1]*0+.5,.5],np.float32); B=cv2.ximgproc.l0Smooth((A*q+o).astype(np.float32),None,lam,1.6); A=((B-o)/q).astype(np.float32); r=np.clip(cv2.cvtColor(A,cv2.COLOR_Lab2RGB),0,1); return np.sqrt(np.where(r<=.04045,r/12.92,((r+.055)/1.055)**2.4))
def make(who):
    z=np.load(OUT+who+'.bake.npz'); L=np.load(OUT+who+'.low.npz'); col=(z['col']/255.)**2; li=z['li']/200.; gl=z['gl']; cv=z['cv']; mt=z['mt']/255.; tn=z['tn'] if 'tn' in z.files else np.zeros(gl.shape,bool); R=col.shape[0]
    m=(cv&~gl).astype(np.float32); li=np.where(m>0,gf((li*m).astype(np.float32),15.)/np.maximum(gf(m,15.),1e-3),li); k=np.percentile(li[cv&~gl],80); l=np.clip(li/k,0,1.2)
    # the face keeps its drawing
    hd=L['hd']; H=(L['P']*10-hd[1:])/hd[0]; n0=int(L['n0']); F=L['F']; ok=(H[:,1]>6.95)&(H[:,1]<9.2)&(H[:,2]>.35)&(np.abs(H[:,0])<1.1); sel=np.where(ok[F].all(1)&(F<n0).all(1))[0]; face=np.zeros((R,R),np.float32)
    texp.brows(who,col,li)
    if len(sel): y,x,p=texels(L,sel,R); face[y,x]=1
    face=gf(face,6.)
    dn=lambda a:(a[0::2,0::2]+a[1::2,0::2]+a[0::2,1::2]+a[1::2,1::2])/4
    C=dn(col); l=dn(l); fc=dn(face)[...,None]; g=dn(gl.astype(np.float32))>.5; c=dn(cv.astype(np.float32))>.4; t=dn(tn.astype(np.float32))>.5; M=dn(mt)
    _,ix=edt(~c,return_distances=True,return_indices=True); C=C[ix[0],ix[1]]; S=np.sqrt(C)
    big=np.stack([mf(S[...,i],13) for i in range(3)],-1); big=np.stack([mf(big[...,i],9) for i in range(3)],-1); big=flat(big); small=np.stack([mf(S[...,i],3) for i in range(3)],-1); S=big*(1-fc)+small*fc; C=S**2; tm=t.astype(np.float32); tl=(C@np.array([.2126,.7152,.0722])); tl=gf((tl*tm).astype(np.float32),40.)/np.maximum(gf(tm,40.),1e-3); C=np.where(t[...,None],tl[...,None],C) # plain cloth without checks and spots
    st=lambda x,a,w:ss_(a-w,a+w,x); f=.66+.34*st(l,.40,.05); f=f*(1-fc[...,0]*.35)+fc[...,0]*.35*(.8+.2*l.clip(0,1)); f=np.where(g,1.,f)
    lu=(C@np.array([.2126,.7152,.0722]))[...,None]; C2=np.clip(lu+(C-lu)*1.18,0,None); C=np.where(t[...,None],lu,C2); C=C*(1-gf(mf(M,9),4.)*.18)[...,None]; C=np.clip(C*f[...,None]*1.12,0,1); s=np.clip(srgb(C),0,1); A=np.where(g,1.,0.)
    Image.fromarray((np.concatenate([s,A[...,None]],-1)*255+.5).astype(np.uint8),'RGBA').save(OUT+who+'-k.png')
if __name__=='__main__':
    for w in sys.argv[1:]: make(w)
