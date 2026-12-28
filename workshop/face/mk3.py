s=open('por2.py').read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
# --- sculpt the head
r("# ---------- pictures ----------","""_s=lambda a,b,t:(lambda q:q*q*(3-2*q))(np.clip((t-a)/(b-a),0,1))
_g=lambda t,c,w:np.exp(-((t-c)/w)**2)
def sculpt(q):
    q=q.copy(); x,y,z=q[:,0].copy(),q[:,1].copy(),q[:,2].copy(); ax=np.abs(x); sg=np.sign(x); hd_=_s(1.555,1.585,z); fr=_s(-.045,-.095,y)
    nose=_g(z,1.655,.020)*_s(.030,.012,ax)*_s(-.112,-.124,y); q[:,0]+=x*.34*nose; q[:,1]-=.0035*nose
    br=_g(z,1.7045,.0085)*fr*_s(.066,.045,ax); q[:,1]-=.0068*br; q[:,2]-=.0030*br
    gl=_g(z,1.701,.007)*_g(ax,.011,.006)*fr; q[:,1]-=.003*gl
    ch=_g(z,1.658,.013)*_g(ax,.062,.018)*_s(-.03,-.07,y); q[:,0]+=sg*.0045*ch; q[:,1]-=.0045*ch
    hol=_g(z,1.632,.012)*_g(ax,.058,.014)*_s(-.03,-.07,y); q[:,0]-=sg*.002*hol
    jaw=_s(1.655,1.605,z)*hd_*_s(.03,.06,ax); q[:,0]+=sg*.0075*jaw
    return q
pos=sculpt(pos)
# ---------- pictures ----------""")
r("bm=bmesh.new(); bm.from_mesh(new)","_c=np.array([(ob.matrix_world.inverted()@Vector(p))[:] for p in pos],np.float32); new.vertices.foreach_set('co',_c.ravel()); new.update()\nbm=bmesh.new(); bm.from_mesh(new)")
# --- furrows
r("# ---------- skin ----------","""FU=np.zeros((n,n))
def line(p,w,k):
    global FU
    p=np.array(p,float); t=np.linspace(0,1,60); tt=np.linspace(0,1,len(p)); d=np.full((n,n),9.)
    for a_,b_ in zip(np.interp(t,tt,p[:,0]),np.interp(t,tt,p[:,1])): d=np.minimum(d,np.hypot(XX-a_,YY-b_))
    FU=np.maximum(FU,k*np.exp(-(d/w)**2))
for k in(-1,1):
    line([(.5+k*.011,.268),(.5+k*.0135,.248),(.5+k*.019,.222),(.5+k*.017,.205)],.0030,1); line([(.5+k*.029,.232),(.5+k*.026,.215)],.0025,.6)
    line([(.5+k*.040,.352),(.5+k*.058,.372),(.5+k*.068,.395)],.0035,.8)
    line([(.5+k*.048,.317),(.5+k*.075,.326),(.5+k*.098,.316)],.0028,.55); line([(.5+k*.122,.285),(.5+k*.145,.276)],.002,.5); line([(.5+k*.122,.293),(.5+k*.146,.297)],.002,.5)
line([(.40,.206),(.45,.199),(.5,.206),(.55,.199),(.6,.206)],.0028,.7); line([(.41,.182),(.46,.176),(.5,.181),(.54,.176),(.59,.182)],.0028,.6); line([(.485,.283),(.5,.287),(.515,.283)],.0025,.7)
H=H*(1-FU[...,None]*np.array([.30,.38,.36])); fim=store('furrow',np.repeat((1-FU)[...,None],3,2),True); fim.colorspace_settings.name='Non-Color'
# ---------- skin ----------""")
r("L(last,bp.inputs['Normal']); last=bp.outputs[0]","L(last,bp.inputs['Normal']); last=bp.outputs[0]; ft=tex(nt,fim); fb_=N('ShaderNodeBump'); fb_.inputs['Strength'].default_value=1; fb_.inputs['Distance'].default_value=.0035; L(ft.outputs[0],fb_.inputs['Height']); L(last,fb_.inputs['Normal']); last=fb_.outputs[0]")
# --- hair short, ears free
r("hd_dir,13,.0062,lambda t,q:.0015+.0085*","hd_dir,13,.0011,lambda t,q:.0008+.0020*")
r("*(r[:,2]<1.706)","*(r[:,2]<1.706)*(r[:,1]>-.02)")
# --- beard: big S-shaped locks
r(">.0058 for k_",">.0076 for k_")
r("L_=.024+.024*cen*(.35+.65*low)","L_=.026+.017*cen*(.35+.65*low)")
r("am=rs.uniform(.0030,.0054,m_); tw=rs.uniform(5.5,8.5,m_)","am=rs.uniform(.0048,.0078,m_); tw=rs.uniform(5.0,7.5,m_)")
r("math.sin(min(t*1.3,1)*math.pi*.6)*(.55+.55*cen)","math.sin(min(t*1.3,1)*math.pi*.6)*(.75+.45*cen)")
r("nn*(.0008+.0062*math.sin","nn*(.0010+.0105*math.sin")
r("G,p,p2,nn,.80,.0008","G,p,p2,nn,.90,.0004")
r("math.radians(-19)","math.radians(-9)")
# --- the cap: lower, tighter, more folds
i=s.index("def fold(a,t):"); j=s.index("wool=cloth(")
s=s[:i]+"""def fold(a,t):
    w=.2+t**.85*6.4+math.sin(a+.6)*.55*min(1,t*3)+math.sin(a*2+2+t*4)*.32+.12*math.sin(a*5+t*9); f=w-math.floor(w); k=math.floor(w); return (1-(1-f)**2.0)*min(1,max(0,(1-f)*5))*(.6+.4*math.sin(k*3.7+a*2))
def cap(u,t):
    a=u*2*math.pi+math.pi; sx,cz=math.sin(a),math.cos(a); k=max(0,(t-.35)/.65); R=math.cos(min(1,k*.80)*math.pi/2)**.55; rr_=(.93 if t<.02 else 1)*(R+.045*math.sin(min(1,t/.45)*math.pi))*(1+(fold(a,t)-.5)*.066+.006*math.sin(a*5+t*21)+.004*math.sin(a*11+t*37)); b=1.697+.0195*max(0,cz)-.05*max(0,-cz)+.003*math.sin(a*3); return (sx*rr_*.1065,-((.1305 if cz>0 else .1225)*cz*rr_+.004-.012*t),b+(1.826-b)*t)
"""+s[j:]
i=s.index("ball(0,1.842"); j=s.index("# two small fangs")
s=s[:i]+"ball(0,1.822,.004,.073,.017,.078,2); ball(.003,1.842,.010,.060,.019,.066,5); ball(-.004,1.862,.010,.053,.020,.056,8); ball(.012,1.872,.020,.034,.016,.040,3)\n"+s[j:]
open('por3.py','w').write(s)
