s=open('por6.py').read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
# milder, more handsome face
r("x*.34*nose","x*.06*nose"); r(".0035*nose",".0020*nose"); r(".0068*br",".0034*br"); r(".0030*br",".0012*br"); r(".0075*jaw",".0052*jaw")
r("(-.0026*k,-.0012,-.0066)","(-.0010*k,-.0006,-.0036)"); r("(0,-.0008,-.0042)","(0,-.0002,-.0014)")
i=s.index("for k in(-1,1):\n    line("); j=s.index("H=H*(1-FU"); s=s[:i]+"for k in(-1,1): line([(.5+k*.011,.268),(.5+k*.0135,.248),(.5+k*.017,.226)],.0034,.16)\n"+s[j:]
# hair combed back
r("-.15-side*.75],1)+wav(q,34,3)*.42","-.10-side*.34],1)+wav(q,34,3)*.20")
# a short groomed beard
i=s.index("def bd_dir("); j=s.index("def bpaths("); s=s[:i]+"def bd_dir(q,m,t): return None\n"+s[j:]
i=s.index("def locks("); j=s.index("r,p2,uv,nn=sample(hd,int(60000*HAIRK),beardmask)")
s=s[:i]+"""def groom(p,nn,r):
    cen=1-ss(.012,.05,np.abs(r[:,0])); low=1-ss(1.588,1.622,r[:,2]); mus=((r[:,2]>1.625)&(np.abs(r[:,0])<.05)&(r[:,1]<-.09))[:,None]; sg=np.sign(p[:,:1]); L_=.0075+.0125*cen*low+.003*low; L_=np.where(mus[:,0],.0105,L_); q=p.copy(); out=[q.copy()]
    for i in range(9):
        t=i/9; d=np.concatenate([-q[:,:1]*4.0*low[:,None],.05+.35*(1-cen[:,None])*(1-low[:,None]),np.full((len(q),1),-1.0)],1); d=np.where(mus,np.concatenate([sg*1.0,.25+0*sg,np.full((len(q),1),-.62)],1),d)+nn*(.42*(1-t)+.05)+wav(q,60,5)*.07
        q=q+norm(d)*(L_/9)[:,None]; c,mm=near(q); ins=((q-c)*mm).sum(1); push=np.maximum(.0008+.0022*min(1,t*2)-ins,0)*(np.linalg.norm(q-c,axis=1)<.012); q=q+mm*push[:,None]; out.append(q.copy())
    return np.stack(out,1)
G=groom(p,nn,r); """+s[j:]
r(">.0076 for k_",">.0042 for k_")
r("int(60000*HAIRK),beardmask","int(78000*HAIRK),beardmask"); r("G,p,p2,nn,.90,.0004","G,p,p2,nn,.22,.0005"); r("lv=rs.uniform(.45,1.5,len(p))","lv=rs.uniform(.85,1.15,len(p))")
i=s.index("S.render.use_border=True"); j=s.index("\n",i); s=s[:i]+"S.render.use_border=RES<900; S.render.border_min_x=.2; S.render.border_max_x=.8; S.render.border_min_y=.28; S.render.border_max_y=.92"+s[j:]
open('por7.py','w').write(s)
