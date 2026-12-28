from lib import *
import os; CC=os.environ.get('CCDIR','/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/bl/cc/out/')
def load(f):
    with open(f,'rb') as o:
        n,m=np.fromfile(o,np.int32,2); P=np.fromfile(o,np.float32,n*3).reshape(-1,3); F=np.fromfile(o,np.int32,m*4).reshape(-1,4); C=np.fromfile(o,np.float32,n*5).reshape(-1,5)
    return P,F,C
def parts(name,mats,pose=None,skip=()):
    import glob
    out={}
    for f in sorted(glob.glob(CC+name+'_*.bin')):
        k=os.path.basename(f)[len(name)+1:-4]
        if k in skip: continue
        if k not in mats: print('no material for',k); continue
        P,F,C=load(f); P=pose(P,k) if pose else P; mt=mats[k]; out[k]=mesh(name+'_'+k,P,F,mt,attrs={'Col':C[:,:3],'cav':C[:,3],'edge':C[:,4]})
    return out
