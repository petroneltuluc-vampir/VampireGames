import sys; from post import *; R=[]
for n in sys.argv[2:]:
    a,N,g,gl,z=cellpic(n,seed=sum(map(ord,n)),streak=0,moss=0,soot=.4); L=np.array([-.5,.55,.67]); a=a*np.clip((N*L).sum(-1,keepdims=True)*1.15+.35,0,2)*1.6; R.append((srgb(down(a,700,700))*255).astype(np.uint8))
c=4; R+= [np.zeros_like(R[0])]*((-len(R))%c); im=np.concatenate([np.concatenate(R[i:i+c],1) for i in range(0,len(R),c)],0); cv2.imwrite(sys.argv[1],im[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,92]); print(im.shape)
