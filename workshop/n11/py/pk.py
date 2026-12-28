# patch kit: every surface is a rectangle in the picture. A patch has a coarse grid for the game, a fine one (with real bumps) for the light, and its colours are painted from the material pictures
import sys,os,math,numpy as np; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; sys.path[:0]=[S+'ho/py']
from scipy.ndimage import map_coordinates,gaussian_filter
SIZE=dict(wood=(1.2,1.2),plank=(2,1.6),metal=(1.2,1.2),fabric=(1.2,1.2),rug=(3,2),stone=(1.2,1.2),button=(1.2,1.2))
def lin(h): h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in(0,2,4)]; return np.array([v/12.92 if v<.04045 else ((v+.055)/1.055)**2.4 for v in c])
def srgb(c): c=np.clip(c,0,1); return np.where(c<=.0031308,c*12.92,1.055*c**(1/2.4)-.055)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
_NO={}
def noise(um,vm,size,seed,lo=2,hi=40,beta=1.,an=1.): # smooth random field, repeats every size metres; mean 0, spread 1
    k=(seed,lo,hi,beta,an)
    if k not in _NO: r=np.random.default_rng(seed); n=512; f=np.fft.rfft2(r.standard_normal((n,n))); ky=np.fft.fftfreq(n,1/n)[:,None]*an; kx=np.fft.rfftfreq(n,1/n)[None]; q=np.hypot(kx,ky); f*=np.where((q>=lo)&(q<=hi),np.maximum(q,1e-6)**-beta,0); a=np.fft.irfft2(f,(n,n)); _NO[k]=(a-a.mean())/a.std()
    return map_coordinates(_NO[k],[(np.asarray(vm)/size%1)*512,(np.asarray(um)/size%1)*512],order=1,mode='grid-wrap')
