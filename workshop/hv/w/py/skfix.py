# a skirt that stays in front of the legs: skfix.py who front_hem [thin] ; changes out/<who>.low.npz (the first state is kept as <who>.low0.npz)
import sys,os,shutil,numpy as np; from scipy.spatial import cKDTree
who,hem=sys.argv[1],float(sys.argv[2]); thin=float(sys.argv[3]) if len(sys.argv)>3 else .62; f='../out/%s.low.npz'%who; f0='../out/%s.low0.npz'%who
if not os.path.exists(f0): shutil.copy(f,f0)
z=dict(np.load(f0,allow_pickle=True)); P=z['P']*10.; N=z['N']; n0=int(z['n0']); nb=len(z['bp']); W=np.zeros((len(P),nb)); np.put_along_axis(W,z['B'].astype(int),z['W'],1); ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
import fig; BN=fig.BN; BI=fig.BI; sk=np.arange(len(P))>=n0; hull=~sk; print('hull',hull.sum(),'skirt',sk.sum(),'y',P[sk][:,1].min().round(2),P[sk][:,1].max().round(2))
# bones of the leg in the rest pose, from the points of the leg themselves
LB=[BI[a+b] for a in('L_','R_') for b in('Thigh','Calf')]+[BI['Pelvis']]; low_=W[:,LB].sum(1)>.55; leg=hull&(P[:,1]<10.6)&(P[:,1]>1.)&low_; X=P[leg]; axis={}
for s in(-1,1):
    q=X[X[:,0]*s>.02]; ys=np.arange(1.5,10.6,.35); c=np.array([[q[np.abs(q[:,1]-y)<.45][:,i].min()/2+q[np.abs(q[:,1]-y)<.45][:,i].max()/2 for i in(0,2)] for y in ys]); axis[s]=(ys,c)
def ax(p): o=np.zeros_like(p); o[:,1]=p[:,1]; [o.__setitem__((p[:,0]*s>0,i),np.interp(p[p[:,0]*s>0,1],axis[s][0],axis[s][1][:,j])) for s in(-1,1) for j,i in enumerate((0,2))]; return o
A=ax(P); k=1-(1-thin)*ss(hem+.1,hem+.9,P[:,1])*ss(10.5,9.6,P[:,1])*low_; Q=P.copy(); Q[hull]=A[hull]+(P[hull]-A[hull])*k[hull][:,None]; Q[:,1]=P[:,1]
# the back seam: both edges meet
an=np.arctan2(P[:,0],P[:,2]-.15); e=sk&(np.abs(np.abs(an)-np.pi)<.042); print('seam points',e.sum()); Q[e,0]=-np.sign(P[e,0])*.012
top=sk&(P[:,1]>P[sk][:,1].max()-.10); Q[top,1]+=float(os.environ.get('UP','.0'))
# weights of the cloth: those of the leg right below, in the middle a mixture of both legs
HU=hull&low_; T=cKDTree(P[HU]); q=P[sk]; d,i=T.query(q,k=14); w=1/(d+.10)**2; w/=w.sum(1,keepdims=True); WB=(W[HU][i]*w[...,None]).sum(1); L=ss(-.75,.75,q[:,0]); M=WB.copy(); l,r=[[BI[s+'_'+n] for n in('Thigh','Calf')] for s in 'LR']
for a,b in zip(l,r): t=WB[:,a]+WB[:,b]; M[:,a]=t*L; M[:,b]=t*(1-L)
old=W[sk]; far=ss(.25,1.1,d[:,0]); below=ss(hem+.3,hem-1.2,q[:,1]); f_=np.clip(far*.6+below*.8,0,1)[:,None]; W[sk]=M*(1-f_)+old*f_
es=e[sk]; ws=W[sk]; m=ws[es]; 
for a,b in zip(l,r): t=(m[:,a]+m[:,b])/2; m[:,a]=t; m[:,b]=t
ws[es]=m; W[sk]=ws
o=np.argsort(-W,1)[:,:3]; w=np.take_along_axis(W,o,1); w/=w.sum(1,keepdims=True); z['B']=o; z['W']=w; z['P']=Q/10; np.savez(f,**z); print('saved',who)
