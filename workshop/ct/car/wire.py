# a quick look at the light copies: wire.py out.jpg names...
import sys,numpy as np,cv2; D='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/ct/car/'
def pic(V,F,az,el,W=760,H=430,fit=None):
    V=np.concatenate([V,V*[-1,1,1]]); F=np.concatenate([F,F[:,::-1]+len(V)//2]); a,e=np.radians([az,el]); d=np.array([np.sin(a)*np.cos(e),np.sin(e),np.cos(a)*np.cos(e)]); r=np.cross([0,1,0],d); r/=np.linalg.norm(r); u=np.cross(d,r); lo,hi=V.min(0),V.max(0); c=(lo+hi)/2; P=np.stack([(V-c)@r,(V-c)@u],1); q=P.max(0)-P.min(0); s=min(W/q[0],H/q[1])*.94; m=(P.max(0)+P.min(0))/2; P=(P-m)*[s,-s]+[W/2,H/2]; T=V[F]; n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); n/=np.linalg.norm(n,axis=1)[:,None]+1e-9; z=(T.mean(1))@d; o=np.argsort(z); im=np.full((H,W,3),40,np.uint8); L=np.array([.4,.8,.45]); L/=np.linalg.norm(L)
    for i in o:
        if n[i]@d<=0: continue
        k=.25+.75*max(0,n[i]@L); p=np.round(P[F[i]]*8).astype(np.int32); cv2.fillConvexPoly(im,p,(int(200*k),int(190*k),int(180*k)),cv2.LINE_AA,3); cv2.polylines(im,[p],True,(30,30,60),1,cv2.LINE_AA,3)
    return im
if __name__=='__main__':
    R=[]
    for n in sys.argv[2:]:
        d=np.load(D+'low/'+n+'.npz'); R.append(np.concatenate([pic(d['V0'],d['F0'],35,12),pic(d['V1'],d['F1'],35,12)],1)); R.append(np.concatenate([pic(d['V0'],d['F0'],150,14),pic(d['V2'],d['F2'],35,12)],1))
    cv2.imwrite(sys.argv[1],np.concatenate(R,0),[cv2.IMWRITE_JPEG_QUALITY,88])
