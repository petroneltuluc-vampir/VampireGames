import re
s=open('por3.py').read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
# furrows soft
r("np.interp(t,tt,p[:,0]),np.interp(t,tt,p[:,1])","*[np.convolve(np.pad(np.interp(t,tt,p[:,c_]),9,'edge'),np.ones(19)/19,'valid') for c_ in(0,1)]")
r("k*np.exp(-(d/w)**2))","k*np.exp(-(d/(w*1.5))**1.6))")
r("line([(.5+k*.048,.317),(.5+k*.075,.326),(.5+k*.098,.316)],.0028,.55);","line([(.5+k*.045,.318),(.5+k*.06,.324),(.5+k*.08,.325),(.5+k*.098,.317)],.0030,.28);")
r("FU[...,None]*np.array([.30,.38,.36])","FU[...,None]**1.5*np.array([.16,.22,.21])")
r("default_value=.0035; L(ft","default_value=.0042; L(ft")
# ears free, sides short
r("*(r[:,1]>-.02)","*(r[:,1]>.035)"); r("sample(hd,1500,hairmask)","sample(hd,400,hairmask)")
r("[1.700,1.660,1.637","[1.672,1.655,1.637")
r("ph=rs.uniform(0,6.3,m_);","fro=.38+.62*ss(.045,.085,-r[:,1]); L_=L_*fro; ph=rs.uniform(0,6.3,m_);")
r("*rs.choice([-1,1],m_);","*rs.choice([-1,1],m_); am=am*fro;")
r("q=p+nn*(o+cv)[:,None]","q=p+nn*(o*fro+cv)[:,None]")
# locks apart
r("q=path+off[:,None]*(1-clump*t**1.3)","q=path+off[:,None]*(1-clump*t**(1.3 if clump<.85 else .55))")
r("(.36,.34,.34),.6)","(.07,.06,.065),.85)"); r("(.13,.10,.10),.72)","(.05,.04,.045),.85)")
r("curves('beard',H2","from mathutils.kdtree import KDTree as KT; kd_=KT(len(p)); [kd_.insert(Vector(x),i) for i,x in enumerate(p)]; kd_.balance(); lv=rs.uniform(.45,1.5,len(p)); col=col*lv[[kd_.find(Vector(x))[1] for x in p2]][:,None]; curves('beard',H2")
# cap
r("(1.826-b)*t)","(1.812-b)*t**1.12)"); r("*.80)*math.pi/2)**.55","*.84)*math.pi/2)**.5"); r(".85*6.4",".85*7.6"); r("(fold(a,t)-.5)*.066","(fold(a,t)-.5)*.060")
i=s.index("ball(0,1.822"); j=s.index("# two small fangs")
s=s[:i]+"ball(0,1.812,.0,.064,.016,.072,2); ball(.004,1.830,.004,.056,.019,.064,5); ball(-.006,1.846,.012,.044,.016,.050,8)\n"+s[j:]
r("bpy.ops.render.render(","""
if RES<900: S.render.use_border=True; S.render.border_min_x=.2; S.render.border_max_x=.8; S.render.border_min_y=.28; S.render.border_max_y=.97
bpy.ops.render.render(""")
open('por4.py','w').write(s)
