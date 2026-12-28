s=open('por.py').read()
def r(a,b):
    global s
    assert s.count(a)>=1,a[:60]; s=s.replace(a,b)
r("np.array([[.012,.010,.011]])*rs.uniform(.6,2.4","np.array([[.0022,.0018,.0020]])*rs.uniform(.6,2.6")
r("np.array([[.014,.011,.011]])*rs.uniform(.6,2.2","np.array([[.0022,.0018,.0019]])*rs.uniform(.6,2.4")
r("np.array([[.012,.010,.010]])*rs.uniform(.6,2","np.array([[.004,.003,.003]])*rs.uniform(.6,2")
r("[[.42,.42,.44]]","[[.20,.20,.21]]"); r("wh=(gy<.02+.26*tm_)","wh=(gy<.004+.16*tm_)")
r("v=rs.uniform(.30,.72","v=rs.uniform(.22,.66")
r("hb.inputs['Roughness'].default_value=.28; hb.inputs['Radial Roughness'].default_value=.45","hb.inputs['Roughness'].default_value=.24; hb.inputs['Radial Roughness'].default_value=.5; hb.inputs['IOR'].default_value=1.42")
r("# ---------- eyes ----------","""def under(uv_,w_,c_,k_): # paint the skin under the hair
    A=np.zeros((512,512)); np.add.at(A,(np.clip(((1-uv_[:,1])*512).astype(int),0,511),np.clip((uv_[:,0]*512).astype(int),0,511)),w_)
    for _ in range(14): A=(A+np.roll(A,1,0)+np.roll(A,-1,0)+np.roll(A,1,1)+np.roll(A,-1,1))/5
    A=np.clip(A/(np.percentile(A[A>1e-3],60)),0,1); ii=np.linspace(0,511,n); i0=np.floor(ii).astype(int); f=ii-i0; i1=np.minimum(i0+1,511); B_=A[i0]*(1-f)[:,None]+A[i1]*f[:,None]; B_=(B_[:,i0]*(1-f)+B_[:,i1]*f)[...,None]*k_; return H*(1-B_)+np.array(c_)*B_
H=under(hairUV,np.ones(len(hairUV)),(.05,.04,.045),.93); H=under(beardUV[~greyB],np.ones((~greyB).sum()),(.10,.08,.08),.80); H=under(beardUV[greyB],np.ones(greyB.sum()),(.36,.34,.34),.6)
# ---------- eyes ----------""")
r("H1=children(","hairUV=uv.copy(); H1=children("); r("w=rs.rand(len(ax))<grey*.80+.015;","w=rs.rand(len(ax))<grey*.84+.006; beardUV=uv.copy(); greyB=grey>.5;")
r("int(30000*HAIRK),beardmask","int(44000*HAIRK),beardmask")
r("m=ss(-.002,.007,top-y)","m=ss(-.003,.004,top-y)"); r("[1.700,1.662,1.640,1.624,1.619,1.628,1.640]","[1.700,1.662,1.640,1.627,1.622,1.631,1.641]")
r("ir=.475","ir=.375"); r("ss(.185,.160,rr)","ss(.150,.128,rr)"); r("mu.inputs[1].default_value=.55","mu.inputs[1].default_value=.38")
r("radius1=.0019,radius2=.0002,depth=.0085,location=(cx,hy-.0002,1.6135)","radius1=.0017,radius2=.0002,depth=.0072,location=(cx,hy+.0004,1.6142)")
a=s.index("def collar(u,t):"); b=s.index("# two small fangs"); s=s[:a]+'''body=BVHTree.FromPolygons([Vector(p) for p in pos],[tuple(int(i) for i in t) for t in tri[tm==0]])
def topz(x,y):
    h=body.ray_cast(Vector((x,y,2.2)),Vector((0,0,-1)))[0]; return h.z if h else -9
def collar(u,t):
    k=(u-.5)*2; a=k*2.02; side=ss(.35,1.0,abs(k)); h=.150+.075*float(side)-.02*(1-abs(k)); fl=.050+.085*float(side); q=t**1.25
    x=math.sin(a)*(.098+fl*q)*1.12; y=math.cos(a)*(.098+fl*q*.8)+.018-float(ss(.75,1,abs(k)))*.012*t; return (x+math.copysign(.016*t*float(side),k),y,1.462+.030*math.cos(a*.5)**2+q*h+math.sin(k*23)*.0016*t)
c_=sheet(collar,44,8,[red,blk],-.0035)
def cape(u,t):
    k=(u-.5)*2; a=k*2.12; fo=(math.cos(k*22)*.011+math.cos(k*51+1)*.004)*min(t*1.6,1); rx=.105+t**.8*.235+fo; ry=.100+t**.8*.17+fo; x=math.sin(a)*rx; y=math.cos(a)*ry+.022; z=1.490-.30*max(t-.28,0)-1.5*max(t-.52,0)**1.35-.03*t
    m_=max(topz(x+i*.018,y+j*.018) for i in(-1,0,1) for j in(-1,0,1)); return (x,y,max(z,m_+.010 if m_>1.30 else -9))
sheet(cape,120,30,[red,blk],-.0035)
'''+s[b:]
r("1.1,2.6,(.55,.60,1)","1.1,3.4,(.60,.62,1)"); r(".5,34,(1,.27,.15)",".5,15,(1,.25,.14)"); r(".5,20,(1,.32,.2)",".5,9,(1,.28,.17)"); r(".42,13,(1,.86,.76)",".34,17,(1,.88,.80)")
open('por.py','w').write(s)
