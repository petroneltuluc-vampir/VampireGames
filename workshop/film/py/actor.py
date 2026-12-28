# moves the figure: bones -> points, faces -> skin, teeth, beard; everything with numbers, then into Blender
import sys,os,math,time,pickle,numpy as np; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'
import bpy
def B(v): return np.stack([v[...,0],-v[...,2],v[...,1]],-1)
def ss(a,b,x): t=np.clip((np.asarray(x,float)-a)/(b-a),0,1); return t*t*(3-2*t)
def rx(a): c,s=math.cos(a),math.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def ry(a): c,s=math.cos(a),math.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def rz(a): c,s=math.cos(a),math.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def nz(v): return v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9)
def vnormals(V,F):
    n=np.cross(V[F[:,2]]-V[F[:,0]],V[F[:,-1]]-V[F[:,1]]); N=np.zeros_like(V)
    for i in range(F.shape[1]): N[:,0]+=np.bincount(F[:,i],n[:,0],len(V)); N[:,1]+=np.bincount(F[:,i],n[:,1],len(V)); N[:,2]+=np.bincount(F[:,i],n[:,2],len(V))
    return nz(N)
def rotabout(P,ang,ax): # turn of every point round the vertical through ax (x,z) by its own angle
    c,s=np.cos(ang),np.sin(ang); x=P[...,0]-ax[0]; z=P[...,2]-ax[1]; return np.stack([ax[0]+c*x+s*z,P[...,1],ax[1]-s*x+c*z],-1)
