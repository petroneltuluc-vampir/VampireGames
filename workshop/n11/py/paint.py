# colours of the patches, photo-like and comic: paint.paint(kit, light) -> two pictures (h,w,4) as bytes
from pk import *
_T={}
def tex(lay):
    if lay not in _T:
        z=np.load(S+'ho/tex/%s.npz'%lay); c=np.concatenate([z['col'].astype(np.float32),z['flat'].astype(np.float32),z['ink'].astype(np.float32)[...,None],z['ny'].astype(np.float32)[...,None],z['nx'].astype(np.float32)[...,None]],2); L=[c]
        while L[-1].shape[0]>8: a=L[-1]; L.append((a[::2,::2]+a[1::2,::2]+a[::2,1::2]+a[1::2,1::2])/4)
        _T[lay]=L
    return _T[lay]
def look(lay,U,V,step): # step: points of the big picture per point here
    L=tex(lay); l=min(max(math.log2(max(step,1.)),0),len(L)-1); k=int(round(l)); a=L[k]; n=a.shape[0]; X=(U%1)*n-.5; Y=((1-V)%1)*n-.5; return np.stack([map_coordinates(a[...,i],[Y,X],order=1,mode='grid-wrap') for i in range(a.shape[-1])],-1)
def paint(s,light=None,inkpx=1.5):
    Z=s.size; real=np.zeros((Z,Z,3),np.float32); com=np.zeros((Z,Z,3),np.float32); lamp=np.zeros((Z,Z),np.float32); done=np.zeros((Z,Z),bool); lc=np.zeros((Z,Z),np.float32); q2=lambda a,sg,w,h:gaussian_filter(a,min(sg,min(w,h)/5),mode='nearest')
    for i,p in enumerate(s.P):
        x,y,w,h=p['r']; a,b=np.meshgrid((np.arange(w))/max(w-1,1),(np.arange(h))/max(h-1,1)); u,v=(b,a) if p['turn'] else (a,b); um,vm=u*p['lu'],v*p['lv']; pw=(h if p['turn'] else w); ph=(w if p['turn'] else h)
        if p['px']: q=p['px']; U=(q[0]+(q[2]-q[0])*u)/1024; V=1-(q[3]+(q[1]-q[3])*v)/1024; st=max((q[2]-q[0])/max(pw,1),(q[3]-q[1])/max(ph,1))
        else: U=um/p['size'][0]+p['off'][0]; V=vm/p['size'][1]+p['off'][1]; st=1024/p['size'][0]*p['lu']/max(pw,1)
        t=look(p['lay'],U,V,st*.8); col=t[...,:3]*p['t']; flat=t[...,3:6]*p['t']; ink=t[...,6]; ny=t[...,7]
        if p['fx']: col,flat,ink=p['fx'](col,flat,ink,um,vm,u,v,p['seed'])
        col=col*np.clip(1+.6*ny,.5,1.5)[...,None]
        if p['glow']: col=np.broadcast_to(np.array([.105,.085,.07]),col.shape); flat=col
        if p['lay'] in('wood','plank'): flat=flat*.25+.75*flat.mean((0,1),keepdims=True)
        r=(slice(y,y+h),slice(x,x+w)); L=np.ones((h,w),np.float32); G=np.zeros((h,w),np.float32)
        if light is not None and not p['glow'] and not p['grp']: # quiet the light inside its own patch
            f=light['sky'][r].astype(np.float32); g=light['lamp'][r].astype(np.float32); sg=.9 if p['disp'] is not None else 1.3; q=lambda a:gaussian_filter(a,min(sg,min(w,h)/6),mode='nearest'); L=q(f); G=q(g)
        if p['glow']: G=np.full((h,w),9.,np.float32)
        real[r]=col*(1. if p['glow'] else (.16+.98*np.clip(L,0,1.1))[...,None]); lamp[r]=G
        k=.30+.70*ss(.05,.62,q2(L,5,w,h)); e=np.minimum(np.minimum(um,p['lu']-um),np.minimum(vm,p['lv']-vm))*s.dens*p['imp']; bd=ss(inkpx+.7,inkpx-.5,e) if p['ink'] and min(p['lu'],p['lv'])>.05 else 0.
        com[r]=flat*(1. if p['glow'] else k[...,None])*(1-.80*np.maximum(np.clip(ink,0,1),bd)[...,None]); lc[r]=q2(G,7,w,h); done[r]=True
    # edges run on into the free space
    from scipy.ndimage import distance_transform_edt
    j=distance_transform_edt(~done,return_distances=False,return_indices=True); real=real[j[0],j[1]]; com=com[j[0],j[1]]
    by=lambda c,l:np.concatenate([(srgb(c)*255+.5).clip(0,255).astype(np.uint8),(np.sqrt(np.clip(l[j[0],j[1]]/LAMPMAX,0,1))*255+.5).astype(np.uint8)[...,None]],2); return by(real,lamp),by(com,lc)
LAMPMAX=1.6
