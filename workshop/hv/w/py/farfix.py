# far copies that keep their shape in motion: farfix.py [who..] ; triangles are merged with a look at three poses (standing, running, climbing)
import sys,glob,os,re,ctypes,numpy as np,meshoptimizer as mo,ppl,legs
J=ppl.People().J; BN=J['bones']; par=J['parent']; bi=lambda x:BN.index('Bip01_'+x); LEG=[bi(a+'_'+b) for a in 'LR' for b in('Thigh','Calf')]; r=np.radians
from ctypes import POINTER as PT,c_uint as U,c_float as FL,c_size_t as SZ,c_ubyte as UB
import meshoptimizer.simplifier as _s
_f=_s.lib.meshopt_simplifyWithAttributes; _f.argtypes=[PT(U),PT(U),SZ,PT(FL),SZ,SZ,PT(FL),SZ,PT(FL),SZ,PT(UB),SZ,FL,U,PT(FL)]; _f.restype=SZ # the library forgets to say what it wants
def rot(ax,a): c,s=np.cos(r(a)),np.sin(r(a)); return np.array({'x':[[1,0,0],[0,c,-s],[0,s,c]],'y':[[c,0,s],[0,1,0],[-s,0,c]],'z':[[c,-s,0],[s,c,0],[0,0,1]]}[ax],float)
CLIMB={'L_Thigh':rot('x',-35)@rot('z',68),'R_Thigh':rot('x',-35)@rot('z',-68),'L_Calf':rot('z',-85),'R_Calf':rot('z',85),'L_UpperArm':rot('z',55),'R_UpperArm':rot('z',-55),'L_Forearm':rot('z',40),'R_Forearm':rot('z',-40)}
RUN={'L_Thigh':rot('x',-58),'L_Calf':rot('x',62),'R_Thigh':rot('x',30),'R_Calf':rot('x',75),'L_UpperArm':rot('x',45),'R_UpperArm':rot('x',-45),'L_Forearm':rot('x',-80),'R_Forearm':rot('x',-80)}
def skin(W0,pose):
    W=[]; M=[]
    for b in range(len(BN)):
        m=W0[b] if par[b]<0 else W[par[b]]@np.linalg.inv(W0[par[b]])@W0[b]; m=m.copy(); R=pose.get(BN[b].replace('Bip01_',''))
        if R is not None: m[:3,:3]=R@m[:3,:3]
        W.append(m); M.append(m@np.linalg.inv(W0[b]))
    return np.array(M)
def go(who):
    f='../out/%s.low2.npz'%who; z=dict(np.load('../out/%s.low.npz'%who,allow_pickle=True)); W0=ppl.bind(J,dict(bp=z['bp'],bq=z['bq'])); yc=W0[bi('L_Thigh')][1,3]*10-float(os.environ.get('YC','.75')); z=legs.cut(z,BN,yc,'%s crotch %.1f'%(who,yc)); P=z['P'].astype(float); F=z['F'].astype(np.uint32).ravel(); B=z['B'].astype(int); B2=np.where((z['C'][:,None]>.0025)&np.isin(B,LEG),bi('Pelvis'),B)
    def put(pose,B): M=skin(W0,pose); return np.einsum('nk,nkij,nj->ni',z['W'],M[B],np.c_[P,np.ones(len(P))])[:,:3]
    A=put(CLIMB,B2).astype(np.float32); R=put(RUN,B); ex=(A.max(0)-A.min(0)).max(); AT=np.c_[P/ex,R/ex,z['N']*.06].astype(np.float32); AT=np.ascontiguousarray(AT); far=int(re.search(r'far=(\d+)',open('figs_%s.py'%who).read()).group(1)); d=np.zeros(len(F),np.uint32); er=np.zeros(1,np.float32)
    n=mo.simplify_with_attributes(d,F,np.ascontiguousarray(A),AT,np.ones(9,np.float32)*.9,target_index_count=far*3,target_error=float(.5),result_error=er); F1=d[:n].reshape(-1,3).astype(int); z['F1']=F1; np.savez(f,**z); print(who,'far',len(F1),'of',len(F)//3,'error %.4f'%er[0])
for w in(sys.argv[1:] or sorted(os.path.basename(f)[:-8] for f in glob.glob('../out/*.low.npz'))): go(w)
