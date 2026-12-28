from vscene import *
import groom
GROUPS=(0,1) # the big picture is made of these parts, sculpted one by one
CAM=dict(az=36,el=16,dist=8.2,fov=30,target=(0,.2,.1))
def mats(): return vmats.standard(skin=vmats.hide,skin2=vmats.membrane,gem=vmats.wet)
def fur(Q=1.):
    P,F,_=load(OUTD+'bat0_skin.bin'); P=P.astype(float); N=groom.normals(P,F); rng=np.random.RandomState(4); EY=np.array([.142,.415,1.672]); band=lambda v,w:ss(w,w+.02,np.abs(v))
    def dens(p):
        x=np.abs(p[:,0]); q=np.stack([x,p[:,1],p[:,2]],1); k=band(p[:,2]-.40,.055)*band(p[:,2]+.66,.048)*band(p[:,2]-.84,.040); k*=1-ss(.24,.20,x)*ss(.26,.30,p[:,1])*ss(-.76,-.70,p[:,2])*ss(.20,.14,p[:,2]); k*=ss(.070,.095,np.linalg.norm(q-EY,axis=1)); k*=1-.9*ss(1.84,1.89,p[:,2])*ss(.33,.29,p[:,1]); return k
    A,M=groom.scatter(P,N,F,int(210000*Q),rng,dens); z=A[:,2]; y=A[:,1]; x=np.abs(A[:,0]); hd=ss(1.22,1.42,z); mz=ss(1.62,1.86,z); ruff=ss(.60,1.0,z)*ss(1.42,1.20,z); ft=ss(-1.0,-1.2,z)*ss(.12,.2,x)
    near=np.minimum(np.minimum(np.abs(z-.40),np.abs(z+.66)),np.abs(z-.84)); L=((.062+.085*ruff)*(1-hd)+hd*(.052*(1-mz)+.018*mz))*(.42+.58*ss(.05,.20,near)); L=L*(1-.6*ft); no=np.array(vnoise(A[:,0]*7+3*vnoise(A[:,2]*5,2),1))*.5+.5*np.array(vnoise(A[:,2]*9+A[:,1]*5,3))
    nose=np.array([0,.30,1.95]); d1=groom.nz(A-nose)+np.array([0,.10,-.25]); d0=np.stack([.25*np.sign(A[:,0])*ss(.05,.2,x),-.22*np.ones(len(A)),-np.ones(len(A))],1); d=d1*hd[:,None]+d0*(1-hd[:,None])
    G_=groom.fur(A,M,L*(.75+.5*rng.rand(len(A))),d,rng,seg=7,lift=.30+.18*ruff,grav=.10+.12*ruff,clump=.050+.03*ruff,cl_amt=.6,frizz=.10,spread=.15,lenvar=.4)
    a,b,c=[np.array(rgb(h)) for h in('16062a','5c2690','b070b8')]; k=np.clip(.25+.6*no+.22*rng.randn(len(A))*.7,0,1)[:,None]; col=a*(1-k)+b*k; w=(.42*ruff*ss(.3,.9,no)+.25*ss(-.05,-.2,y)*(1-hd)+.15*mz)[:,None]; dk=ss(.20,.09,np.linalg.norm(np.stack([x,y,z],1)-EY,axis=1))[:,None]; col=col*(1-w)+c*w; col=col*(.65+.7*rng.rand(len(A),1))*(1-.65*dk); strands('fur',G_,.0034,.0009,groom.hair2('fur',G,rough=.34,root=.38,coat=.05),col=np.clip(col,.002,.92),taper=.45)
def build(view='main'):
    M=mats(); parts('bat0',M=M,skip=('eye',)); fur(.6 if view!='main' else 1.)
    wings(M,.42 if view=='main' else .10)
    for sd in(1,-1): eye((sd*.142,.415,1.672),.066,(sd*(.142+.45*4),.415-.02*4,1.672+.89*4),(.80,.12,.015),iris_r=.95,slit=.26,sclera=(.25,.03,.03),limbal=.80,glow=1.2,vein=.3,seed=3+sd,inner=(1.5,.62,.05))
    az={'back':152,'rear':155,'left':-90,'jet':60}.get(view,36); env(refl=.8); lights(az=az); return dict(bloom=.55)
def wings(M,a,at=(.28,.17)):
    "the two wings, turned up by a"
    for f in('skin2','horn'):
        P,F,C=load(OUTD+'bat1_%s.bin'%f); m=bpy.data.materials.get(f) or M[f]()
        for sd in(1,-1):
            k=(P[F][:,:,0]*sd>0).all(1); u=np.unique(F[k]); r=np.zeros(len(P),int); r[u]=np.arange(len(u)); Q=P[u].astype(float); x=Q[:,0]*sd-at[0]; y=Q[:,1]-at[1]; c,s_=math.cos(a),math.sin(a); Q[:,0]=(at[0]+x*c-y*s_)*sd; Q[:,1]=at[1]+x*s_+y*c; mesh('wing%d%s'%(sd,f),Q,r[F[k]],m,attrs={'Col':C[u,:3],'cav':C[u,3],'edge':C[u,4]})
VIEWS=dict(nose=dict(az=30,el=10,fov=11,target=(.05,.42,1.55)),mid=dict(az=60,el=30,fov=13,target=(.15,.3,-.1)))
LOW=dict(tris=5000,groups=['0','1'],share=[.72,.28],hard=60)

def lowmats(): M=mats(); M['eye']=lambda:vmats.painteye('eye',(.142,.415,1.672),(.45,-.02,.89),ir=.93,pupil=(.17,.72),iris=(1.,.22,.02),inner=(1.,.62,.08),white=(.25,.03,.03)); return M
