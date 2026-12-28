# when does the cape collapse
import sys,os; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; src=open(S+'film/py/cape.py').read(); i=src.index('R=np.stack([R[...,0]'); src=src[:i]+"""
for f in (0,2,5,8,12,16,20,26,32,40):
    P=R[f].reshape(C['nv'],C['nu'],3); L=TR['low'][f]/k; zz=mo.Z0-float(mo.dist((f-PRE)/24)); K=TR['skl'][f]/k
    print('frame',f-PRE,'rows (behind,height):',' '.join('%.1f/%.1f'%(-(P[r,30,1]+zz),P[r,30,2]) for r in (0,6,12,18,24,30,36,42,48)),'| skirt back %.1f'%(-(K[:,1].min()+zz)),'legs back %.1f'%(-(L[L[:,2]<7][:,1].min()+zz)),flush=True)
"""
os.environ['N']='0'; exec(compile(src,'cape','exec'))
