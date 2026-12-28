import sys; from post import *; R=[]
for n in sys.argv[2:]:
    a,N,g,gl,z=cellpic(n,seed=hash(n)%99 if 0 else sum(map(ord,n)))
    A,X=pics(a,N,g,gl,512,512); T=np.tile(A,(2,2,1)); R.append(T)
im=np.concatenate(R,1); cv2.imwrite(sys.argv[1],im[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,93]); print(im.shape)
