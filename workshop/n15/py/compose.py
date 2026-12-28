# compose.py NAME: the baked light becomes one picture: colour = light from everywhere (square root), and a map of distances to the edge of the sun's shade
import sys,json,numpy as np; from PIL import Image; from scipy import ndimage as nd
S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/n15/'; N=sys.argv[1]; J=json.load(open(S+'bake/%s.json'%N)); L=lambda p:np.load(S+'bake/%s-%s.npy'%(N,p)).astype(np.float32); f32=np.float32
SKY,SAND=np.array([1.0,1.0,1.0],f32)*float(sys.argv[2] if len(sys.argv)>2 else .62),float(sys.argv[3] if len(sys.argv)>3 else 1.0)
sun,nl,sky,sand=L('sun')[:,:,0],L('normal')[:,:,0],L('sky'),L('sand'); H2,W2=sun.shape; H,W=H2//2,W2//2; A=np.zeros((H,W),f32); C=np.zeros((H,W,3),f32); amb=sky*SKY+sand*SAND; g=amb.mean(2,keepdims=True); amb=g+(amb-g)*.72
R=6. # texels of the big picture = 1.5 m
for q in J['sheets']:
    a=np.frombuffer(open(S+'bake/%s.bin'%N,'rb').read(),np.float32,q['L'][1],q['L'][0]).reshape(-1,2); x0,x1=int(round(a[:,0].min()*W-.5)),int(round(a[:,0].max()*W+.5)); y0,y1=int(round(a[:,1].min()*H-.5)),int(round(a[:,1].max()*H+.5)); whole=x1-x0>=W-1; q['box']=(x0,y0,x1,y1)
    v=sun[y0*2:y1*2,x0*2:x1*2]>.5; k=nl[y0*2:y1*2,x0*2:x1*2]; no=k<.04
    if no.any() and not no.all(): i=nd.distance_transform_edt(no,return_distances=False,return_indices=True); v=np.where(no,v[i[0],i[1]],v)
    P=24; v=np.pad(v,((P,P),(P,P)),mode='edge'); 
    if whole: v[:,:P]=v[:,-2*P:-P]; v[:,-P:]=v[:,P:2*P]
    v=nd.gaussian_filter(v.astype(f32),.8)>.5
    d=(np.clip(nd.distance_transform_edt(v),0,R)-np.clip(nd.distance_transform_edt(~v),0,R)) if v.any() and not v.all() else np.full(v.shape,R if v.all() else -R,f32)
    d=d[P:-P,P:-P].reshape(y1-y0,2,x1-x0,2).mean((1,3)); A[y0:y1,x0:x1]=.5+d/(2*R)
    h0,h1,w0,w1=y0//2,(y1+1)//2,x0//2,(x1+1)//2; c=amb[h0:h1,w0:w1]; md='wrap' if whole else 'nearest'
    c=nd.gaussian_filter(np.where(c.sum(2,keepdims=True)>0,c,np.median(c,(0,1))),(.7,.9,0),mode=['nearest',md,'nearest'])
    gy=(np.arange(y0,y1)+.5)/2-.5-h0; gx=(np.arange(x0,x1)+.5)/2-.5-w0; C[y0:y1,x0:x1]=np.stack([nd.map_coordinates(c[:,:,e],np.meshgrid(gy,gx,indexing='ij'),order=1,mode='nearest') for e in range(3)],-1)
print('brightest light',round(float(np.percentile(C[C.sum(2)>0],99.8)),3)); M=.8; rgb=np.sqrt(np.clip(C/M,0,1)); out=np.concatenate([rgb,A[:,:,None]],2); out=(np.clip(out,0,1)*255+.5).astype(np.uint8)
# fill the seams between the boxes so that small copies of the picture do not bleed black
used=np.zeros((H,W),bool)
for q in J['sheets']: x0,y0,x1,y1=q['box']; used[y0:y1,x0:x1]=True
i=nd.distance_transform_edt(~used,return_distances=False,return_indices=True); out=out[i[0],i[1]]
np.save(S+'bake/%s-lm.npy'%N,out); Image.fromarray(out[:,:,:3]).save(S+'bake/%s-amb.png'%N); Image.fromarray(out[:,:,3]).save(S+'bake/%s-sun.png'%N); json.dump({'max':M},open(S+'bake/%s-lm.json'%N,'w')); fl=[q for q in J['sheets'] if q['name']=='floor'][0]['box'] if any(q['name']=='floor' for q in J['sheets']) else None
print('max',round(M,3),'mean light',C[used].mean(0).round(3)); 
if fl: r=out[fl[1]:fl[3],:,3]>127; print('sun on the road',round(float(r[24:40].mean()),2),'on the whole floor',round(float(r.mean()),2))