class Actor:
    def __init__(s,rig=S+'film/d/rig.pkl'):
        X=pickle.load(open(rig,'rb')); s.X=X; s.BN=X['BN']; s.BI={n:i for i,n in enumerate(s.BN)}; s.par=X['parent']; s.J={**X['RB'],**X['J']}; s.R=X['REC']; sk=next(r for n,r in s.R.items() if r['name']=='skin'); s.sk=sk; ids=sk['ids']; s.faces={}
        nh=len(X['hV'])
        for n,(i,d) in X['faces'].items(): a=np.zeros((nh,3),np.float32); a[i]=d; s.faces[n]=a
        from scipy.spatial import cKDTree
        F=sk['F']; V=sk['V'].astype(float); s.N0=vnormals(V,F); T=cKDTree(V)
        # face hair sits on the skin: nearest point of the skin with a small frame
        e0=np.zeros(len(V),int); 
        for a,b in((0,1),(1,2),(2,3),(3,0)): e0[F[:,a]]=F[:,b]
        s.e0=e0
        for n,r in s.R.items():
            if r['name'] in('beard','silver2','brow','lash'): d,i=T.query(r['V'][:,0].astype(float),k=3); w=1/(d+.004); r['si']=i; r['sw']=(w/w.sum(1,keepdims=True)).astype(np.float32); r['fr0']=s.frame(V,s.N0,i[:,0])
            if r['name']=='nfur': r['off']=r['V']-r['V'][:,:1]
            if r['name'] in('eyeball','cornea'): c=[X['eyes'][k] for k in'lr']; m=r['V'].mean(0); k='l' if m[0]>0 else 'r'; r['side']=k
        # control points on the head: each one turns as its whole neighbourhood turns (best fit), hair takes the mean of the nearest ones
        hd=np.where(V[:,1]>s.J['Neck'][1]-.6)[0]; q=np.floor(V[hd]/.10).astype(int); _,u=np.unique(q,axis=0,return_index=True); s.cp=hd[u]; Th=cKDTree(V[hd]); d,i=Th.query(V[s.cp],k=30); s.cn=hd[i]; w=np.exp(-(d/.13)**2)+1e-5; s.cw=w/w.sum(1,keepdims=True); c0=(V[s.cn]*s.cw[...,None]).sum(1); s.cq=(V[s.cn]-c0[:,None])*s.cw[...,None]; Tc=cKDTree(V[s.cp])
        for n,r in s.R.items():
            if r['name'] in('beard','silver2','brow','lash'): d,i=Tc.query(r['V'][:,0].astype(float),k=6); w=np.exp(-(d/.11)**2)+1e-5; r['ci']=i; r['cw']=w/w.sum(1,keepdims=True)
        # skin under the clothes is cut away, so that nothing shows through
        W=sk['W']; hand=np.zeros(len(V))
        for i,n in enumerate(s.BN): hand+=W[:,i] if any(k in n for k in('Hand','Finger','Thumb','Index','Middle','Ring','Pinky','Palm')) else 0
        far=np.minimum(np.linalg.norm(V-np.asarray(s.J['L_Hand'],float),axis=1),np.linalg.norm(V-np.asarray(s.J['R_Hand'],float),axis=1)); hid=(V[:,1]<13.55)&(hand<.30)&(far>.55); s.nhid=int(hid.sum())
        import bmesh; o=bpy.data.objects[next(n for n,r in s.R.items() if r['name']=='skin')]; bm=bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[f for f in bm.faces if all(hid[v.index] for v in f.verts)],context='FACES_ONLY'); bm.to_mesh(o.data); bm.free(); assert len(o.data.vertices)==len(V)
        # the wall of the mouth: gums and teeth must stay inside it
        c=np.array([0,15.76,.85]); q=(np.abs(V[:,0])<.66)&(V[:,1]>15.2)&(V[:,1]<16.25)&(V[:,2]>.35); s.wall=np.where(q&(((V-c)*s.N0).sum(1)<0))[0]; s.outer=np.where((np.abs(V[:,0])<.95)&(V[:,1]>14.9)&(V[:,1]<16.6)&(V[:,2]>.1)&(((V-c)*s.N0).sum(1)>0))[0]
        d,i=cKDTree(V[s.outer]).query(V[s.wall],k=4); w=1/(d+.01)**2; w/=w.sum(1,keepdims=True); bp=(V[s.outer][i]*w[...,None]).sum(1); bn=nz((s.N0[s.outer][i]*w[...,None]).sum(1)); s.deep=np.minimum(.05,np.maximum(0,-.75*((V[s.wall]-bp)*bn).sum(1))) # so deep it lies under the skin at least
        ed=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]); inv=-np.ones(len(V),int); inv[s.wall]=np.arange(len(s.wall)); ed=inv[ed]; s.wed=ed[(ed>=0).all(1)&(ed[:,0]!=ed[:,1])]
        s.eyec={k:np.asarray(X['eyes'][k][0],float) for k in 'lr'}; s.ob={n:bpy.data.objects[n] for n in s.R if n in bpy.data.objects}; s.neck=np.asarray(s.J['Neck'],float); s.head=np.asarray(s.J['Head'],float); s.pivot=np.array([0,s.neck[1]+.1,s.neck[2]+.15])
        cp=X['cape']; s.capeN=None
    def turns(s,Vs): # turn of every control point
        P=Vs[s.cn]; c=(P*s.cw[...,None]).sum(1); M=np.einsum('nki,nkj->nij',s.cq,P-c[:,None]); U,_,Vt=np.linalg.svd(M); d=np.sign(np.linalg.det(np.einsum('nij,njk->nik',U,Vt))); Vt[:,2]*=d[:,None]; return np.einsum('nji,nkj->nik',Vt,U)
    sway=np.zeros(3)
    def frame(s,V,N,i): t=nz(V[s.e0[i]]-V[i]); n=N[i]; t=nz(t-n*(t*n).sum(1,keepdims=True)); return np.stack([t,np.cross(n,t),n],-1) # columns
    def fk(s,turn,root_R=np.eye(3),root_t=np.zeros(3),fixed={}):
        "turn: bone -> 3x3 turn in the axes of the room in rest; root last"
        T=[None]*len(s.BN)
        for i,n in enumerate(s.BN):
            M=np.eye(4); a=np.asarray(s.J[n],float); R=turn.get(n)
            if R is not None: M[:3,:3]=R; M[:3,3]=a-R@a
            T[i]=M if s.par[i]<0 else T[s.par[i]]@M
        T=np.array(T); G=np.eye(4); G[:3,:3]=root_R; G[:3,3]=root_t; return np.einsum('ij,njk->nik',G,T)
    def skin(s,P,W,T): # linear blend
        P=np.asarray(P,np.float32); T=T.astype(np.float32); o=np.zeros_like(P); used=np.where(W.max(0)>1e-4)[0]
        for i in used:
            w=W[:,i]; k=np.nonzero(w>1e-4)[0]; o[k]+=w[k,None]*(P[k]@T[i,:3,:3].T+T[i,:3,3])
        return o
    def pose(s,T,face={},gaze=None,lag=None,cape=None,hide=()):
        """T: bone matrices; face: amounts of the faces; gaze: point in the room the eyes look at; lag: function (height share 0..1 -> bone matrix index mix) for the long hair; cape: points of the cape in the room"""
        s.RT=None; s.WT=None; X=s.X; out={}; H=T[s.BI['Head']]; nh=len(X['hV']); D=np.zeros((nh,3),np.float32)
        for n,a in face.items():
            if abs(a)>1e-4: D+=s.faces[n]*np.float32(a)
        s.D=D; low=X['lowteeth']; P=X['hV'][low].astype(float); Q=P+D[low]; pc,qc=P.mean(0),Q.mean(0); U,_,Vt=np.linalg.svd((P-pc).T@(Q-qc)); d=np.sign(np.linalg.det(Vt.T@U.T)); Rj=Vt.T@np.diag([1,1,d])@U.T; s.jaw=(Rj,qc-Rj@pc)
        sk=s.sk; V=sk['V']+D[sk['ids']]
        from scipy.spatial import cKDTree
        K=cKDTree(V[s.outer]); No=vnormals(V.astype(float),sk['F'])[s.outer]; Vo=V[s.outer]; s.OT=(K,Vo.astype(float),No); mv=np.zeros((len(s.wall),3)); n=len(s.wall)
        for q in range(8):
            d,i=K.query(V[s.wall]+mv,k=4); w=1/(d+.01)**2; w/=w.sum(1,keepdims=True); bp=(Vo[i]*w[...,None]).sum(1); bn=nz((No[i]*w[...,None]).sum(1)); h=((V[s.wall]+mv-bp)*bn).sum(1); mv-=bn*np.clip(h+s.deep,0,.12)[:,None]
            if q<6: c_=np.maximum(np.bincount(s.wed[:,0],minlength=n),1)[:,None]; av=np.stack([np.bincount(s.wed[:,0],mv[s.wed[:,1],k],n) for k in range(3)],1)/c_; mv=np.where(s.deep[:,None]>.004,mv*.5+av*.5,mv)
        V=V.copy(); V[s.wall]+=mv; s.V1=V; s.push=float(np.linalg.norm(mv,axis=1).max()); Vs=s.skin(V,sk['W'],T); s.Vs=Vs; Ns=vnormals(Vs.astype(float),sk['F'])
        for n,r in s.R.items():
            nm=r['name']
            if n in hide or n not in s.ob: continue
            if nm.startswith('tooth') and int((n.split('.')+['0'])[1])%7>=5: s.ob[n].hide_render=True; continue
            if nm=='skin': out[n]=Vs
            elif nm in('eyeball','cornea'):
                c=s.eyec[r['side']]; cw=H[:3,:3]@c+H[:3,3]; R=H[:3,:3]
                if gaze is not None:
                    v=R.T@(np.asarray(gaze,float)-cw); v/=np.linalg.norm(v); yaw=math.atan2(v[0],v[2]); pit=-math.asin(v[1]); yaw=max(-.62,min(.62,yaw)); pit=max(-.40,min(.40,pit)); R=R@ry(yaw)@rx(pit)
                out[n]=(r['V']-c)@R.T+cw
            elif 'part' in r:
                V=r['V'].astype(float)
                if r['part']=='tongue': V=V+D[r['ids']]
                elif r['part']=='lo': V=V@s.jaw[0].T+s.jaw[1]
                if nm.startswith('gum') or (nm.startswith('tooth') and int((n.split('.')+['0'])[1])%7>=3):
                    mv=np.zeros_like(V); f_=1. if nm.startswith('gum') else ss(1.24,1.08,V[:,2])[:,None]; dp=.032+.043*ss(1.26,1.08,V[:,2])
                    for _ in range(6): d,i=s.OT[0].query(V+mv,k=4); w=1/(d+.01)**2; w/=w.sum(1,keepdims=True); bp=(s.OT[1][i]*w[...,None]).sum(1); bn=nz((s.OT[2][i]*w[...,None]).sum(1)); h=((V+mv-bp)*bn).sum(1); mv-=bn*np.clip(h+dp,0,.12)[:,None]*f_
                    if nm.startswith('tooth'): l=np.linalg.norm(mv,axis=1); mv=mv.sum(0)/len(V)*1.3; mv=np.ones((len(V),1))*mv*min(1,.05/(np.linalg.norm(mv)+1e-9))
                    V=V+mv
                out[n]=V@H[:3,:3].T+H[:3,3]
            elif nm in('beard','silver2','brow','lash'):
                i=r['si']; w=r['sw']; root0=(sk['V'][i]*w[...,None]).sum(1); root1=(Vs[i]*w[...,None]).sum(1); 
                if s.RT is None: s.RT=s.turns(Vs.astype(float))
                M=(s.RT[r['ci']]*r['cw'][...,None,None]).sum(1); U,_,Vt=np.linalg.svd(M); R=np.einsum('nij,njk->nik',U,Vt); out[n]=root1[:,None]+np.einsum('nij,nkj->nki',R,r['V']-root0[:,None])
            elif nm=='nfur': rt=s.skin(r['V'][:,0],r['W'],T); M=np.einsum('nb,bij->nij',r['W'],T[:,:3,:3]); out[n]=rt[:,None]+np.einsum('nij,nkj->nki',M,r['off'])
            elif nm in('hair','silver'): out[n]=s.longhair(r,T,H,lag)
            elif n.startswith('sh_cape') and cape is not None:
                if s.capeN is None or s.capeN[0] is not cape: s.capeN=(cape,vnormals(cape,X['cape']['F']))
                th=X['cape']['thick']; out[n]=cape+s.capeN[1]*(th/2 if n.endswith('0') else -th/2)
            elif r.get('W') is not None: out[n]=s.skin(r['V'],r['W'],T)
        return out
    def longhair(s,r,T,H,lag):
        "roots with the head; what hangs down goes more and more with the shoulders and comes later; it slides round the neck like a cloth"
        P=r['V'].reshape(-1,3); C=T[s.BI['Spine2']]; y=P[:,1]; nk=s.neck[1]; w=ss(nk-.9,nk+1.35,y) # 1 head, 0 back
        k=np.linspace(0,1,r['V'].shape[1]); k=np.tile(k,len(r['V'])); HL=lag if lag is not None else H; a=P@H[:3,:3].T+H[:3,3]; al=P@HL[:3,:3].T+HL[:3,3]; b=P@C[:3,:3].T+C[:3,3]; u=ss(.12,.75,k)[:,None]; a=a*(1-u)+al*u
        # turn between chest and head about the neck is shared out by angle, so nothing gets thin
        RC=C[:3,:3]; Rr=RC.T@HL[:3,:3]; yaw=math.atan2(Rr[0,2],Rr[2,2]); piv=(s.neck[0],s.neck[2]+.05); q=rotabout(P,yaw*w,piv); c=q@RC.T+C[:3,3]; e=(ss(nk+2.1,nk+1.1,y))[:,None]; o=a*(1-e)+c*e; o=o+s.sway*(ss(.35,1.,k)**1.5)[:,None]; return o.reshape(r['V'].shape)
    def apply(s,out):
        for n,V in out.items():
            o=s.ob[n]; r=s.R[n]; Q=B(np.asarray(V)).astype(np.float32).ravel()
            if r['kind']=='mesh': o.data.vertices.foreach_set('co',Q); o.data.update()
            else: o.data.attributes['position'].data.foreach_set('vector',Q); o.data.update_tag()
