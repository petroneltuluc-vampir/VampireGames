from vscene import *
import groom
CAM=dict(az=30,el=18,dist=6.6,fov=30,target=(0,.06,-.05))
def mats(): return vmats.standard(skin=vmats.hide,skin2=vmats.membrane,gem=vmats.wet,eye=lambda:vmats.glow('glow',4.,.1))
def fur(Q=1.):
    import glob; f=[x for x in glob.glob(OUTD+'bat_skin.bin')+glob.glob(OUTD+'bath0_skin.bin')][-1]; P,F,_=load(f); P=P.astype(float); N=groom.normals(P,F); rng=np.random.RandomState(4); EY=np.array([.074,.128,.588])
    def dens(p): q=np.stack([np.abs(p[:,0]),p[:,1],p[:,2]],1); k=ss(.026,.036,np.linalg.norm(q-EY,axis=1)); return k*(1-.9*ss(.655,.68,p[:,2]))
    A,M=groom.scatter(P,N,F,int(90000*Q),rng,dens); x,y,z=np.abs(A[:,0]),A[:,1],A[:,2]; hd=ss(.42,.50,z); mz=ss(.58,.67,z); ruff=ss(.18,.34,z)*ss(.52,.42,z); L=((.042+.040*ruff)*(1-hd)+hd*(.024*(1-mz)+.008*mz))*(1-.5*ss(-.42,-.52,z)); no=np.array(vnoise(A[:,0]*18+3*vnoise(A[:,2]*12,2),1))*.5+.5*np.array(vnoise(A[:,2]*22+A[:,1]*12,3))
    d1=groom.nz(A-np.array([0,.07,.72]))+np.array([0,.10,-.25]); d0=np.stack([.25*np.sign(A[:,0])*ss(.02,.09,x),-.22*np.ones(len(A)),-np.ones(len(A))],1); d=d1*hd[:,None]+d0*(1-hd[:,None])
    G_=groom.fur(A,M,L*(.75+.5*rng.rand(len(A))),d,rng,seg=5,lift=.28+.16*ruff,grav=.10+.10*ruff,clump=.022,cl_amt=.6,frizz=.10,spread=.15,lenvar=.4)
    a,b,c=[np.array(rgb(h)) for h in('120c0e','4a3632','a08a7a')]; k=np.clip(.25+.6*no+.16*rng.randn(len(A)),0,1)[:,None]; col=a*(1-k)+b*k; w=(.55*ruff*ss(.10,-.02,y))[:,None]; col=col*(1-w)+c*w; col=col*(.65+.7*rng.rand(len(A),1)); strands('fur',G_,.0019,.0005,groom.hair2('fur',G,rough=.36,root=.45,coat=.05),col=np.clip(col,.002,.92),taper=.45)
def build(view='main'):
    M=mats(); parts('bat',M=M); fur(.7); az={'back':152,'below':30}.get(view,36); env(refl=.8); lights(c=(0,.1,0),az=az); return dict(bloom=.5)
VIEWS=dict(nose=dict(az=26,el=6,fov=9,target=(0,.10,.45)),back=dict(az=155,el=30),below=dict(az=25,el=-35),top=dict(az=0,el=85))
def lowmats():
    M=mats(); return M
LOW=dict(tris=1500,groups=['0','1'],share=[.62,.38],hard=70,close=.010,least=.02,cage=.03,reach=.12)
COPIES={'1':[(1,0),(-1,0)],'0':[(1,0),(-1,0)]}
