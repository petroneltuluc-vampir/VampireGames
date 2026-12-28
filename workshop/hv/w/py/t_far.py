import sys,numpy as np; sys.argv=['x','none']
src=open('farfix.py').read().split("for w in(sys.argv")[0]; exec(src)
for who in('vampM','vampF','me'):
    z=dict(np.load('../out/%s.low.npz'%who,allow_pickle=True)); P=z['P'].astype(float); W0=ppl.bind(J,dict(bp=z['bp'],bq=z['bq'])); F=z['F'].astype(np.uint32).ravel(); B=z['B'].astype(int); B2=np.where((z['C'][:,None]>.0025)&np.isin(B,LEG),bi('Pelvis'),B)
    put=lambda pose,B: np.einsum('nk,nkij,nj->ni',z['W'],skin(W0,pose)[B],np.c_[P,np.ones(len(P))])[:,:3]
    A=np.ascontiguousarray(put(CLIMB,B2).astype(np.float32)); R=put(RUN,B); ex=(A.max(0)-A.min(0)).max(); AT=np.ascontiguousarray(np.c_[P/ex,R/ex,z['N']*.06].astype(np.float32)); n0=int(z['n0']); print(who,'points',len(P),'hull',n0,'triangles hull',(z['F']<n0).all(1).sum(),'parts',len(np.unique(np.round(P*5000),axis=0)))
    for o in(0,8,32,40):
        for t in(1500,1900,2400):
            d=np.zeros(len(F),np.uint32); er=np.zeros(1,np.float32); n=mo.simplify_with_attributes(d,F,A,AT,np.ones(9,np.float32)*.9,target_index_count=t*3,target_error=.5,options=o,result_error=er); print('  option',o,'target',t,'->',n//3,'error %.4f'%er[0])
