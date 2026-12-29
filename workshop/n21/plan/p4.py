import sys,json; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/n21/plan'); from cuts import *
src=open('/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/n21/plan/p3.py').read().split('L=[]')[0]; exec(src)
D[15]=(200,-112,46)
for n,C,t in (('mushroom',M,3282),('megaliths',G,2732),('forest',F,2790),('desert',D,2760)):
    E,m=fit(C,t); X,L,bad=course(E); print('==',n,len(X),bad); print(' straight:',rampsAt(X)); 
    for q in cutsOf(X)[:7]: print('  ',{k:q[k] for k in q if k!='score'})
