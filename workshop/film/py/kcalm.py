# the drawn pictures calmed over time along the movement: kcalm.py [workers index]  f/kt -> f/ko
import sys,os; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; sys.path.insert(0,S+'film/py')
import cv2,numpy as np; from functools import lru_cache; import mid
W,I=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (1,0); A=S+'film/f/kt/'; Z=S+'film/f/z/'; O=S+'film/f/ko/'; os.makedirs(O,exist_ok=True); cv2.setNumThreads(2)
@lru_cache(8)
def draw(f): a=cv2.imread(A+'%04d.png'%f); return None if a is None else a.astype(np.float32)/255
@lru_cache(8)
def real(f): im=cv2.imread(Z+'%04d.png'%f,cv2.IMREAD_UNCHANGED).astype(np.float32)[...,2::-1]; return cv2.GaussianBlur(im/(65535. if im.max()>300 else 255.),(0,0),1.)
def warp(a,F): n=a.shape[0]; X,Y=np.meshgrid(np.arange(n,dtype=np.float32),np.arange(n,dtype=np.float32)); return cv2.remap(a,X+F[...,0],Y+F[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
WT={2:.85,4:.5}
FR=[int(x) for x in os.environ['F'].split(',')] if os.environ.get('F') else range(0,407,2)
for k,f in enumerate(FR):
    if k%W!=I or draw(f) is None: continue
    a=draw(f); acc=a.copy(); w=np.ones(a.shape[:2],np.float32); r=real(f)
    for d in(-4,-2,2,4):
        if not 0<=f+d<407 or draw(f+d) is None: continue
        F=mid.flow(r,real(f+d)); b=np.clip(warp(draw(f+d),F),0,1); e=np.abs(np.sqrt(np.clip(warp(real(f+d),F),0,1))-np.sqrt(np.clip(r,0,1))).max(-1); e=cv2.GaussianBlur(e,(0,0),1.5); q=WT[abs(d)]*np.exp(-(e/.07)**2); acc+=b*q[...,None]; w+=q
    o=acc/w[...,None]; o=np.clip(o+.35*(o-cv2.GaussianBlur(o,(0,0),1.1)),0,1); t=f/24.; fade=1. # the fading is already in the pictures
    cv2.imwrite(O+'%04d.png'%f,(o*255+.5).astype(np.uint8))
print('done',flush=True)
