import sys,time; sys.path.insert(0,'.')
from cloth import *; import faces
out=sys.argv[1]; T0=time.time(); b=Full(faces.brute(),'m',headk=1.05); reset(1100,1300,20)
A=Areas(b); used=np.unique(b.F); r=np.full(len(b.V),-1); r[used]=np.arange(len(used)); V,F=subdivide(b.V[used],r[b.F],None,1); print('sub',len(V),round(time.time()-T0,1)); N=vnormals(V,F)
nk=b.J['Neck'][1]
# shirt: trunk and arms down to the wrist, from the neck to the hips
def val(P): t=A.arm(P); a=A.armness(P); y=P[:,1]; hem=(y-8.9); neck=(nk+.15+.35*np.clip(-P[:,2],-.6,1.)-y)*1.; cuff=(1.80-t)*2.8; return np.minimum(np.minimum(neck,np.where(a>0,cuff,9.)),np.where(a>0,9.,hem))
u,f=region(V,F,None,val(V)); P=V[u]+N[u]*.14; P,bd=snap(P,f,val); t=A.arm(P); a=A.armness(P); y=P[:,1]
pin=np.maximum(ss(1.70,1.80,t)*(a>0),ss(nk-.35,nk-.05,y)*(a<0)); pin=np.maximum(pin,(a<0)*ss(9.45,9.35,y)*ss(9.0,9.1,y)*0)
t1=time.time(); Q=simulate(P,f,[(b.V[used],r[b.F])],pin=pin,grow=.09,frames=int(sys.argv[2]) if len(sys.argv)>2 else 40); print('shirt',len(P),'points',round(time.time()-t1,1),'s'); 
def val2(P): y=P[:,1]; return np.where(A.armness(P)>0,-9,np.minimum(10.1-y,y-1.35))
u,f2=region(V,F,None,val2(V)); P2=V[u]+N[u]*.16; P2,bd=snap(P2,f2,val2); y=P2[:,1]; pin=np.maximum(ss(9.7,9.95,y),ss(1.75,1.5,y)); t1=time.time(); Q2=simulate(P2,f2,[(b.V[used],r[b.F])],pin=pin,grow=.09,frames=int(sys.argv[2]) if len(sys.argv)>2 else 40); print('trousers',len(P2),round(time.time()-t1,1),'s')
np.savez('../tmp/cloth.npz',Q=Q,f=f,Q2=Q2,f2=f2)
g=G('a'); M1=g.out(g.pbr(base=(.55,.35,.28),rough=.5)); g=G('b'); M2=g.out(g.pbr(base=(.32,.34,.40),rough=.8)); g=G('c'); M3=g.out(g.pbr(base=(.13,.10,.08),rough=.8))
mesh('body',b.V,b.F,M1,sub=1); mesh('shirt',Q,f,M2,sub=1); mesh('trousers',Q2,f2,M3,sub=1)
area([-9,20,14],[0,9,0],5,7000); area([12,10,14],[0,9,0],8,1500,(.8,.9,1)); area([8,14,-12],[0,9,0],4,6000,(.6,.7,1)); world(k=3.); camera([0,9.2,0],19.0,60.); render(out); print('all',round(time.time()-T0,1))
