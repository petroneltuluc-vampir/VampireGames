# the city as a drawing: flat colours for every part, crisp shadows, and ink as a distance (fourth channel: 1 on a line, 0 four points away)
import sys,os,numpy as np,cv2; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/ct/'; sys.path.insert(0,S+'py')
from scipy.ndimage import distance_transform_edt as edt, minimum_filter, maximum_filter, median_filter, uniform_filter
from post import srgb,lin,ss,pn,down
import colorsys
REACH=4. # points of the small sheet that the ink distance covers
def hexl(h): h=h.lstrip('#'); return lin(np.array([int(h[i:i+2],16)/255 for i in(0,2,4)],np.float32))
def pop(c,sat=1.75,lo=.03,g=.80): # a drab colour (linear) becomes a clear one
    q=srgb(np.asarray(c,np.float32)); h,s,v=colorsys.rgb_to_hsv(*[float(x) for x in q]); s=min(.80,s*sat); v=min(.95,lo+v**g); return lin(np.array(colorsys.hsv_to_rgb(h,s,v),np.float32))
def labels(idd,tile):
    L=np.round(idd.astype(np.float32)*1000).astype(np.int32); m='wrap' if tile else 'nearest'; pure=(minimum_filter(L,3,mode=m)==maximum_filter(L,3,mode=m))
    # specks between two parts are no parts of their own
    n=np.bincount(L[pure].clip(0)); big=np.zeros(L.max()+2,bool); big[:len(n)]=n>6; pure&=big[L.clip(0)]
    if tile: q=np.pad(pure,64,mode='wrap'); Q=np.pad(L,64,mode='wrap'); _,(iy,ix)=edt(~q,return_indices=True); return Q[iy,ix][64:-64,64:-64]
    _,(iy,ix)=edt(~pure,return_indices=True); return L[iy,ix]
def shadow(z,ppm,tile,sx=.55,sy=.95,far=.45): # light from above left: how much higher things stand in the way
    h,w=z.shape; out=np.zeros((h,w),np.float32); n=int(far*ppm)
    for t in range(2,n,2):
        dx,dy=int(round(t*sx)),int(round(t*sy)); q=np.roll(z,(dy,dx),(0,1)); 
        if not tile: q[:dy]=z[:dy]; 
        out=np.maximum(out,q-t/ppm*.95-z)
    return out
def ink(edges,extra,w): # edges: list of (mask, half width in points of the big picture); returns the distance picture of the small sheet
    d=np.full(edges[0][0].shape,99.,np.float32)
    for m,hw in edges:
        if m.any(): d=np.minimum(d,edt(~m).astype(np.float32)-hw+extra)
    return d
def rim(L): # points at the border between two parts (both sides)
    a=np.zeros(L.shape,bool); q=L[:,1:]!=L[:,:-1]; a[:,1:]|=q; a[:,:-1]|=q; q=L[1:]!=L[:-1]; a[1:]|=q; a[:-1]|=q; return a