class PK:
    def __init__(s,seed=1): s.P=[]; s.M=[np.eye(4)]; s.rng=np.random.default_rng(seed); s.imp=1.; s.far=True; s.ink=True; s.grp=0
    # ---- moving
    def push(s,x=0,y=0,z=0,ry=0,rx=0,rz=0,k=1.):
        c,q=math.cos(ry),math.sin(ry); Ry=np.array([[c,0,q,0],[0,1,0,0],[-q,0,c,0],[0,0,0,1.]]); c,q=math.cos(rx),math.sin(rx); Rx=np.array([[1,0,0,0],[0,c,-q,0],[0,q,c,0],[0,0,0,1.]]); c,q=math.cos(rz),math.sin(rz); Rz=np.array([[c,-q,0,0],[q,c,0,0],[0,0,1,0],[0,0,0,1.]]); T=np.eye(4); T[:3,3]=(x,y,z); K=np.diag([k,k,k,1.]); s.M.append(s.M[-1]@T@Ry@Rx@Rz@K); return s
    def pop(s): s.M.pop()
    def __enter__(s): return s
    def __exit__(s,*a): s.pop()
    # ---- one patch. f(u,v)->(…,3); lu,lv metres; n=(nu,nv) in the game, N fine, F far away (None: not drawn far away)
    def patch(s,f,lu,lv,lay='wood',tint=(1,1,1),n=(1,1),N=None,F='n',disp=None,fx=None,px=None,imp=1.,flat=None,var=.10,size=None,off=None,ink=None,glow=0.,shade=1.):
        M=s.M[-1]; g=lambda u,v,M=M:np.einsum('ij,...j->...i',M[:3,:3],np.stack(np.broadcast_arrays(*f(np.asarray(u,float),np.asarray(v,float))),-1))+M[:3,3]
        t=np.array(lin(tint) if isinstance(tint,str) else tint,float)*(1+s.rng.uniform(-var,var)); N=N or (max(n[0],min(60,int(lu/.05)+1)),max(n[1],min(60,int(lv/.05)+1))); F=n if F=='n' else F; k=np.linalg.norm(M[:3,0])
        s.P.append(dict(f=g,lu=lu*k,lv=lv*k,lay=lay,t=t,n=n,N=N,F=F if s.far else None,disp=disp,fx=fx,px=px,imp=imp*s.imp,flat=flat,size=size or SIZE.get(lay,(1,1)),off=s.rng.uniform(0,1,2) if off is None else off,ink=s.ink if ink is None else ink,glow=glow,shade=shade,seed=len(s.P),grp=s.grp)); return s.P[-1]
    def quad(s,a,b,c,d,lay='wood',tint=(1,1,1),long=True,**k): # a..d against the clock, seen from outside; u runs from a to b
        a,b,c,d=[np.array(q,float) for q in(a,b,c,d)]; lu=np.linalg.norm(b-a+c-d)/2; lv=np.linalg.norm(d-a+c-b)/2
        if long and lay=='wood' and lv>lu: a,b,c,d=b,c,d,a; lu,lv=lv,lu
        return s.patch(lambda u,v:[(a[i]*(1-u)+b[i]*u)*(1-v)+(d[i]*(1-u)+c[i]*u)*v for i in range(3)],lu,lv,lay,tint,**k)
    def box(s,x0,x1,y0,y1,z0,z1,lay='wood',tint=(1,1,1),faces='xXyYzZ',lows='',**k): # lows: faces with a small share of the picture
        F=dict(X=((x1,y0,z1),(x1,y0,z0),(x1,y1,z0),(x1,y1,z1)),x=((x0,y0,z0),(x0,y0,z1),(x0,y1,z1),(x0,y1,z0)),Y=((x0,y1,z1),(x1,y1,z1),(x1,y1,z0),(x0,y1,z0)),y=((x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)),Z=((x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)),z=((x1,y0,z0),(x0,y0,z0),(x0,y1,z0),(x1,y1,z0)))
        imp=k.pop('imp',1.); far=k.pop('Fz',None)
        for c in faces: s.quad(*F[c],lay,tint,imp=imp*(.45 if c in lows else 1.),**k)
    def beam(s,p,q,w,t,lay='wood',tint=(1,1,1),up=(0,1,0),ends=True,**k): # a board from p to q; w across, t thick (in the direction of up)
        p,q,up=[np.array(a,float) for a in(p,q,up)]; d=(q-p)/np.linalg.norm(q-p); x=np.cross(up,d); x/=np.linalg.norm(x); y=np.cross(d,x); X=x*w/2; Y=y*t/2; L=np.linalg.norm(q-p)
        s.quad(p-X+Y,p+X+Y,q+X+Y,q-X+Y,lay,tint,**k); s.quad(p+X-Y,p-X-Y,q-X-Y,q+X-Y,lay,tint,**k); s.quad(p+X+Y,p+X-Y,q+X-Y,q+X+Y,lay,tint,**k); s.quad(p-X-Y,p-X+Y,q-X+Y,q-X-Y,lay,tint,**k)
        if ends: s.quad(q-X-Y,q-X+Y,q+X+Y,q+X-Y,lay,tint,**k); s.quad(p+X-Y,p+X+Y,p-X+Y,p-X-Y,lay,tint,**k)
    def lathe(s,prof,n=10,lay='metal',tint=(1,1,1),x=0,z=0,**k): # round body: list of (radius, height), outside to the right when going up
        for (r0,y0),(r1,y1) in zip(prof,prof[1:]):
            L=math.hypot(r1-r0,y1-y0)
            if L<1e-6: continue
            s.patch(lambda u,v,r0=r0,r1=r1,y0=y0,y1=y1:(x+(r0+(r1-r0)*v)*np.sin(u*2*np.pi),y0+(y1-y0)*v,z+(r0+(r1-r0)*v)*np.cos(u*2*np.pi)),max(2*math.pi*(r0+r1)/2,.02),max(L,.01),lay,tint,n=(n,1),N=(max(24,n*3),max(2,int(L/.05)+1)),**k)
    def tube(s,P,r,n=6,lay='metal',tint=(1,1,1),**k):
        P=np.array(P,float)
        for a,b in zip(P,P[1:]):
            d=(b-a)/np.linalg.norm(b-a); x=np.cross((0,1,0) if abs(d[1])<.9 else (1,0,0),d); x/=np.linalg.norm(x); y=np.cross(d,x); s.patch(lambda u,v,a=a,b=b,x=x,y=y:[a[i]+(b-a)[i]*v+r*(x[i]*np.cos(-u*2*np.pi)+y[i]*np.sin(-u*2*np.pi)) for i in range(3)],2*math.pi*r,np.linalg.norm(b-a),lay,tint,n=(n,1),**k)
    def ring(s,R,r,n=14,m=6,lay='fabric',tint='#17171a',**k): # a ring lying flat: tyre
        s.patch(lambda u,v:((R+r*np.cos(v*2*np.pi))*np.sin(u*2*np.pi),r*np.sin(v*2*np.pi),(R+r*np.cos(v*2*np.pi))*np.cos(u*2*np.pi)),2*math.pi*R,2*math.pi*r,lay,tint,n=(n,m),N=(n*3,m*3),**k)
    # ---- grids
    def grid(s,p,n,fine=False):
        u,v=np.meshgrid(np.linspace(0,1,n[0]+1),np.linspace(0,1,n[1]+1)); X=p['f'](u,v); e=1e-3; du=p['f'](np.clip(u+e,0,1),v)-p['f'](np.clip(u-e,0,1),v); dv=p['f'](u,np.clip(v+e,0,1))-p['f'](u,np.clip(v-e,0,1)); Nn=np.cross(du,dv); l=np.linalg.norm(Nn,axis=-1,keepdims=True)
        if (l<1e-12).any(): # points where a side shrinks to nothing
            u2,v2=np.clip(u,.02,.98),np.clip(v,.02,.98); du=p['f'](u2+e,v2)-p['f'](u2-e,v2); dv=p['f'](u2,v2+e)-p['f'](u2,v2-e); N2=np.cross(du,dv); Nn=np.where(l<1e-12,N2,Nn); l=np.linalg.norm(Nn,axis=-1,keepdims=True)
        Nn=Nn/np.maximum(l,1e-12)
        if fine and p['disp'] is not None: X=X+Nn*p['disp'](u*p['lu'],v*p['lv'],u,v)[...,None]
        return X,Nn,u,v
    # ---- places in the picture
    def layout(s,size,pad=2):
        lo,hi=20.,900.
        for _ in range(30):
            d=(lo+hi)/2; ok=s.pack(size,d,pad)
            if ok: lo=d
            else: hi=d
        s.pack(size,lo,pad); s.size=size; s.dens=lo; return lo
    def pack(s,size,d,pad):
        R=[]
        for i,p in enumerate(s.P): w=max(3,int(round(p['lu']*d*p['imp']))); h=max(3,int(round(p['lv']*d*p['imp']))); t=h>w; R.append((min(w,h),max(w,h),i,t))
        R.sort(key=lambda r:(-r[0],-r[1])); sky=[(0,0,size)] # skyline: x, y, width
        for h,w,i,t in R:
            W,H=w+2*pad,h+2*pad; best=None
            for (W_,H_,tt) in((W,H,t),(H,W,not t)):
                for k in range(len(sky)):
                    x=sky[k][0]
                    if x+W_>size: continue
                    y=0; r=W_; j=k
                    while r>0 and j<len(sky): y=max(y,sky[j][1]); r-=sky[j][2]; j+=1
                    if y+H_>size: continue
                    c=(y+H_,x)
                    if best is None or c<best[0]: best=(c,x,y,W_,H_,tt)
            if best is None: return False
            _,x,y,W_,H_,tt=best; new=[]; 
            for a,b,c in sky:
                if a+c<=x or a>=x+W_: new.append((a,b,c)); continue
                if a<x: new.append((a,b,x-a))
                if a+c>x+W_: new.append((x+W_,b,a+c-x-W_))
            new.append((x,y+H_,W_)); new.sort(); m=[]
            for q in new:
                if m and m[-1][1]==q[1]: m[-1]=(m[-1][0],q[1],m[-1][2]+q[2])
                else: m.append(q)
            sky=m; p=s.P[i]; p['r']=(x+pad,y+pad,W_-2*pad,H_-2*pad); p['turn']=tt # turn: u runs down the picture
        return True
    def uv(s,p,u,v): # place in the picture, points from the top left, shares of 1
        x,y,w,h=p['r']; a,b=(v,u) if p['turn'] else (u,v); return np.stack([(x+.5+a*(w-1))/s.size,(y+.5+b*(h-1))/s.size],-1)
