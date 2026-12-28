# clean light shapes for the thin and golden things of the moon and star people (run inside bust3.py)
def crom_(K,n):
    K=np.array(K,float); m=len(K)-1; o=[]
    for i in range(n+1):
        u=i/n*m; k=min(int(u),m-1); t=u-k; a=K[k-1] if k else 2*K[0]-K[1]; b,c=K[k],K[k+1]; d=K[k+2] if k+2<=m else 2*K[m]-K[m-1]; o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o)
nz_=lambda v:v/(np.linalg.norm(v)+1e-12)
class Piece:
    def __init__(s,name,kind): s.n,s.k=name,kind; s.V=[]; s.F=[]; s.C=[]
    def add(s,V,F,C,out=None,two=False):
        V=np.array(V,float); F=np.array(F,int); C=np.array(C,float); C=np.ones((len(V),3))*C if C.ndim==1 else C
        if out is not None: # turn the triangles towards the outside
            fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); o=np.asarray(out,float); o=o if o.ndim==1 else o[F].mean(1); w=(fn*o).sum(1)<0; F=np.where(w[:,None],F[:,::-1],F)
        b=sum(len(v) for v in s.V); s.V.append(V); s.F.append(F+b); s.C.append(C)
    def done(s,shade_=True):
        if not s.V: return
        V,F,C=np.concatenate(s.V),np.concatenate(s.F),np.clip(np.concatenate(s.C),0,1)
        if shade_ and s.k!='glow': put(s.n,s.k,V,F,C)
        else: OUTP.append((s.n,s.k,V,F,C))
bv=bvh([(f[0],f[1]) for f in LOW]+[(V1,F1)])
def near(p): q=bv.find_nearest(Vector(p)); return np.array(q[0]),np.array(q[1])
def front(x,y): q=bv.ray_cast(Vector((x,y,5.)),Vector((0,0,-1.)),9.); return (np.array(q[0]),np.array(q[1])) if q[0] is not None else (np.array([x,y,1.]),np.array([0,0,1.]))
def ribbon(pc,P,N,w,col,up=.022,ends=(1.,1.)):
    n=len(P); V=[]; C=[]; F=[]; O=[]
    for i in range(n):
        t=nz_(P[min(i+1,n-1)]-P[max(i-1,0)]); nn=nz_(N[i]-t*(N[i]@t)); sd=np.cross(nn,t); u=i/(n-1); k=min(1.,ends[0]+(1-ends[0])*min(1,u/.25),ends[1]+(1-ends[1])*min(1,(1-u)/.25)); V+=[P[i]+nn*up-sd*w*k*.5,P[i]+nn*up+sd*w*k*.5]; C+=[np.array(col)*.80,np.array(col)*1.12]; O+=[nn,nn]
    for i in range(n-1): a=i*2; F+=[[a,a+1,a+3],[a,a+3,a+2]]
    pc.add(V,F,C,out=np.array(O))
def lay(pc,K,n,w,col,mir=True,up=.022,ends=(.5,.4),g=None):
    for sd in ((1,-1) if mir else (1,)):
        Q=crom_(np.array(K,float)*np.array([sd,1,1]),n); Q=g(Q) if g else Q; PN=[near(q) for q in Q]; ribbon(pc,np.array([a for a,_ in PN]),np.array([b for _,b in PN]),w,col,up,ends)
def dome(pc,p,n,a,b,col,hi=.6,up=(0,1,0),k=7,edge=.35):
    n=nz_(n); y=nz_(np.array(up,float)-n*(np.array(up,float)@n)); x=np.cross(y,n); V=[p+n*hi*min(a,b)]; C=[np.clip(np.array(col)*1.5+.10,0,1)]
    for i in range(k): t=i/k*2*np.pi; V.append(p+x*a*np.cos(t)+y*b*np.sin(t)); C.append(np.array(col)*edge)
    pc.add(V,[[0,1+i,1+(i+1)%k] for i in range(k)],C,out=n)
