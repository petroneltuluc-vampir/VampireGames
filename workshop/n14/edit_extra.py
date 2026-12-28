import sys
fn=sys.argv[1]; s=open(fn).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# ---- moon: glowing cracks in the skull, three spikes on each side, a wider crescent and a black moon with a burning ring
rep("        Lit.add(V,F,C,out=n)\n    else:","        Lit.add(V,F,C,out=n)\n        CK=rgb('3a8cff')\n        for K_ in ([(.44,9.66,1.1),(.46,9.86,.7),(.42,10.02,.2),(.34,10.20,-.3)],[(.40,10.08,-.55),(.26,10.34,-.84),(.17,10.62,-1.00),(.10,10.92,-.90)],[(.70,9.06,.10),(.66,8.90,-.20),(.62,8.60,-.35)],[(.62,9.78,-.10),(.44,10.02,-.66),(.27,10.32,-1.02),(.17,10.62,-1.16)]): lay(Lit,K_,5,.050,CK,g=gr,up=.030,ends=(.2,.15))\n    else:")
rep("R_,Cy=.60,10.66; rx_=[.26,.24,.20,.150,.095,.045,.007]; rz_=[.205,.20,.165,.115,.060,.020,.004]","R_,Cy=.66,10.72; rx_=[.26,.24,.20,.150,.095,.045,.007]; rz_=[.205,.20,.160,.100,.045,.012,.003]")
rep("a=(-1+2*i/m)*2.30; u=abs(a)/2.42*6;","a=(-1+2*i/m)*2.42; u=abs(a)/2.52*6;")
rep("            for L_ in (IN,OU): ribbon(Gd,np.array(L_),np.tile(nz_(nn),(m+1,1)),.050,GOLD_,up=.006)\n","""            for L_ in (IN,OU): ribbon(Gd,np.array(L_),np.tile(nz_(nn),(m+1,1)),.050,GOLD_,up=.006)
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
""")
a=s.index("    # ears: one long leaf each"); b=s.index("    Ea.done()\nif STAR:")
s=s[:a]+"""    # ears: three spikes on each side, skin outside, dark violet inside, a gold edge. EA: where the lower two grow (from the sculpture)
    FA=who=='falx'; Ea=Piece('ear','matte'); sk_,in_=[np.array(rgb(c)) for c in (('86829a','32245c') if FA else ('b2aac6','4a2c82'))]
    KE=[(.17,-.04),(.225,.28),(.175,.68),(.090,1.24),(.0,1.90)] if FA else [(.15,-.04),(.200,.25),(.155,.60),(.080,1.06),(.0,1.62)]; KS=[KE[0],KE[1],(.150,.80) if FA else (.130,.72),KE[-1]]; EA=EARS[who]
    SP=[(np.array([.60,8.52,.36]),(.60,.34,-.95),(.86,.05,.52),KE,.085,-.55),(np.array(EA[0]),(.58,.02,-.95),(.86,.0,.52),[(x*.60,y*.62) for x,y in KS],.12,-.7),(np.array(EA[1]),(.52,-.30,-.90),(.88,.0,.46),[(x*.42,y*.52) for x,y in KS],.16,-.8)] if FA else \\
       [(np.array([.61,8.46,.38]),(.62,.52,-.92),(.86,-.08,.52),KE,.10,-.55),(np.array(EA[0]),(.60,.12,-.95),(.86,-.04,.52),[(x*.62,y*.66) for x,y in KS],.14,-.7),(np.array(EA[1]),(.54,-.20,-.90),(.88,-.02,.46),[(x*.44,y*.56) for x,y in KS],.18,-.8)]
    for sd in (1,-1):
        for e_i,(o,Yd,Zd,K,kl,kw) in enumerate(SP):
            Y=nz_(np.array(Yd)); Z=nz_(np.array(Zd)); Z=nz_(Z-Y*(Z@Y)); X=np.cross(Y,Z); tp=K[-1][1]; sg=np.array([sd,1,1]); f=lambda x,y,h=0.:gr(np.array([o+X*x+Y*y+Z*(kl*y*abs(y)+kw*x*x+h)]))[0]*sg; nn=Z*sg
            rim=[(x*1.12,y) for x,y in K]+[(-x*1.12,y) for x,y in K[-2::-1]]; n_=len(rim); inn=[(x*.62,.10*tp/1.6+(y-.10*tp/1.6)*.86) for x,y in rim]; th=.05 if e_i==0 else .036
            for s_ in (1,-1): # both faces of the leaf
                V=[f(x,y,s_*th*(1-.8*max(y,0)/tp)*.3) for x,y in rim]+[f(x,y,s_*th*(1-.45*max(y,0)/tp)) for x,y in inn]; tip=[1-.55*ss(.55,1.,max(y,0)/tp) for _,y in rim]; Ea.add(V,sum([[[i,i+1,i+1+n_],[i,i+1+n_,i+n_]] for i in range(n_-1)],[]),np.array([sk_*.92*k for k in tip]+[sk_*1.06*k for k in tip]),out=nn*s_); m_=n_//2; V=[f(x,y,s_*th*(1-.45*max(y,0)/tp)) for x,y in inn]; Ea.add(V,sum([[[i,i+1,n_-2-i],[i,n_-2-i,n_-1-i]] for i in range(m_)],[]),np.array([in_*(.70+.55*max(y,0)/tp) for _,y in inn]) if s_>0 else np.array([sk_*k for k in tip]),out=nn*s_)
            e_=[(x*.70,.07*tp/1.6+(y-.07*tp/1.6)*.90) for x,y in rim]; ribbon(Gd,np.array([f(x,y,th*(1-.5*max(y,0)/tp)+.012) for x,y in e_]),np.tile(nn,(n_,1)),.040 if e_i==0 else .030,GOLD_,up=.004)
        if not FA: g_=gr(np.array([[.665,8.235,.40]]))[0]*np.array([sd,1,1]); dome(Gem,g_+np.array([0,0,.03]),np.array([0,0,1.]),.062,.115,rgb('c4f2e6'),k=6,edge=.6); dome(Gem,g_-np.array([0,0,.03]),np.array([0,0,-1.]),.062,.115,rgb('c4f2e6'),k=6,edge=.6)
"""+s[b:]
# ---- stars: the edge of the helmet low over the eyes, five blades, a crown of rays, spiky fins, a collar of thorns, darker blue
rep("white=np.array(rgb('eef2fa')); night=np.array(rgb('1c3088')); deep=np.array(rgb('0c1650')); glit=np.array(rgb('7db4f0'))","white=np.array(rgb('dfe5f4')); night=np.array(rgb('16266e')); deep=np.array(rgb('0a1240')); glit=np.array(rgb('2c50b4'))")
rep("Y0=[8.60,8.68,8.87,8.97,8.88,8.64,8.36,8.60]","Y0=[8.40,8.49,8.61,8.75,8.93,9.00,8.44,8.02]")
a=s.index("    if FE: o=np.array([0,9.14,1.36])"); b=s.index("    # ears: shells\n")
s=s[:a]+"""    if FE: # ten rays, each a ridge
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
"""+s[b:]
rep("S_=.98 if FE else .86","S_=.94 if FE else .92")
rep("Rm=lambda t,k:(1-.16*(t/1.32)**2)*(1-.055*k)*S_","Rm=lambda t,k:(.66 if k else 1.28)*(1+.16*np.cos((t-.10)*1.2)-.10*(t/1.32)**2)*S_")
rep("inn=[(x*.88,(y+.12)*.88-.12) for x,y in rim]","inn=[(x*.86,(y+.12)*.86-.12) for x,y in rim]")
rep("[(0,8.74),(.55,8.68),(1.08,8.44),(1.52,7.98),(1.84,7.40),(2.18,6.84),(2.62,6.34)] if FE else [(0,7.68),(.60,7.70),(1.10,7.86),(1.50,8.26),(1.74,7.62),(2.06,7.02),(2.46,6.50)]","[(0,9.30),(.26,8.30),(.52,9.10),(.80,8.12),(1.06,8.86),(1.32,7.86),(1.56,8.42),(1.76,7.50),(2.10,6.86),(2.60,6.34)] if FE else [(0,7.60),(.40,8.10),(.72,7.66),(1.02,8.56),(1.28,7.86),(1.58,9.02),(1.76,7.90),(2.06,7.08),(2.46,6.50)]")
open(fn,'w').write(s)
fb=sys.argv[2]; t=open(fb).read()
def r2(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
r2("('rigel','glit'):'6fa6e4',('vega','glit'):'6fa6e4',('rigel','night'):'16266e',('vega','night'):'16266e'","('rigel','glit'):'2a4ca8',('vega','glit'):'2a4ca8',('rigel','night'):'101c54',('vega','night'):'101c54'")
r2("rgb('e6ebf5')) # clean shapes lie on top","rgb('dce2f1')) # clean shapes lie on top")
r2("('rigel','dark'):'2a3350',('vega','dark'):'2a3350'","('rigel','dark'):'1c2340',('vega','dark'):'1c2340'")
r2("('falx','under'):'2c1c54',('marea','under'):'382266'","('falx','under'):'22143f',('marea','under'):'2a1850'")
open(fb,'w').write(t)