GLASS=hexl('#1d2140'); SHINE=hexl('#39427a')
def front(name,wall=None,tile=True,sat=1.75,recolor=None):
    d=np.load(S+'cells/'+name+'.npz'); a=d['alb'].astype(np.float32); N=d['nor'].astype(np.float32); m=d['msc'].astype(np.float32); D=d['dep'].astype(np.float32); z=D[...,0]; h,w=z.shape; x0,x1,y0,y1=[float(v) for v in d['box']]; ppm=w/(x1-x0); L=labels(D[...,2],tile); gl=m[...,2]
    U,inv=np.unique(L,return_inverse=True); inv=inv.reshape(L.shape); k=len(U); cnt=np.bincount(inv.ravel(),minlength=k).astype(float); zz=np.bincount(inv.ravel(),z.ravel(),k)/cnt; isg=np.bincount(inv.ravel(),gl.ravel(),k)/cnt>.5; nz=np.bincount(inv.ravel(),N[...,2].ravel(),k)/cnt
    col=np.zeros((k,3),np.float32); o=np.argsort(inv.ravel(),kind='stable'); q=np.split(a.reshape(-1,3)[o],np.cumsum(cnt.astype(int))[:-1])
    for i in range(k): col[i]=np.median(q[i],0)
    big=np.argmax(np.where(zz<.02,cnt,0)); C=np.array([pop(c,sat) for c in col]); 
    if wall is not None: C[big]=hexl(wall)
    if recolor: C=recolor(C,col,zz,U)
    # the same material keeps one colour: parts of nearly the same colour become the same
    for i in np.argsort(-cnt):
        s=(np.abs(srgb(C)-srgb(C[i])).max(1)<.055)&~isg; s[big]=False; 
        if i!=big and not isg[i]: C[s]=C[i]
    C[isg]=GLASS; out=C[inv]; g=isg[inv]
    # three tones: faces that look up, faces that look down or lie in a shadow
    r=max(1,int(.006*ppm)); Ns=cv2.GaussianBlur(N,(0,0),r*1.); Ns/=np.maximum(np.linalg.norm(Ns,axis=-1,keepdims=True),1e-3); flat=(inv==big); up=(Ns[...,1]>.42)&~flat; dn=(Ns[...,1]<-.38)&~flat; lt=(Ns[...,0]<-.55)&~flat; rt=(Ns[...,0]>.55)&~flat; sh=shadow(cv2.medianBlur(z.astype(np.float32),5),ppm,tile)>.012; sh=cv2.medianBlur(sh.astype(np.uint8),9)>0
    tone=np.ones((h,w),np.float32); tone[up|lt]=1.28; tone[dn|rt]=.62; tone[sh]=.55; tone=cv2.medianBlur(tone,5) if h<4000 else tone; out=out*np.where(g,np.where(sh,.75,1.),tone)[...,None]
    # glass: two slanting bands of light in every pane
    yy,xx=np.mgrid[0:h,0:w]; b=((xx*.8+yy*1.0)/ppm); band=((b%1.15)<.16)|(((b+.86)%1.15)<.05); out=np.where((g&band&~sh)[...,None],SHINE,out)
    # ink: thick where a part stands well in front of the next, thin elsewhere
    mx=maximum_filter(z,5,mode='wrap' if tile else 'nearest'); mn=minimum_filter(z,5,mode='wrap' if tile else 'nearest'); R=rim(L); st=mx-mn; same=np.zeros_like(R); 
    cdiff=np.zeros((h,w),np.float32); cs=srgb(C)[inv]; 
    for ax in(0,1): q=np.abs(np.diff(cs,axis=ax)).max(-1); cdiff[(slice(1,None),) if ax==0 else (slice(None),slice(1,None))]=np.maximum(cdiff[(slice(1,None),) if ax==0 else (slice(None),slice(1,None))],q)
    cdiff=maximum_filter(cdiff,3); thick=R&(st>.045); mid=R&(st>.010)&~thick; thin=R&(cdiff>.05)&~thick&~mid; return dict(rgb=out,d=ink([(thick,2.2),(mid,1.1),(thin,.4)],0.,w),glass=g,ppm=ppm)
def sheet(p,w,h): # the small pictures: colour + ink distance, glass
    H,W=p['d'].shape; k=W/w; A=srgb(down(p['rgb'],w,h)); d=down(p['d'],w,h)/k; return np.clip(np.concatenate([A,(1-(d+.0)/REACH)[...,None]],-1),0,1),down(p['glass'].astype(np.float32),w//2,h//2)
def preview(A,scale=3,half=.75): # what the game shows from close by
    h,w=A.shape[:2]; B=cv2.resize(A.astype(np.float32),(w*scale,h*scale),interpolation=cv2.INTER_LINEAR); d=(1-B[...,3])*REACH; f=1/scale; k=np.clip((half-d)/f+.5,0,1)[...,None]; return B[...,:3]*(1-k)+np.array([.05,.035,.07])*k
if __name__=='__main__':
    from PIL import Image
    for n in sys.argv[1:]:
        p=front(n,tile=n.startswith(('win','wall','tower'))); h,w=p['d'].shape; A,g=sheet(p,w//2,h//2); Image.fromarray((preview(A,2)*255).astype(np.uint8)).save(S+f'cpic/{n}.png'); print(n,A.shape)
