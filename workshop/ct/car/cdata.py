# the cars for the game: shapes, wheels, plates ->  low/game.npz + low/game.json
import sys,os,json,numpy as np; from cbake import shoot,D; from cpack import NAMES
A=np.load(D+'low/all.npz')
def aff(name): # place in the picture = base + s*a + t*b, for the two directions of a flat piece
    P=A[name+'.P']; U=A[name+'.U']; P=P[:,1:] if name.endswith('w') else P[:,:2]; M=np.c_[np.ones(len(P)),P]; X,_,_,_=np.linalg.lstsq(M,U,rcond=None); return [round(float(v),6) for v in X.ravel()]
def reach(car,x,y,hx,hy,face): # how far the light copies stand out behind the plate: lower and upper edge of a flat board in front of them; face: f front, b back, s side (x is then z)
    g=np.random.default_rng(1).random((400,2)); s=g.sum(1)>1; g[s]=1-g[s]; W=np.c_[1-g.sum(1),g]; R=[]
    for k in(0,1):
        P=A[f'{car}{k}.P']; F=A[f'{car}{k}.F']; T=P[F]; q=np.einsum('sk,tkc->tsc',W,T).reshape(-1,3); q=np.r_[q,q*[-1,1,1]]; a,b=(q[:,0],q[:,2]*(1 if face=='f' else -1)) if face in 'fb' else (q[:,2],q[:,0]); m=(np.abs(a-x)<hx)&(np.abs(q[:,1]-y)<hy)&(b>(1.4 if face in 'fb' else .8))
        if car=='pickup' and face=='b': m&=np.abs(q[:,0])>.055
        R.append(np.c_[(q[:,1]-y)[m],b[m]])
    R=np.concatenate(R); up=R[R[:,0]>hy*.5][:,1].max(); lo=R[R[:,0]<-hy*.5][:,1].max(); e=np.clip((up-lo)/(1.5*hy),-.5,.5); z=(R[:,1]-e*R[:,0]).max()+.002; return float(z-e*hy),float(z+e*hy)
# number plates and writing: car -> (face, x or z, y, half width, half height, piece of the sheet x0,y0,x1,y1 in m, kind: 2 plate, 3 sign that changes, 0 fixed)
PL=(0,0,.5333,.125); SG=dict(city=[('f',0,.420,.262,.058,PL,2),('b',0,.678,.262,.058,PL,2)],sedan=[('f',0,.405,.262,.056,PL,2),('b',0,.650,.262,.058,PL,2)],pickup=[('f',0,.560,.262,.058,PL,2),('b',0,.565,.262,.058,PL,2)],hearse=[('b',0,.640,.262,.058,PL,2)],
 ambu=[('f',0,.575,.262,.058,PL,2),('b',0,.690,.262,.058,PL,2),('s',-1.38,2.08,.62,.1027,(0,.375,1.6,.64),0),('F',0,2.49,.42,.0695,(0,.375,1.6,.64),0)],bus=[('f',0,.520,.262,.058,PL,2),('b',0,.520,.262,.058,PL,2),('f',0,2.590,.755,.116,(0,.65,1.6,.90),3),('b',0,2.590,.27,.095,(.02,.66,.50,.89),0)])
CAB=json.load(open(D+'cab.json')); J={}; O={}
def pillars(car):
    Z=np.load(D+'low/'+car+'.hit.npz'); H=Z['H0']; g=(H['m']==10)&Z['o0']&(np.abs(Z['n0'][:,0])>.62); p=H['p'][g]; a,b=CAB[car]['cab'][2:4]; s=np.abs(p[:,1]-(a*.55+b*.45))<.05; z=np.sort(p[s][:,2]); d=np.diff(z); i=np.nonzero(d>.018)[0]; return [round(float((z[k]+z[k+1])/2),3) for k in i[::-1]]
for n in NAMES:
    o=dict(lod=[],w=[[float(v) for v in l.split()] for l in open(D+n+'.info')],wf=aff(n+'w'),wt=aff(n+'t'),signs=[],pil=pillars(n),**CAB[n])
    for k in range(3):
        a=n+str(k); P=A[a+'.P'].copy(); 
        if n=='pickup': s=(P[:,0]>.875)&(P[:,1]<.43)&(P[:,2]>-.5)&(P[:,2]<1.1); P[s]+=[-.045,.045,0] # the step sits at the sill
        o['lod'].append([len(P),A[a+'.F'].size]); O[f'{a}P']=np.round(P*4000).astype(np.int16); N=A[a+'.N']; O[f'{a}N']=np.c_[np.round(N*127),np.zeros(len(N))].astype(np.int8); O[f'{a}U']=np.round(np.clip(A[a+'.U'],0,1)*65535).astype(np.uint16); O[f'{a}I']=A[a+'.F'].astype(np.uint16).ravel()
    for f,x,y,hx,hy,r,kind in SG[n]:
        a,b=(1.4735,1.4735) if f=='F' else reach(n,x,y,hx,hy,f); z=(a+b)/2+(.004 if f!='F' else 0); e=(b-a)/2/hy; q=(1+e*e)**.5; u,e=1/q,e/q
        L=dict(f=[([x,y,z],[1,0,0],[0,u,e])],F=[([x,y,z],[1,0,0],[0,1,0])],b=[([x,y,-z],[-1,0,0],[0,u,-e])],s=[([z,y,x],[0,0,-1],[e,u,0]),([-z,y,x],[0,0,1],[-e,u,0])])[f]
        for c,rt,up in L: o['signs'].append([round(float(v),4) for v in [*c,*rt,*up,hx,hy,*r]]+[kind])
    J[n]=o; print(n,o['pil'],[[round(v,3) for v in s[:3]] for s in o['signs']],o['lod'])
J['sheet']=aff('sign'); json.dump(J,open(D+'low/game.json','w')); np.savez(D+'low/game.npz',**O); print('bytes',sum(v.nbytes for v in O.values()))
