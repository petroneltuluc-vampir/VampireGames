# t_lit.py out.jpg height name... : the finished game pictures (weathered) under a slanting light, side by side at their true shape
import sys; from post import *; H=int(sys.argv[2]); R=[]
for n in sys.argv[3:]:
    tile=n[:3] in('win','wal') or n=='tower'; d=np.load(S+'cells/'+n+'.npz')['box']; w=int(round(H*(d[1]-d[0])/(d[3]-d[2]))); k=1
    if w>H*1.8: k=H*1.8/w
    a,N,g,gl,z=cellpic(n,seed=sum(map(ord,n)),tile=tile,streak=.55 if tile else .65,moss=.35 if tile else .25); w2,h2=int(w*k),int(H*k); A=down(a,w2,h2); Q=down(N,w2,h2); L=np.array([-.45,.5,.74]); sh=np.clip((Q*L).sum(-1,keepdims=True),0,1)*1.2+.30; im=(srgb(A*sh*1.5)*255).astype(np.uint8); pad=np.zeros((H,w2+6,3),np.uint8); pad[:h2,:w2]=im; R.append(pad)
im=np.concatenate(R,1); cv2.imwrite(sys.argv[1],im[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,92]); print(im.shape)
