# a MakeHuman body put exactly on the skeleton of the game (bind pose), in workshop units (1 = 10 cm)
import sys,os,json,math,numpy as np
BL='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/bl/py/'; W='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/hv/w/'
if BL not in sys.path: sys.path.append(BL)
import mh, ppl
from body import Body, ss
from scipy.spatial import cKDTree
PP=ppl.People(); BN=[b.replace('Bip01_','').replace('Bip01','Root') for b in PP.J['bones']]; BI={b:i for i,b in enumerate(BN)}
RIGW=json.load(open(mh.D+'rigs/standard/weights.default.json'))['weights']
def skeleton(sex): P=PP.J['people']['me' if sex=='m' else 'vampF']; M=ppl.bind(PP.J,P); return M,P
def rot(a,b):
    "the smallest turn from direction a to b"
    a=a/np.linalg.norm(a); b=b/np.linalg.norm(b); v=np.cross(a,b); c=a@b; K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); return np.eye(3)+K+K@K/(1+c)
def axis(u,a):
    u=np.asarray(u,float)/np.linalg.norm(u); K=np.array([[0,-u[2],u[1]],[u[2],0,-u[0]],[-u[1],u[0],0]]); return np.eye(3)+math.sin(a)*K+(1-math.cos(a))*K@K
def along(u,s,k):
    "stretch by s along u, by k across"
    u=u/np.linalg.norm(u); return k*np.eye(3)+(s-k)*np.outer(u,u)
def rbname(n):
    s='L_' if n.endswith('.L') else 'R_' if n.endswith('.R') else ''; q=n.split('.')[0]
    for a,b in (('upperarm','UpperArm'),('lowerarm','Forearm'),('wrist','Hand'),('metacarpal','Hand'),('finger','Hand'),('upperleg','Thigh'),('lowerleg','Calf'),('foot','Foot'),('toe','Toe0'),('clavicle','Clavicle'),('shoulder01','Clavicle')):
        if q.startswith(a): return s+b
    return {'spine05':'Pelvis','root':'Pelvis','pelvis':'Pelvis','spine04':'Spine','spine03':'Spine1','spine02':'Spine1','spine01':'Spine2','breast':'Spine2','neck01':'Neck','neck02':'Neck','neck03':'Head'}.get(q,'Head')
