import sys; from post import *; R=[]
for n in sys.argv[3:]: a=np.load(S+'rooms/'+n+'.npy').astype(np.float32); R.append(cv2.resize((srgb(a)*255).astype(np.uint8),(int(sys.argv[2]),)*2,interpolation=cv2.INTER_AREA))
c=6; R+=[np.zeros_like(R[0])]*((-len(R))%c); im=np.concatenate([np.concatenate(R[i:i+c],1) for i in range(0,len(R),c)],0); cv2.imwrite(sys.argv[1],im[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,92]); print(im.shape)
