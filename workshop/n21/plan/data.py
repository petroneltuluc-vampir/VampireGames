# writes the chosen courses as data for racing/courses.js
import sys,json; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/n21/plan'); import p6,dust2; from choose import *
out={}
def pack(E,X,sel,G,**k):
    J=[(q[0],'pass' if z=='pass' else 'jump') for z,q in sel if z in('jump','pass')]; K=[(q[0],q[1],q[2]) for z,q in sel if z=='cut']; return dict(n=len(X),C=[[round(float(a),1),round(float(b),1),r] for a,b,r in E],gates=[int(g) for g in G],ramps=J,cuts=K,**k)
for w in p6.W:
    n,E,X,bad,v,sel,G=p6.one(w); assert not bad,(n,bad); t=[q[0] for z,q in sel if z=='titan']; out[n]=pack(E,X,sel,G,**({'giant':t[0]} if t else {}))
E,X,bad,Sh,v,sel,G=dust2.plan(); sel=list(sel)+[('cut',(2087,2288,.32))]; sel.sort(key=lambda q:q[1][0]); G=sorted(set(G)|{2085,2296}); G=[g for g in G if g not in (2081,2305)]
out['dust']=pack(E,X,sel,G,ships=[[s['name'],round(float(s['x']),2),round(float(s['z']),2),round(math.atan2(-s['tz'],-s['tx']) if s['rev'] else math.atan2(s['tz'],s['tx']),5)] for s in Sh])
json.dump(out,open('courses.json','w')); 
for n,o in out.items(): print(n,json.dumps(o)[:1500],'\n')