class Full(Body):
    """h: mh.Human. curl: how far the fingers close (list for thumb..little, or one number); spread; headk: size of the head; shoulders: metres added to each side; arms/legs: thickness"""
    def __init__(s,h,sex,curl=.35,spread=.0,headk=1.05,shoulders=0.,armk=1.,legk=1.,handk=1.,neckk=1.,clawk=0.,shape=None):
        s.h=h; s.sex=sex; M,P=skeleton(sex); J={n:M[i][:3,3]*10 for n,i in BI.items()}; R={n:M[i][:3,:3] for n,i in BI.items()}; s.RB=J; s.RR=R; c=lambda n:h.center('joint-'+n)
        # fingers first, still in the pose of the base body
        nv=len(h.V); w={k:np.zeros(nv) for k in RIGW}
        for k,l in RIGW.items():
            if len(l): a=np.array(l); w[k][a[:,0].astype(int)]=a[:,1]
        cu=[curl]*5 if np.isscalar(curl) else curl
        for sd,sg in (('L',1),('R',-1)):
            l=sd.lower(); palm=np.cross(c(l+'-finger-2-1')-c(l+'-hand'),c(l+'-finger-5-1')-c(l+'-hand'))*sg; palm/=np.linalg.norm(palm) # out of the back of the hand
            for f in range(1,6):
                T=np.eye(4); V0=h.V.copy(); D=np.zeros_like(h.V); W_=np.zeros(nv)
                for j in range(1,4):
                    a=c('%s-finger-%d-%d'%(l,f,j)); b=c('%s-finger-%d-%d'%(l,f,j+1)); d=b-a; ax=np.cross(d,palm) if f>1 else np.cross(d,palm*.35+np.array([sg*.9,0,0])); ang=-cu[f-1]*(1.0 if f>1 else .6)*(.75 if j==1 else 1.)*(1-clawk*(j==1)*1.6)
                    if j==1: T=np.eye(4)
                    Rm=axis(ax,ang); 
                    if j==1 and f>1 and spread: Rm=axis(palm,spread*(f-3.4)*sg)@Rm
                    X=np.eye(4); X[:3,:3]=Rm; X[:3,3]=a-Rm@a; T=T@X; wk=w.get('finger%d-%d.%s'%(f,j,sd)); D+=wk[:,None]*((V0@T[:3,:3].T)+T[:3,3]); W_+=wk
                h.V=V0*(1-W_[:,None])+D
        hipM=(c('l-upper-leg')+c('r-upper-leg'))/2; hipR=(J['L_Thigh']+J['R_Thigh'])/2; k=(J['Neck'][1]-hipR[1])/(c('neck')[1]-hipM[1]); s.k=k; A={}
        def seg(n,a,b,A0,B0,th=1.,extra=None): # segment a-b of the base body goes to A0-B0
            Q=rot(b-a,B0-A0)@along(b-a,np.linalg.norm(B0-A0)/np.linalg.norm(b-a),k*th); Q=Q if extra is None else extra@Q; A[n]=(Q,A0-Q@a)
        I=np.eye(3)*k; tn=np.array([0,0,J['Neck'][2]-k*c('neck')[2]]); A['Pelvis']=(I,hipR-k*hipM); zt=A['Pelvis'][1][2]
        for n,q in (('Spine',.33),('Spine1',.66),('Spine2',1.)): A[n]=(I,A['Pelvis'][1]*np.array([1,1,0])+np.array([0,0,zt*(1-q)+tn[2]*q]))
        A['Neck']=(np.diag([k*neckk,k,k*neckk]),J['Neck']-np.array([k*neckk,k,k*neckk])*c('neck')); hk=k*headk; hp=c('head'); A['Head']=(np.eye(3)*hk,(A['Spine2'][1]+k*hp)-hk*hp); s.hk=hk
        for sd,sg in (('L',1),('R',-1)):
            l=sd.lower(); q=sd+'_'; sh=k*c(l+'-shoulder')+A['Spine2'][1]; tgt=J[q+'UpperArm']+np.array([sg*shoulders*10,0,0]); d=tgt-sh; A[q+'Clavicle']=(I,A['Spine2'][1]+d*np.array([1,1,.6])); s.sho=tgt; up=J[q+'Forearm']-J[q+'UpperArm']; el=tgt+up; wr=el+J[q+'Hand']-J[q+'Forearm']
            seg(q+'UpperArm',c(l+'-shoulder'),c(l+'-elbow'),tgt,el,armk); seg(q+'Forearm',c(l+'-elbow'),c(l+'-hand'),el,wr,armk)
            a=c(l+'-hand'); b=(c(l+'-finger-3-1')+c(l+'-finger-4-1'))/2 if False else c(l+'-finger-3-1'); Q=rot(b-a,R[q+'Hand'][:,0]); pm=np.cross(c(l+'-finger-2-1')-a,c(l+'-finger-5-1')-a)*sg; pm=Q@pm; pm/=np.linalg.norm(pm); x=R[q+'Hand'][:,0]; want=s.palm(sex,sd); want=want-x*(want@x); want/=np.linalg.norm(want); pm=pm-x*(pm@x); pm/=np.linalg.norm(pm); ang=math.atan2(np.cross(pm,want)@x,pm@want); Q=axis(x,ang)@Q*k*handk; A[q+'Hand']=(Q,wr-Q@a); s.roll=ang
            seg(q+'Thigh',c(l+'-upper-leg'),c(l+'-knee'),J[q+'Thigh'],J[q+'Calf'],legk); seg(q+'Calf',c(l+'-knee'),c(l+'-ankle'),J[q+'Calf'],J[q+'Foot'],legk)
            a=c(l+'-ankle'); t=c(l+'-toe-3-1'); d=t-a; d[1]=0; want=J[q+'Toe0']-J[q+'Foot']; want[1]=0; Q=rot(d,want); g=h.V[h.verts('body')][:,1].min(); sy=J[q+'Foot'][1]/(a[1]-g); Q=Q@np.diag([k*legk,sy,k*legk]); A[q+'Foot']=(Q,J[q+'Foot']-Q@a); A[q+'Toe0']=A[q+'Foot']
            for n,v in ((q+'UpperArm',tgt),(q+'Forearm',el),(q+'Hand',wr)): J[n]=v
            J[q+'Clavicle']=J[q+'Clavicle']+np.array([sg*shoulders*4,0,0])
        WT=np.zeros((nv,len(BN))); 
        for n,v in w.items(): WT[:,BI[rbname(n)]]+=v
        t=WT.sum(1); lost=t<1e-4; 
        if lost.any(): # helper points without weights take those of the nearest body point
            b=h.verts('body'); _,i=cKDTree(h.V[b]).query(h.V[lost]); WT[lost]=WT[b[i]]; t=WT.sum(1)
        WT/=t[:,None]
        for q in 'lr': # eyes, lashes and teeth belong to the head
            for g in ('helper-%s-eye'%q,'helper-%s-eyelashes-1'%q,'helper-%s-eyelashes-2'%q,'helper-upper-teeth','helper-lower-teeth','helper-tongue'): v=h.verts(g); WT[v]=0; WT[v,BI['Head']]=1
        V=np.zeros_like(h.V)
        for n,(Q,tr) in A.items(): i=BI[n]; k_=WT[:,i]>0; V[k_]+=WT[k_,i,None]*(h.V[k_]@Q.T+tr)
        if shape: V=shape(V,WT,BI,J) # last changes of the figure (waist, belly, chest ...)
        s.A=A; h.V=V; s.V=V; s.WT=WT; kb=h.G=='body'; s.fi=np.where(kb)[0]; s.F=h.F[kb]; s.UV=h.VT[h.FT[kb]]; s.J=J; s.used=np.unique(s.F); s.eyes={}
        for sd in 'lr':
            v=h.V[h.verts(f'helper-{sd}-eye')]; ce=(v.min(0)+v.max(0))/2; R_=(v[:,0].max()-v[:,0].min())/2; s.eyes[sd]=(np.array([ce[0],ce[1],v[:,2].max()-R_*1.02]),R_)
        s.normals(); s.wtree=cKDTree(s.V[s.used])
    _pl={}
    @staticmethod
    def palm(sex,sd):
        "where the back of the hand looks in the old figures: measured from the thumb"
        if (sex,sd) in Full._pl: return Full._pl[sex,sd]
        id='me' if sex=='m' else 'vampF'; P=PP.J['people'][id]; M,_=skeleton(sex); V=PP.get('<i2',P['pos']).reshape(-1,3)/1500.; b=PP.get('u1',P['bone']).reshape(-1,3); w=PP.get('u1',P['wei']).reshape(-1,3)/255.; i=BI[sd+'_Hand']; k=((b==i)*w).sum(1)>.95; H=M[i]; q=(V[k]-H[:3,3]*10)@H[:3,:3]; q=q[q[:,0]>.3]; c=q[:,1:]-q[:,1:].mean(0); u,sv,vt=np.linalg.svd(c,full_matrices=False); n=vt[1]; r=H[:3,:3]@np.array([0,n[0],n[1]]); r=r*(1 if r[0]*(1 if sd=='L' else -1)+r[1]>0 else -1); Full._pl[sex,sd]=r; return r
    def weights(s,P,n=4):
        "bone weights at any points: from the nearest points of the body"
        d,i=s.wtree.query(P,k=n); q=1/(d+.02)**2; q/=q.sum(1,keepdims=True); return (s.WT[s.used][i]*q[...,None]).sum(1)
    def joints(s,f):
        o=['L_Clavicle','L_UpperArm','L_Forearm','L_Hand','L_Thigh','L_Calf','L_Foot','L_Toe0','Pelvis','Spine','Spine1','Spine2','Neck','Head']; x=s.J['L_Hand']+s.RR['L_Hand'][:,0]*1.9
        with open(f,'w') as h: [h.write('%f %f %f\n'%tuple(s.J[n])) for n in o]; h.write('%f %f %f\n'%tuple(x)); e=s.eyes['l'][0]; h.write('%f %f %f\n'%tuple(e))
    def bindlocal(s):
        "place of every bone seen from its parent, in metres, for the file of the game"
        M,P=skeleton(s.sex); out=[]
        for i,n in enumerate(BN):
            p=PP.J['parent'][i]
            if p<0: out.append([float(x) for x in s.J.get(n,M[i][:3,3]*10)/10]); continue
            q=M[p][:3,:3].T@((s.J[n]-s.J[BN[p]])/10); out.append([float(x) for x in q])
        return out,P['bq']

def slim(waist=0.,belly=0.,chest=0.,hips=0.,yw=10.7,neck=0.):
    "shape of the trunk: parts of the width / depth, arms and legs stay"
    def f(V,WT,BI,J):
        V=V.copy(); tr=WT[:,[BI[n] for n in('Pelvis','Spine','Spine1','Spine2')]].sum(1); y=V[:,1]; g=np.exp(-((y-yw)/1.25)**2)*tr; c=np.exp(-((y-13.0)/1.0)**2)*tr; h=np.exp(-((y-9.0)/.9)**2)*tr
        V[:,0]*=1-waist*g+chest*c+hips*h; zc=.15; V[:,2]=zc+(V[:,2]-zc)*(1-(belly*(V[:,2]>zc)+waist*.5*(V[:,2]<=zc))*g+chest*.6*c); return V
    return f