GOLD_=np.array(rgb('d9a24a')); Gd=Piece('gold2','metal'); Gem=Piece('gem2','gloss'); Lit=Piece('sign','glow')
if MOON:
    gr=lambda P:__import__('faces').moon_grow(P,.55 if who=='falx' else .50); one=lambda p:gr(np.array([p],float))[0]
    if who=='falx':
        lay(Gd,[(.06,9.02,1.6),(.20,9.24,1.6),(.20,9.52,1.6),(.25,9.86,1.2),(.29,10.08,.5),(.23,10.26,-.05),(.11,10.38,-.30),(.015,10.45,-.40)],11,.085,GOLD_,g=gr)
        lay(Gd,[(.78,9.02,.62),(.72,9.36,.74),(.52,9.62,.86),(.30,9.72,1.15),(.19,9.56,1.45)],7,.066,GOLD_,g=gr); lay(Gd,[(.74,9.14,.62),(.76,9.42,.20),(.60,9.80,-.24),(.40,10.06,-.76),(.24,10.36,-1.14),(.15,10.66,-1.28),(.10,10.88,-1.24)],10,.076,GOLD_,g=gr); lay(Gd,[(.74,9.12,.62),(.78,8.86,.60),(.70,8.62,.66),(.62,8.30,.52)],5,.060,GOLD_,g=gr)
        for y,a,b in ((9.52,.070,.082),(9.71,.054,.064),(9.86,.040,.046)): p,n=front(0,one((0,y,1.4))[1]); dome(Gem,p+n*.02,n,a*1.25,b*1.25,rgb('a05cf4'))
        for sd in (1,-1): p,n=near(one((sd*.62,9.40,1.))); dome(Gem,p+n*.02,n,.10,.17,rgb('a05cf4'),up=(-.30*sd,1,-.2))
        p,n=front(0,one((0,9.27,1.6))[1]); x_=np.array([1.,0,0]); y_=nz_(np.cross(n,x_)); y_=y_ if y_[1]>0 else -y_; V=[]; C=[]; F=[]
        for i in range(9): a=-1.35+2.7*i/8; r=.155; k=.062*np.cos(a/1.35*np.pi/2)**.7+.004; c=np.array([np.sin(a),-np.cos(a)]); V+=[p+n*.05+x_*c[0]*(r-k)+y_*c[1]*(r-k),p+n*.05+x_*c[0]*(r+k*.4)+y_*c[1]*(r+k*.4)]; C+=[rgb('e6f4ff'),rgb('7ab8ff')]
        for i in range(8): a=i*2; F+=[[a,a+1,a+3],[a,a+3,a+2]]
        Lit.add(V,F,C,out=n)
    else:
        lay(Gd,[(.03,9.36,1.6),(.115,9.52,1.5),(.150,9.72,1.3),(.115,9.90,.9),(.03,10.02,.6)],5,.056,GOLD_,g=gr); lay(Gd,[(.08,9.12,1.6),(.26,9.26,1.6),(.46,9.30,1.4),(.64,9.20,1.0),(.74,9.04,.62)],7,.062,GOLD_,g=gr); lay(Gd,[(.07,9.33,1.6),(.28,9.46,1.5),(.52,9.52,1.0),(.66,9.36,.5),(.73,9.04,.45)],7,.052,GOLD_,g=gr)
        p,n=front(0,one((0,9.24,1.5))[1]); dome(Gem,p+n*.02,n,.095,.155,rgb('c4f2e6'),k=8,edge=.55); dome(Gd,p+n*.012,n,.125,.190,GOLD_,hi=.1,k=8,edge=.8)
        for sd in (1,-1):
            for q,a,b in (((.46,9.30,1.6),.045,.058),((.70,9.12,1.0),.045,.058)): p,n=near(one((sd*q[0],q[1],q[2]))); dome(Gem,p+n*.02,n,a*1.3,b*1.3,rgb('c4f2e6'),k=6,edge=.55)
        # the crescent: a band of opal between two gold edges, in front and behind
        R_,Cy=.60,10.66; rx_=[.26,.24,.20,.150,.095,.045,.007]; rz_=[.205,.20,.165,.115,.060,.020,.004]; op=[rgb(c) for c in ('9fe6dc','f2e2fa','f4b8dc','c8f4ea','b9a2f0')]
        for s_ in (1,-1):
            V=[]; C=[]; F=[]; IN=[]; OU=[]; m=14
            for i in range(m+1):
                a=(-1+2*i/m)*2.30; u=abs(a)/2.42*6; w=np.interp(u,range(7),rz_); th=np.interp(u,range(7),rx_); c=np.array([np.sin(a),-np.cos(a)]); q0=np.array([0,Cy])+c*(R_-w); q1=np.array([0,Cy])+c*(R_+w); f=lambda q:gr(np.array([[q[0],q[1],.12-.22*(q[1]-9.9)+s_*(th*.80+.028)]]))[0]; A_,B_=f(q0),f(q1); V+=[A_,B_]; C+=[np.array(op[i%5])*.95,np.array(op[(i+2)%5])*.80]; IN.append(A_); OU.append(B_)
            for i in range(m): a=i*2; F+=[[a,a+1,a+3],[a,a+3,a+2]]
            nn=np.array([0,.2,1.])*s_; Gem.add(V,F,C,out=nn)
            for L_ in (IN,OU): ribbon(Gd,np.array(L_),np.tile(nz_(nn),(m+1,1)),.050,GOLD_,up=.006)
    # ears: one long leaf each, skin outside, dark violet inside, a gold edge
    FA=who=='falx'; Ea=Piece('ear','matte'); sk_,in_=[np.array(rgb(c)) for c in (('8d8996','3c2c6c') if FA else ('beb6ce','5a3e94'))]
    for sd in (1,-1):
        o=np.array([.60,8.52,.36] if FA else [.61,8.46,.38]); Y=nz_(np.array([.60,.30,-.95] if FA else [.62,.52,-.92])); Z=np.array([.86,.05,.52] if FA else [.86,-.08,.52]); Z=nz_(Z-Y*(Z@Y)); X=np.cross(Y,Z); kl,kw=(.085,-.55) if FA else (.10,-.55); K=[(.17,.02),(.235,.28),(.19,.62),(.10,1.05),(.0,1.52)] if FA else [(.15,.02),(.205,.25),(.17,.55),(.09,.92),(.0,1.30)]; K=[(x,y-.06 if i==0 else y) for i,(x,y) in enumerate(K)]; tp=K[-1][1]; sg=np.array([sd,1,1]); f=lambda x,y,h=0.:gr(np.array([o+X*x+Y*y+Z*(kl*y*abs(y)+kw*x*x+h)]))[0]*sg; nn=Z*sg
        rim=[(x*1.12,y) for x,y in K]+[(-x*1.12,y) for x,y in K[-2::-1]]; n_=len(rim); inn=[(x*.62,.10+(y-.10)*.86) for x,y in rim]; th=.05
        for s_ in (1,-1): # both faces of the leaf
            V=[f(x,y,s_*th*(1-.8*max(y,0)/tp)*.3) for x,y in rim]+[f(x,y,s_*th*(1-.45*max(y,0)/tp)) for x,y in inn]; Ea.add(V,sum([[[i,i+1,i+1+n_],[i,i+1+n_,i+n_]] for i in range(n_-1)],[]),np.array([sk_*.92]*n_+[sk_*1.06]*n_),out=nn*s_); m_=n_//2; V=[f(x,y,s_*th*(1-.45*max(y,0)/tp)) for x,y in inn]; Ea.add(V,sum([[[i,i+1,n_-2-i],[i,n_-2-i,n_-1-i]] for i in range(m_)],[]),np.array([in_*(.70+.55*max(y,0)/tp) for _,y in inn]) if s_>0 else sk_*np.ones((n_,3)),out=nn*s_)
        e_=[(x*.70,.07+(y-.07)*.90) for x,y in rim]; ribbon(Gd,np.array([f(x,y,th*(1-.5*max(y,0)/tp)+.012) for x,y in e_]),np.tile(nn,(n_,1)),.040,GOLD_,up=.004)
        if not FA: g_=gr(np.array([[.665,8.235,.40]]))[0]*sg; dome(Gem,g_+np.array([0,0,.03]),np.array([0,0,1.]),.062,.115,rgb('c4f2e6'),k=6,edge=.6); dome(Gem,g_-np.array([0,0,.03]),np.array([0,0,-1.]),.062,.115,rgb('c4f2e6'),k=6,edge=.6)
    Ea.done()
