import sys
B=sys.argv[1]
def rep(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:90]); return s.replace(a,b)
s=open(B+'/cc/star.cpp').read()
s=rep(s,"    if(!FEM){ star4(A,Sst,p,Pstar,.75f,GOLD,0);","    if(LO){} else if(!FEM){ star4(A,Sst,p,Pstar,.75f,GOLD,0);")
s=rep(s,"if(((id%3)+3)%3==0) A.add(GOLD,","if(!LO&&((id%3)+3)%3==0) A.add(GOLD,")
s=rep(s,"} else A.add(GOLD,rnd(top+.01f,bd-.045f,.026f)); }","} else if(!LO) A.add(GOLD,rnd(top+.01f,bd-.045f,.026f)); }")
open(B+'/cc/starlo.cpp','w').write(s)
fb=B+'/lo/py/bust3.py'; t=open(fb).read()
t=rep(t,"(STAR and nm in('pearl','gem')): continue","(STAR and nm in('pearl','gem')) or (MOON and nm=='collar'): continue"); open(fb,'w').write(t)
fe=B+'/lo/py/extra.py'; e=open(fe).read()
e=rep(e,"    Ea.done()\nif STAR:","""    Ea.done()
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
if STAR:"""); open(fe,'w').write(e)
