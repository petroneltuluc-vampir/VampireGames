import re
B='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/veh/'
# ---- heavy: glass as flat sheets (made in python), colours, masks (main colour, second colour)
p=B+'cc/heavy.cpp'; t=open(p).read()
def sub(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]); t=t.replace(a,b)
sub("RE=RGB(92,15,17)","RE=RGB(84,9,11)")
sub("MSK=V(.10f,0,0); float z=p.z;","MSK=V(); float z=p.z;")
t=t.replace("V(.10f,1,0)","V(1,0,0)").replace("V(.10f,0,1)","V(0,1,0)").replace("V(.1f,0,1)","V(0,1,0)")
sub("k=WH*mixf(.86f,1.06f,n); MSK=V(.10f,0,0); }","k=WH*mixf(.86f,1.06f,n); MSK=V(); }")
sub("if(m==SKIN){ MSK=V(.16f,0,0); V k","if(m==SKIN){ V k")
sub("if(m==STEEL){ MSK=V(0,0,.7f); if","if(m==STEEL){ if"); sub("if(m==TRIM){ MSK=V(0,0,1); return","if(m==TRIM){ return"); sub("if(m==CHROME){ MSK=V(0,0,1); V k","if(m==CHROME){ V k"); sub("if(m==BRASS){ MSK=V(0,0,.75f); return","if(m==BRASS){ return"); sub("if(m==DARK){ MSK=V(.14f,0,0); return","if(m==DARK){ return")
sub("A.add(GLASS,quad(p,W1,W2,m2,m1,.0045f)); A.add(GLASS,quad(q,W1,W2,W3,W4,.0045f)); ","")
sub("V m1(-W1.x,W1.y,W1.z),m2(-W2.x,W2.y,W2.z); ","")
sub(",GLOW,HOT,GLASS});",",GLOW,HOT});")
open(p,'w').write(t); print('heavy masks:',re.findall(r'MSK=[^;]*;',t))
p=B+'py/v_heavy.py'; t=open(p).read()
sub("def build(view='main'):\n    parts('heavy',M=mats());","""W1,W2,W3,W4=(.130,.355,1.205),(.158,.655,.905),(.222,.625,.690),(.262,.375,.760)
def sheet(name,Q,mat,n=9):
    "a flat pane between four corners"
    a,b=np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,n),indexing='ij'); Q=np.array(Q,float); P=(Q[0]*((1-a)*(1-b))[...,None]+Q[1]*((1-a)*b)[...,None]+Q[2]*(a*b)[...,None]+Q[3]*(a*(1-b))[...,None]).reshape(-1,3); i=np.arange(n*n).reshape(n,n); F=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4); return mesh(name,P,F,mat)
def build(view='main'):
    parts('heavy',M=mats()); gl=mats()['glass'](); r=lambda q:(-q[0],q[1],q[2]); [sheet('pane%d'%i,Q,gl) for i,Q in enumerate(((W1,W2,r(W2),r(W1)),(W1,W2,W3,W4),(r(W1),r(W2),r(W3),r(W4))))];""")
sub("groups=None,","groups=[''],")
open(p,'w').write(t)
# ---- horseshoe: plates = main colour, feathers = second colour
p=B+'cc/shoe.cpp'; t=open(p).read()
sub("if(m==TRIM){ MSK=V(.55f,0,0); if","if(m==TRIM){ MSK=V(0,1,0); if"); sub("MSK=V(.06f,1,0); if(y_in","MSK=V(1,0,0); if(y_in"); sub("if(m==STEEL){ MSK=V(0,0,.6f); if","if(m==STEEL){ if"); sub("if(m==BRASS){ MSK=V(0,0,.75f); return","if(m==BRASS){ return"); sub("if(m==DARK){ MSK=V(.12f,0,0); return","if(m==DARK){ return")
open(p,'w').write(t); print('shoe masks:',re.findall(r'MSK=[^;]*;',t))
# ---- needle: pale shell = main colour, violet = second colour
p=B+'cc/needle.cpp'; t=open(p).read()
sub("MSK=V(.10f,1-t,0); if(t>.5f) MSK=V(.22f,0,t);","MSK=V(1-t,0,0); if(t>.5f) MSK=V(0,t,0);")
t=t.replace("V(.22f,0,1)","V(0,1,0)")
sub("MSK=V(.05f,.65f*v+.30f,0);","MSK=V(.65f*v+.30f,0,0);"); sub("if(m==GEM){ MSK=V(.80f,0,0); return","if(m==GEM){ return"); sub("if(m==HORN){ MSK=V(.35f,0,1); return","if(m==HORN){ MSK=V(0,1,0); return"); sub("if(m==DARK){ MSK=V(.14f,0,0); return","if(m==DARK){ return"); sub("if(m==STEEL){ MSK=V(0,0,.6f); return","if(m==STEEL){ return")
open(p,'w').write(t); print('needle masks:',re.findall(r'MSK=[^;]*;',t))