if STAR:
    W_=.80 if who=='vega' else 1.; FE=who=='vega'; white=np.array(rgb('eef2fa')); night=np.array(rgb('1c3088')); deep=np.array(rgb('0c1650')); glit=np.array(rgb('7db4f0')); Nt=Piece('night2','gloss'); Wh=Piece('shell','gloss')
    # hem of the cap
    A0=[0,.07,.17,.34,.55,.72,.83,.94]; Y0=[8.60,8.68,8.87,8.97,8.88,8.64,8.36,8.60]; az=np.array(sorted(set([-a for a in A0]+A0))); P=[]; N=[]
    for a in az:
        d=np.array([np.sin(a),0,np.cos(a)]); c=np.array([0,np.interp(abs(a),A0,Y0)+.02,.35]); q=bv.ray_cast(Vector(c+d*3.),Vector(-d),4.); P.append(np.array(q[0]) if q[0] is not None else c+d*.8); N.append(np.array(q[1]) if q[0] is not None else d)
    ribbon(Gd,np.array(P),np.array(N),.105,GOLD_,up=.050)
    # the star on the brow
    if FE: o=np.array([0,9.14,1.36]); n=nz_(np.array([0,.26,.96])); out_=[(0,1.22),(.150,.165),(.58,0),(.140,-.140),(0,-.46),(-.140,-.140),(-.58,0),(-.150,.165)]; hi,up_=.13,.05
    else: o,n=front(0,8.90); out_=[(0,.42),(.095,.100),(.29,0),(.090,-.090),(0,-.27),(-.090,-.090),(-.29,0),(-.095,.100)]; hi,up_=.10,.05
    y_=nz_(np.array([0,1.,0])-n*n[1]); x_=np.cross(y_,n); V=[o+n*(up_+hi)]+[o+n*up_+x_*a+y_*b for a,b in out_]; C=[GOLD_*1.25]+[GOLD_*(1.05 if i%2 else .85) for i in range(8)]; Gd.add(V,[[0,1+i,1+(i+1)%8] for i in range(8)],C,out=n); Gd.add([v-n*.02 for v in V[1:]]+[o-n*.01],[[8,i,(i+1)%8] for i in range(8)],GOLD_*.6,out=-n); r_=.105 if FE else .082; dome(Gem,o+n*(up_+hi-.02),n,r_,r_,rgb('3a8cff'))
    if FE: p,n=front(0,8.43); dome(Gem,p+n*.02,n,.062,.105,rgb('3a8cff'))
    # crest of the man: a comet's tail with the night inside
    def crest(K,rx,rz,ns,inl,tilt=None,sds=(1,)):
        Q=crom_(np.array(K,float),ns); rx=crom_(np.array(rx,float)[:,None],ns)[:,0]; rz=crom_(np.array(rz,float)[:,None],ns)[:,0]; E_=[nz_(Q[min(i+1,ns)]-Q[max(i-1,0)]) for i in range(ns+1)]; Nn_=[np.array([0,-e[2],e[1]]) for e in E_]; a0,a1=int(round(inl[0]*ns)),int(round(inl[1]*ns)); col=night if not tilt else glit*.8
        def pt(i,w,u,f_,up=0.): return Q[i]+Nn_[i]*rz[i]*w+np.array([f_*(rx[i]*u+up),0,0])
        for sd in sds:
            def mv(L):
                L=np.array(L,float)
                if not tilt: return L
                c,s=np.cos(tilt[1]),np.sin(tilt[1]); D=L-np.array([0,9.16,0]); L=np.stack([D[...,0]*c-D[...,1]*s+tilt[0],D[...,0]*s+D[...,1]*c+9.16,D[...,2]],-1); L[...,0]*=sd; return L
            for f_ in (1,-1):
                sx=nz_(mv([[f_,9.16,0]])[0]-mv([[0,9.16,0]])[0]); ww=((1,0),(.58,.82),(-.62,.80),(-1,.0)); V=mv([pt(i,w,u,f_) for i in range(ns+1) for w,u in ww]); F=sum([[[i*4+j,i*4+j+4,i*4+j+5],[i*4+j,i*4+j+5,i*4+j+1]] for i in range(ns) for j in range(3)],[]); Wh.add(V,F,white,out=sx)
                n_=a1-a0+1; V=mv([pt(i,w*(1 if a0<i<a1 else .45),u,f_,.016) for i in range(a0,a1+1) for w,u in ((.52,.86),(-.54,.86))]); F=sum([[[i*2,i*2+2,i*2+3],[i*2,i*2+3,i*2+1]] for i in range(n_-1)],[]); C=sum([[np.array(rgb('4a3cb0'))*.9 if not tilt else col*1.15,col] for i in range(n_)],[]); Nt.add(V,F,C,out=sx)
                rim=[V[i*2] for i in range(n_)]+[V[i*2+1] for i in range(n_-1,-1,-1)]+[V[0]]; ribbon(Gd,np.array(rim[:n_] if tilt else rim),np.tile(sx,(n_ if tilt else len(rim),1)),.045 if not tilt else .038,GOLD_,up=.008)
    if not FE:
        crest([(0,9.02,1.16),(0,9.44,.80),(0,9.76,.12),(0,9.88,-.68),(0,9.74,-1.52)],[.034,.058,.064,.050,.030,.006],[.05,.27,.40,.35,.19,.015],9,(.20,.90)); crest([(0,9.00,.96),(0,9.28,.60),(0,9.46,-.02),(0,9.46,-.66),(0,9.34,-1.24)],[.024,.038,.042,.032,.020,.005],[.03,.16,.23,.20,.11,.012],6,(.16,.86),tilt=(.34,.46),sds=(1,-1))
        L=[(0,9.10+.0,1.28),(0,9.40,1.02),(0,9.70,.62)]
    # ears: shells
    S_=.98 if FE else .86
    for sd in (1,-1):
        o=np.array([.72 if FE else .74,7.97,.40]); Y=nz_(np.array([.42,.86,-.42])); Z=np.array([.70,-.02,.70]); Z=nz_(Z-Y*(Z@Y)); X=np.cross(Y,Z); f=lambda x,y,h=0.:(o+X*x+Y*y+Z*(.10*y*abs(y)+.22*x*x+h))*np.array([sd,1,1]); nn=Z*np.array([sd,1,1]); m=12; Rm=lambda t,k:(1-.16*(t/1.32)**2)*(1-.055*k)*S_; T=[-1.32+2.64*i/m for i in range(m+1)]; rim=[(Rm(t,1 if i%2==0 else 0)*np.sin(t),Rm(t,1 if i%2==0 else 0)*np.cos(t)-.12) for i,t in enumerate(T)]; inn=[(x*.88,(y+.12)*.88-.12) for x,y in rim]
        for s_ in (1,-1):
            h=.03*s_; V=[f(0,-.10,h)]+[f(x,y,h) for x,y in inn]; Nt.add(V,[[0,1+i,2+i] for i in range(m)],np.array([glit*.45]+[glit*(1.1 if i%2 else .62) for i in range(m+1)]),out=nn*s_); V=[f(x,y,h) for x,y in inn]+[f(x,y,h*.4) for x,y in rim]; Wh.add(V,sum([[[i,i+1,i+m+2],[i,i+m+2,i+m+1]] for i in range(m)],[]),white,out=nn*s_)
        e=np.array([(.79 if FE else .80),7.93,.52]); ax=nz_(np.array([.86,-.04,.50])); p=(e+ax*.07)*np.array([sd,1,1]); a_=ax*np.array([sd,1,1]); dome(Wh,p-a_*.03,a_,.17,.17,white*.72,hi=.5,edge=1.1); dome(Gem,p+a_*.05,a_,.085,.085,rgb('3a8cff'),k=6)
    # collar: white outside, night inside, a gold edge
    TP_=[(0,8.74),(.55,8.68),(1.08,8.44),(1.52,7.98),(1.84,7.40),(2.18,6.84),(2.62,6.34)] if FE else [(0,7.68),(.60,7.70),(1.10,7.86),(1.50,8.26),(1.74,7.62),(2.06,7.02),(2.46,6.50)]; tx=np.array([a for a,_ in TP_])/1.12; ty=np.array([b for _,b in TP_]); ab=np.array(sorted(set([-a for a in tx]+list(tx)))); 
    def ring(a,y): h_=max(y-6.25,0); r=(.76 if FE else .92)+(.30 if FE else .36)*h_**(1.45 if FE else 1.25)+.10*ss(1.2,2.4,abs(a))*ss(6.9,6.2,y); return np.array([r*np.sin(a),y,.10-r*np.cos(a)]),np.array([np.sin(a),-.35,-np.cos(a)])
    rows=3; Oo=[];Ii=[];No=[]
    for a in ab:
        top=np.interp(abs(a),tx,ty)
        for j in range(rows): y=6.05+(top-6.05)*j/(rows-1); p,n=ring(a,y); Oo.append(p+n*.02); Ii.append(p-n*.02); No.append(n)
    F=[]; 
    for i in range(len(ab)-1):
        for j in range(rows-1): a=i*rows+j; F+=[[a,a+rows,a+rows+1],[a,a+rows+1,a+1]]
    Wh.add(Oo,F,white,out=np.array(No)); vi=np.array(rgb('5a3cc0')); Nt.add(Ii,F,np.array([[deep,night,(night+vi)/2*1.1][k%rows] for k in range(len(Ii))]),out=-np.array(No)); top_i=[Ii[i*rows+rows-1] for i in range(len(ab))]; top_o=[Oo[i*rows+rows-1] for i in range(len(ab))]
    V=[]; F=[]; C=[]; dn=np.array([0,-.07,0])
    for i in range(len(ab)): V+=[top_o[i]+dn+No[i*rows]*np.array([1,0,1])*.012,(top_o[i]+top_i[i])/2+np.array([0,.02,0]),top_i[i]+dn-No[i*rows]*np.array([1,0,1])*.012]; C+=[GOLD_*.9,GOLD_*1.2,GOLD_*.9]
    for i in range(len(ab)-1):
        for j,s_ in ((0,1),(1,-1)): a=i*3+j; q=[[a,a+3,a+4],[a,a+4,a+1]]; ct=np.array([0,V[a][1]-.3,.10]); fn=np.cross(V[a+3]-V[a],V[a+4]-V[a]); q=q if (fn@(No[i*rows]*np.array([1,0,1])))*s_>0 else [z_[::-1] for z_ in q]; F+=q
    Gd.add(V,F,C)
    # the window with the constellation
    win=[(0,6.17),(.36,6.17),(.68,6.10),(.70,5.62),(.60,5.22),(.32,4.82),(0,4.58)] if not FE else [(0,6.20),(.24,5.98),(.42,5.66),(.46,5.34),(.36,5.02),(.18,4.80),(0,4.68)]; full=win+[(-a,b) for a,b in win[-2:0:-1]]; ctr=(0,5.46); L=[]
    zc=max(front(a*.6,ctr[1]+(b-ctr[1])*.6)[0][2] for a,b in full)
    for a,b in full: p,n=front(a*.98,ctr[1]+(b-ctr[1])*.98); L.append(p+np.array([0,0,.045]))
    m=len(L); mid=[np.array([a*.55,ctr[1]+(b-ctr[1])*.55,max(zc+.05,front(a*.55,ctr[1]+(b-ctr[1])*.55)[0][2]+.05)]) for a,b in full]; V=[np.array([0,ctr[1],zc+.085])]+mid+L; C=[night*1.5]+[night*(1.2 if i%3 else .8)+(vi*.35 if i%2 else 0) for i in range(m)]+[deep]*m; F=[[0,1+i,1+(i+1)%m] for i in range(m)]+sum([[[1+i,1+m+i,1+m+(i+1)%m],[1+i,1+m+(i+1)%m,1+(i+1)%m]] for i in range(m)],[]); Nt.add(V,F,C,out=(0,0,1.)); ribbon(Gd,np.array(L+[L[0]]),np.tile([0,0,1.],(m+1,1)),.070,GOLD_,up=.012)
    k_,cx,cy_=(.060,-.02,5.40) if not FE else (.118,0,5.44); ST=[(-4.89,7.41,.055,1),(2.62,6.35,.040,0),(-1.29,-1.94,.036,0),(-.15,-1.20,.036,0),(.90,-.30,.034,0),(-3.04,-9.67,.036,0),(5.27,-8.20,.062,0)] if not FE else [(2.24,2.78,.066,0),(.655,1.60,.036,0),(-1.32,.90,.036,0),(-.42,-2.64,.040,0),(-2.22,-3.31,.040,0)]; LK=[(0,1),(0,2),(1,4),(2,3),(3,4),(2,5),(4,6)] if not FE else [(0,1),(1,2),(2,4),(4,3),(3,1)]
    wv=bvh([(np.concatenate(Nt.V),np.concatenate(Nt.F))]); at=lambda a,b:np.array([cx+a*k_,cy_+b*k_,(lambda q:q[0][2] if q[0] is not None else zc+.06)(wv.ray_cast(Vector((cx+a*k_,cy_+b*k_,5.)),Vector((0,0,-1.)),9.))])
    for i,j in LK: p,q=at(*ST[i][:2]),at(*ST[j][:2]); ribbon(Gd,np.array([p,(p+q)/2+np.array([0,0,.012]),q]),np.tile([0,0,1.],(3,1)),.016,GOLD_*1.1,up=.014)
    for a,b,r,red in ST: p=at(a,b)+np.array([0,0,.030]); c_=np.array(rgb('ff7a4a' if red else 'e8f4ff')); Lit.add([p+np.array([0,r*1.5,0]),p+np.array([r,0,0]),p-np.array([0,r*1.5,0]),p-np.array([r,0,0])],[[0,1,2],[0,2,3]],c_,out=(0,0,1.))
    # the edge of the chest plate, rays of glitter
    ou=np.concatenate([crom_([(.02,6.26),(.50,6.30),(1.0,6.38),(1.62,6.60)],5)[1:],crom_([(1.62,6.60),(1.72,6.08),(1.62,5.50),(1.34,5.02),(.90,4.74),(.10,4.42)],9)[1:]])
    for sd in (1,-1):
        PN=[front(a*W_*.97*sd,b) for a,b in ou]; ribbon(Gd,np.array([p for p,_ in PN]),np.array([n*.5+np.array([0,0,.5]) for _,n in PN]),.062,GOLD_,up=.03)
        da=.30 if FE else .26
        for id_ in (0,2,-2) if FE else (0,2,-2):
            a0,a1=id_*da-.10+.03,(id_+1)*da-.10-.03; r0,r1=(.66,1.22) if not FE else (.70,1.22); r1=r1-(.16 if id_==-2 else 0); q=[front(r_*np.cos(a)*W_*sd,5.46+r_*np.sin(a)) for r_,a in ((r0,a0),(r1,a0),(r1,a1),(r0,a1))]; Nt.add([p+n*.028 for p,n in q],[[0,1,2],[0,2,3]],np.array([glit*.7,glit*1.1,glit*.8,glit*1.15]),out=(0,0,1.))
    # gold edges of the shoulder shells
    PS=.78 if FE else 1.; P0_=np.array([1.88,5.80,.26] if FE else [2.24,6.02,.16])
    for i in range(3):
        Ex,Ey,Ez=1.02-.03*i,.62,.98-.03*i; al=.20+.17*i; pts=[]; nrmz=[]
        for s in np.linspace(-1.75,1.75,9):
            yb=-(.02+.17*(1-ss(0,.85,abs(s)))); a2=(np.cos(s)/Ex)**2+(np.sin(s)/Ez)**2; b2=-2*.30*np.cos(s)/Ex**2; c2=(.30/Ex)**2+(yb/Ey)**2-1; r=(-b2+np.sqrt(max(b2*b2-4*a2*c2,0)))/(2*a2); u=np.array([-.30+r*np.cos(s),yb,r*np.sin(s)]); n=nz_(u/np.array([Ex,Ey,Ez])**2); c,s_=np.cos(al),np.sin(al); R3=lambda v:np.array([v[0]*c-v[1]*s_,v[0]*s_+v[1]*c,v[2]]); pts.append(R3(u*1.03)*PS+P0_+np.array([.09*i,-.30*i,.02*i])*PS); nrmz.append(R3(n))
        if i==1: continue
        for sd in (1,-1): PN=[near(p*np.array([sd,1,1])) for p in pts]; ribbon(Gd,np.array([a_ for a_,_ in PN]),np.array([nz_(b_+n_*np.array([sd,1,1])) for (_,b_),n_ in zip(PN,nrmz)]),.10,GOLD_,up=.035)
    Nt.done(); Wh.done()
Gd.done(); Gem.done(); Lit.done(False)
