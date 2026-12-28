# distance fields of the moon people: the body (coarse) and the face (fine). gridm.py falx:1 marea:1
import sys; sys.path.insert(0,'.')
import faces, time; from body import *
from scipy.ndimage import label,distance_transform_edt,binary_dilation
def fill(b):
    "the hollow of the mouth gets filled: only the outside of the head counts"
    D=b.D; h=b.gh; L,n=label(D>.010); out=set(np.unique(np.concatenate([L[0].ravel(),L[-1].ravel(),L[:,:,-1].ravel()])))-{0}; cav=(L>0)&~np.isin(L,list(out)); s=np.bincount(L.ravel()); big=[i for i in range(1,n+1) if i not in out and s[i]>400]; cav=np.isin(L,big); print('  hollows filled',[int(s[i]) for i in big]); solid=(D<=0)|binary_dilation(cav,iterations=2)&(D<.03)|cav; e=distance_transform_edt(solid)*h-.5*h; m=binary_dilation(cav,iterations=4); D=np.where(m,np.minimum(D,-e),D); b.D=np.where(binary_dilation(cav,iterations=6),gaussian_filter(D,.6),D).astype(np.float32)
for a in sys.argv[1:]:
    if ':' not in a: continue
    n,k=a.split(':'); t=time.time(); b=faces.moon_body(n,int(k)); b.grid(lo=(-3.4,3.6,-2.6),hi=(3.4,10.4,2.8)); b.save('../cc/%s.grid'%n); u=b.up
    e=b.eyes['l']; print(n,'up',u,'eye',np.round(e[0],3),'R',round(e[1],3),'shoulder',np.round(b.shoulder,2)); L=vmask(b,'lips')>.5; v=b.V[L]; print('  lips',v.min(0).round(3),v.max(0).round(3)); er=vmask(b,'ears')>.5; q=b.V[er&(b.V[:,0]>0)]; print('  ear',q.min(0).round(3),q.max(0).round(3)); 
    for y in (np.arange(5.0,10.3,.25) if 'marks' in sys.argv else ()):
        c=np.array([[0,y,z] for z in np.arange(-1.6,2.4,.02)]); d=b.d(c); i=np.where(d<0)[0]; c2=np.array([[x,y,.2] for x in np.arange(0,2.4,.02)]); j=np.where(b.d(c2)<0)[0]; c3=np.array([[.36,y,z] for z in np.arange(0,2.4,.02)]); k3=np.where(b.d(c3)<0)[0]; print('  y%.2f front %.2f back %.2f | half width at z.2 %.2f | front at x.36 %.2f'%(y,c[i[-1]][2] if len(i) else 0,c[i[0]][2] if len(i) else 0,c2[j[-1]][0] if len(j) else 0,c3[k3[-1]][2] if len(k3) else 0))
    b.grid(lo=(-1.05,6.9+u,-.25),hi=(1.05,9.3+u,1.95),h=.0165,smooth=.55); fill(b); b.save('../cc/%s.face.grid'%n); print('  %.0fs'%(time.time()-t))
