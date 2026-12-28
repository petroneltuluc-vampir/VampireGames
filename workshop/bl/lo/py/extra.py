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
EARS={'falx':((.573,8.470,.324),(.523,8.369,.306)),'marea':((.653,8.499,.360),(.607,8.471,.286))}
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
        CK=rgb('3a8cff')
        for K_ in ([(.44,9.66,1.1),(.46,9.86,.7),(.42,10.02,.2),(.34,10.20,-.3)],[(.40,10.08,-.55),(.26,10.34,-.84),(.17,10.62,-1.00),(.10,10.92,-.90)],[(.70,9.06,.10),(.66,8.90,-.20),(.62,8.60,-.35)],[(.62,9.78,-.10),(.44,10.02,-.66),(.27,10.32,-1.02),(.17,10.62,-1.16)]): lay(Lit,K_,5,.050,CK,g=gr,up=.030,ends=(.2,.15))
    else:
        lay(Gd,[(.03,9.36,1.6),(.115,9.52,1.5),(.150,9.72,1.3),(.115,9.90,.9),(.03,10.02,.6)],5,.056,GOLD_,g=gr); lay(Gd,[(.08,9.12,1.6),(.26,9.26,1.6),(.46,9.30,1.4),(.64,9.20,1.0),(.74,9.04,.62)],7,.062,GOLD_,g=gr); lay(Gd,[(.07,9.33,1.6),(.28,9.46,1.5),(.52,9.52,1.0),(.66,9.36,.5),(.73,9.04,.45)],7,.052,GOLD_,g=gr)
        p,n=front(0,one((0,9.24,1.5))[1]); dome(Gem,p+n*.02,n,.095,.155,rgb('c4f2e6'),k=8,edge=.55); dome(Gd,p+n*.012,n,.125,.190,GOLD_,hi=.1,k=8,edge=.8)
        for sd in (1,-1):
            for q,a,b in (((.46,9.30,1.6),.045,.058),((.70,9.12,1.0),.045,.058)): p,n=near(one((sd*q[0],q[1],q[2]))); dome(Gem,p+n*.02,n,a*1.3,b*1.3,rgb('c4f2e6'),k=6,edge=.55)
        # the crescent: a band of opal between two gold edges, in front and behind
        R_,Cy=.66,10.72; rx_=[.26,.24,.20,.150,.095,.045,.007]; rz_=[.205,.20,.160,.100,.045,.012,.003]; op=[rgb(c) for c in ('9fe6dc','f2e2fa','f4b8dc','c8f4ea','b9a2f0')]
        for s_ in (1,-1):
            V=[]; C=[]; F=[]; IN=[]; OU=[]; m=14
            for i in range(m+1):
                a=(-1+2*i/m)*2.42; u=abs(a)/2.52*6; w=np.interp(u,range(7),rz_); th=np.interp(u,range(7),rx_); c=np.array([np.sin(a),-np.cos(a)]); q0=np.array([0,Cy])+c*(R_-w); q1=np.array([0,Cy])+c*(R_+w); f=lambda q:gr(np.array([[q[0],q[1],.12-.22*(q[1]-9.9)+s_*(th*.80+.028)]]))[0]; A_,B_=f(q0),f(q1); V+=[A_,B_]; C+=[np.array(op[i%5])*.95,np.array(op[(i+2)%5])*.80]; IN.append(A_); OU.append(B_)
            for i in range(m): a=i*2; F+=[[a,a+1,a+3],[a,a+3,a+2]]
            nn=np.array([0,.2,1.])*s_; Gem.add(V,F,C,out=nn)
            for L_ in (IN,OU): ribbon(Gd,np.array(L_),np.tile(nz_(nn),(m+1,1)),.050,GOLD_,up=.006)
        # the black moon between the tips, with a burning ring
        pe=gr(np.array([[0,10.86,.12-.22*.96]]))[0]; Bk=Piece('moon2','matte'); V=[pe+np.array([0,.172,0])]; F=[]
        for i in range(1,5): t=i/5*np.pi; V+=[pe+.172*np.array([np.sin(t)*np.cos(a),np.cos(t),np.sin(t)*np.sin(a)]) for a in np.arange(8)/8*2*np.pi]
        V.append(pe-np.array([0,.172,0])); F+=[[0,1+j,1+(j+1)%8] for j in range(8)]+[[33,25+j,25+(j+1)%8] for j in range(8)]
        for i in range(3):
            for j in range(8): a=1+i*8+j; b=1+i*8+(j+1)%8; F+=[[a,b,b+8],[a,b+8,a+8]]
        Bk.add(V,F,rgb('09060f'),out=np.array(V)-pe); Bk.done(False); fr_=nz_(np.array([0,.10,1.]))
        for s_ in (1,-1):
            nn=fr_*s_; V=[]; C=[]; F=[]
            for i in range(16):
                a=i/16*2*np.pi; x_=np.array([1.,0,0]); y_=np.cross(fr_,x_); d=x_*np.cos(a)+y_*np.sin(a); V+=[pe+d*.166+nn*.045,pe+d*.200+nn*.050,pe+d*.262+nn*.012]; C+=[rgb('6a30c8'),rgb('f4e4ff'),rgb('9a4cff')]
            for i in range(16):
                for j in range(2): a=i*3+j; b=((i+1)%16)*3+j; F+=[[a,b,b+1],[a,b+1,a+1]]
            Lit.add(V,F,C,out=nn)
        CK=rgb('b060ff')
        for K_ in ([(.70,9.00,.10),(.66,8.84,-.15),(.60,8.56,-.25)],[(.36,9.62,1.2),(.36,9.82,.8),(.26,9.96,.4)]): lay(Lit,K_,4,.044,CK,g=gr,up=.030,ends=(.2,.15))
    # ears: three spikes on each side, skin outside, dark violet inside, a gold edge. EA: where the lower two grow (from the sculpture)
    FA=who=='falx'; Ea=Piece('ear','matte'); sk_,in_=[np.array(rgb(c)) for c in (('86829a','32245c') if FA else ('b2aac6','4a2c82'))]
    KE=[(.17,-.04),(.225,.28),(.175,.68),(.090,1.24),(.0,1.90)] if FA else [(.15,-.04),(.200,.25),(.155,.60),(.080,1.06),(.0,1.62)]; KS=[KE[0],KE[1],(.150,.80) if FA else (.130,.72),KE[-1]]; EA=EARS[who]
    SP=[(np.array([.60,8.52,.36]),(.60,.34,-.95),(.86,.05,.52),KE,.085,-.55),(np.array(EA[0]),(.58,.02,-.95),(.86,.0,.52),[(x*.60,y*.62) for x,y in KS],.12,-.7),(np.array(EA[1]),(.52,-.30,-.90),(.88,.0,.46),[(x*.42,y*.52) for x,y in KS],.16,-.8)] if FA else \
       [(np.array([.61,8.46,.38]),(.62,.52,-.92),(.86,-.08,.52),KE,.10,-.55),(np.array(EA[0]),(.60,.12,-.95),(.86,-.04,.52),[(x*.62,y*.66) for x,y in KS],.14,-.7),(np.array(EA[1]),(.54,-.20,-.90),(.88,-.02,.46),[(x*.44,y*.56) for x,y in KS],.18,-.8)]
    for sd in (1,-1):
        for e_i,(o,Yd,Zd,K,kl,kw) in enumerate(SP):
            Y=nz_(np.array(Yd)); Z=nz_(np.array(Zd)); Z=nz_(Z-Y*(Z@Y)); X=np.cross(Y,Z); tp=K[-1][1]; sg=np.array([sd,1,1]); f=lambda x,y,h=0.:gr(np.array([o+X*x+Y*y+Z*(kl*y*abs(y)+kw*x*x+h)]))[0]*sg; nn=Z*sg
            rim=[(x*1.12,y) for x,y in K]+[(-x*1.12,y) for x,y in K[-2::-1]]; n_=len(rim); inn=[(x*.62,.10*tp/1.6+(y-.10*tp/1.6)*.86) for x,y in rim]; th=.05 if e_i==0 else .036
            for s_ in (1,-1): # both faces of the leaf
                V=[f(x,y,s_*th*(1-.8*max(y,0)/tp)*.3) for x,y in rim]+[f(x,y,s_*th*(1-.45*max(y,0)/tp)) for x,y in inn]; tip=[1-.55*ss(.55,1.,max(y,0)/tp) for _,y in rim]; Ea.add(V,sum([[[i,i+1,i+1+n_],[i,i+1+n_,i+n_]] for i in range(n_-1)],[]),np.array([sk_*.92*k for k in tip]+[sk_*1.06*k for k in tip]),out=nn*s_); m_=n_//2; V=[f(x,y,s_*th*(1-.45*max(y,0)/tp)) for x,y in inn]; Ea.add(V,sum([[[i,i+1,n_-2-i],[i,n_-2-i,n_-1-i]] for i in range(m_)],[]),np.array([in_*(.70+.55*max(y,0)/tp) for _,y in inn]) if s_>0 else np.array([sk_*k for k in tip]),out=nn*s_)
            e_=[(x*.70,.07*tp/1.6+(y-.07*tp/1.6)*.90) for x,y in rim]; ribbon(Gd,np.array([f(x,y,th*(1-.5*max(y,0)/tp)+.012) for x,y in e_]),np.tile(nn,(n_,1)),.040 if e_i==0 else .030,GOLD_,up=.004)
        if not FA: g_=gr(np.array([[.665,8.235,.40]]))[0]*np.array([sd,1,1]); dome(Gem,g_+np.array([0,0,.03]),np.array([0,0,1.]),.062,.115,rgb('c4f2e6'),k=6,edge=.6); dome(Gem,g_-np.array([0,0,.03]),np.array([0,0,-1.]),.062,.115,rgb('c4f2e6'),k=6,edge=.6)
    Ea.done()
    if not FA: # her collar: seven long blades, violet, black at the tips, a gold edge
        Cl=Piece('collar2','gloss'); KB=[(.26,-.08),(.415,.42),(.33,.98),(.165,1.58)]; c0,c1,c2=[np.array(rgb(c)) for c in ('341e5c','8c7eb0','180a2a')]
        for o,Yd,Zd,kl,kw,sds in (((0,6.45,-.52),(0,1,-.10),(0,.10,1),-.02,.40,(1,)),((.44,6.44,-.47),(.24,1,-.12),(-.14,.11,1),.02,.42,(1,-1)),((.84,6.38,-.36),(.56,1.,-.14),(-.30,.13,1),.05,.44,(1,-1)),((1.18,6.28,-.20),(1.02,.90,-.16),(-.46,.16,1),.07,.46,(1,-1))):
            o=np.array(o); Y=nz_(np.array(Yd,float)); Z=np.array(Zd,float); Z=nz_(Z-Y*(Z@Y)); X=np.cross(Y,Z)
            for sd in sds:
                sg=np.array([sd,1,1]); f=lambda x,y,h=0.:gr(np.array([o+X*x+Y*y+Z*(kl*y*abs(y)+kw*x*x+h)]))[0]*sg; nn=Z*sg; cc=lambda y:(lambda h_:(c0*(1-.9*ss(0,.55,h_))+c1*.9*ss(0,.55,h_))*(1-.92*ss(.62,.98,h_))+c2*.92*ss(.62,.98,h_))((o[1]+Y[1]*y-6.3)/2.3)
                for s_ in (1,-1):
                    V=[];C=[];F=[]
                    for i,(x,y) in enumerate(KB): V+=[f(-x,y),f(0,y,s_*.075*(1-.6*y/2.26)),f(x,y)]; C+=[cc(y)*.80,cc(y)*1.25,cc(y)*.80]
                    V.append(f(0,2.26)); C.append(cc(2.26))
                    for i in range(3):
                        for j in range(2): a=i*3+j; F+=[[a,a+3,a+4],[a,a+4,a+1]]
                    F+=[[9,12,10],[10,12,11]]; Cl.add(V,F,C,out=nn*s_)
                rim=[(-x,y) for x,y in KB]+[(0,2.26)]+[(x,y) for x,y in KB[::-1]]; ribbon(Gd,np.array([f(x*.93,y*.985) for x,y in rim]),np.tile(-nn,(len(rim),1)),.045,GOLD_,up=.020)
        Cl.done()
