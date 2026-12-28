import sys; sys.path.insert(0,sys.path[0]); 
import importlib.util,numpy as np
sp=importlib.util.spec_from_file_location('an',__file__.replace('seg.py','an.py')); an=importlib.util.module_from_spec(sp); sp.loader.exec_module(an)
def segs(x,sr,th=.1,gap=.18,mn=.12):
    n=len(x)//220; e=np.sqrt((x[:n*220].reshape(n,220)**2).mean(1)); on=np.flatnonzero(e>e.max()*th); out=[]
    for i in on:
        if out and i-out[-1][1]<=gap*100: out[-1][1]=i
        else: out.append([i,i])
    return [(a/100,(b+1)/100,float(e[a:b+1].max())) for a,b in out if b-a>=mn*100]
if __name__=='__main__':
    for f in sys.argv[1:]: x=an.load(f,22000); print(f.split('/')[-1],[tuple(round(v,2) for v in s) for s in segs(x,22000)][:26])
