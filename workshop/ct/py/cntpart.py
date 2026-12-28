import sys,collections; from kit import *; from kit2 import *
import numpy as np
def show(name,k):
    c=collections.OrderedDict()
    for p in k.P:
        t=sum(len(f)-2 for f in p['F']); lo,hi=p['V'].min(0),p['V'].max(0); d=hi-lo; key=(p['mat'],round(float(d[0]),2),round(float(d[1]),2),round(float(d[2]),3)); e=c.setdefault(key,[0,0,round(float(lo[1]),2),round(float(hi[2]),2)]); e[0]+=t; e[1]+=1
    tot=sum(e[0] for e in c.values()); print('==',name,'triangles',tot)
    for k2,e in sorted(c.items(),key=lambda a:-a[1][0])[:14]: print('   ',k2,'x%d'%e[1],e[0],'y0',e[2],'z1',e[3])
for i in map(int,sys.argv[1].split(',')): k=K(False); STY[i](k,True); show('win%d'%i,k)
if len(sys.argv)>2:
    for n in sys.argv[2:]: k=K(False); globals()[n](k); show(n,k)