if STAR:
    W_=.80 if who=='vega' else 1.; FE=who=='vega'; white=np.array(rgb('dfe5f4')); night=np.array(rgb('16266e')); deep=np.array(rgb('0a1240')); glit=np.array(rgb('2c50b4')); Nt=Piece('night2','gloss'); Wh=Piece('shell','gloss')
    # hem of the cap
    A0=[0,.07,.17,.34,.55,.72,.83,.94]; Y0=[8.40,8.49,8.61,8.75,8.93,9.00,8.44,8.02]; az=np.array(sorted(set([-a for a in A0]+A0))); P=[]; N=[]
    for a in az:
        d=np.array([np.sin(a),0,np.cos(a)]); c=np.array([0,np.interp(abs(a),A0,Y0)+.02,.35]); q=bv.ray_cast(Vector(c+d*3.),Vector(-d),4.); P.append(np.array(q[0]) if q[0] is not None else c+d*.8); N.append(np.array(q[1]) if q[0] is not None else d)
    ribbon(Gd,np.array(P),np.array(N),.105,GOLD_,up=.050)
    # the star on the brow
    if FE: # ten rays, each a ridge
        o=np.array([0,9.14,1.36]); n=nz_(np.array([0,.26,.96])); y_=nz_(np.array([0,1.,0])-n*n[1]); x_=np.cross(y_,n)
        for an,L_ in ((0,1.40),(.50,1.08),(-.50,1.08),(1.02,.82),(-1.02,.82),(1.62,.60),(-1.62,.60),(2.42,.32),(-2.42,.32),(np.pi,.44)):
            u=x_*np.sin(an)+y_*np.cos(an); w=x_*np.cos(an)-y_*np.sin(an); hw=(.050+.052*L_)*1.12; q=[o+n*.03+u*L_,o+n*.03+w*hw+u*.13,o+n*.03-u*.05,o+n*.03-w*hw+u*.13]
            for s_ in (1,-1): V=q+[o+n*(.03+s_*(.045+.50*hw))+u*.15]; Gd.add(V,[[4,i,(i+1)%4] for i in range(4)],[GOLD_*1.05,GOLD_*.80,GOLD_*.7,GOLD_*.80,GOLD_*1.35],out=n*s_)
        dome(Gem,o+n*.115,n,.125,.125,rgb('2a78ff'))
    else:
        o,n=front(0,8.90); out_=[(0,.42),(.095,.100),(.29,0),(.090,-.090),(0,-.27),(-.090,-.090),(-.29,0),(-.095,.100)]; hi,up_=.10,.05
        y_=nz_(np.array([0,1.,0])-n*n[1]); x_=np.cross(y_,n); V=[o+n*(up_+hi)]+[o+n*up_+x_*a+y_*b for a,b in out_]; C=[GOLD_*1.25]+[GOLD_*(1.05 if i%2 else .85) for i in range(8)]; Gd.add(V,[[0,1+i,1+(i+1)%8] for i in range(8)],C,out=n); Gd.add([v-n*.02 for v in V[1:]]+[o-n*.01],[[8,i,(i+1)%8] for i in range(8)],GOLD_*.6,out=-n); dome(Gem,o+n*(up_+hi-.02),n,.082,.082,rgb('3a8cff'))
    if FE: p,n=front(0,8.60); dome(Gem,p+n*.02,n,.062,.105,rgb('2a78ff'))
    # the man's comb: five blades, white at the foot, midnight blue at the tips
    if not FE:
        tipc=np.array(rgb('0e1854'))
        for y0_,z0_,y1_,z1_,w_,t_ in ((8.98,1.00,9.62,1.02,.190,.080),(9.12,.70,10.02,.60,.270,.105),(9.18,.30,10.42,-.04,.330,.125),(9.16,-.14,10.36,-.80,.330,.120),(9.04,-.50,9.94,-1.36,.260,.095)):
            a_=np.array([0,y0_-.10,z0_]); c_=np.array([0,y1_,z1_]); m_=(a_+c_)/2+np.array([0,.10,.09])*np.linalg.norm(c_-a_); Q=crom_([a_,m_,c_],4); W4=np.interp(np.arange(5)/4,[0,.5,1],[w_,w_*.62,.004]); T4=np.interp(np.arange(5)/4,[0,.5,1],[t_,t_*.72,.003]); V=[]; C=[]
            for i in range(5):
                e=nz_(Q[min(i+1,4)]-Q[max(i-1,0)]); nn=np.array([0,-e[2],e[1]]); V+=[Q[i]+nn*W4[i],Q[i]+np.array([T4[i],0,0]),Q[i]-nn*W4[i],Q[i]-np.array([T4[i],0,0])]; k=ss(9.45,10.05,Q[i][1]+.22*ss(0.,-1.2,Q[i][2])); C+=[(white*(1-k)+tipc*k)*g for g in (.92,1.12,.92,1.12)]
            V=np.array(V); F=sum([[[i*4+j,i*4+(j+1)%4,i*4+4+(j+1)%4],[i*4+j,i*4+4+(j+1)%4,i*4+4+j]] for i in range(3) for j in range(4)],[])+[[12+j,12+(j+1)%4,16] for j in range(4)]; Wh.add(V,F,C,out=V-np.repeat(Q,4,0))
    # ears: shells
    S_=.94 if FE else .92
    for sd in (1,-1):
        o=np.array([.72 if FE else .74,7.97,.40]); Y=nz_(np.array([.42,.86,-.42])); Z=np.array([.70,-.02,.70]); Z=nz_(Z-Y*(Z@Y)); X=np.cross(Y,Z); f=lambda x,y,h=0.:(o+X*x+Y*y+Z*(.10*y*abs(y)+.22*x*x+h))*np.array([sd,1,1]); nn=Z*np.array([sd,1,1]); m=12; Rm=lambda t,k:(.66 if k else 1.28)*(1+.16*np.cos((t-.10)*1.2)-.10*(t/1.32)**2)*S_; T=[-1.32+2.64*i/m for i in range(m+1)]; rim=[(Rm(t,1 if i%2==0 else 0)*np.sin(t),Rm(t,1 if i%2==0 else 0)*np.cos(t)-.12) for i,t in enumerate(T)]; inn=[(x*.86,(y+.12)*.86-.12) for x,y in rim]
        for s_ in (1,-1):
            h=.03*s_; V=[f(0,-.10,h)]+[f(x,y,h) for x,y in inn]; Nt.add(V,[[0,1+i,2+i] for i in range(m)],np.array([glit*.45]+[glit*(1.1 if i%2 else .62) for i in range(m+1)]),out=nn*s_); V=[f(x,y,h) for x,y in inn]+[f(x,y,h*.4) for x,y in rim]; Wh.add(V,sum([[[i,i+1,i+m+2],[i,i+m+2,i+m+1]] for i in range(m)],[]),white,out=nn*s_)
        e=np.array([(.79 if FE else .80),7.93,.52]); ax=nz_(np.array([.86,-.04,.50])); p=(e+ax*.07)*np.array([sd,1,1]); a_=ax*np.array([sd,1,1]); dome(Wh,p-a_*.03,a_,.17,.17,white*.72,hi=.5,edge=1.1); dome(Gem,p+a_*.05,a_,.085,.085,rgb('3a8cff'),k=6)
    # collar: white outside, night inside, a gold edge
    TP_=[(0,9.30),(.26,8.30),(.52,9.10),(.80,8.12),(1.06,8.86),(1.32,7.86),(1.56,8.42),(1.76,7.50),(2.10,6.86),(2.60,6.34)] if FE else [(0,7.60),(.40,8.10),(.72,7.66),(1.02,8.56),(1.28,7.86),(1.58,9.02),(1.76,7.90),(2.06,7.08),(2.46,6.50)]; tx=np.array([a for a,_ in TP_])/1.12; ty=np.array([b for _,b in TP_]); ab=np.array(sorted(set([-a for a in tx]+list(tx)))); 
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
