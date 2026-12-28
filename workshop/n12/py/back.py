# the street behind the open doors: back.py in.png street.png out.png ; same camera angles for both pictures
import sys,cv2,math,numpy as np
def street(path,n,FOV=75.,PITCH=-8.,F2=64.,dy=0.): # what the camera sees of the photo (level view, F2 wide)
    P=cv2.imread(path)[...,:3][...,::-1].astype(np.float32)/255; h=P.shape[0]; f=(n/2)/math.tan(math.radians(FOV/2)); y,x=np.mgrid[0:n,0:n].astype(np.float32)+.5; X=(x-n/2)/f; Y=-(y-n/2)/f; a=math.radians(PITCH); dyy=Y*math.cos(a)+math.sin(a); dz=math.cos(a)-Y*math.sin(a); u=X/dz; v=dyy/dz+dy; f2=(h/2)/math.tan(math.radians(F2/2)); return cv2.remap(P,(u*f2+h/2-.5).astype(np.float32),(h/2-v*f2-.5).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
if __name__=='__main__':
    a=cv2.imread(sys.argv[1],cv2.IMREAD_UNCHANGED).astype(np.float32); a/=65535. if a.max()>300 else 255.; a=a[...,[2,1,0,3]]; n=a.shape[0]; b=np.clip(street(sys.argv[2],n),0,1); al=a[...,3:]; o=a[...,:3]*al+b*(1-al); cv2.imwrite(sys.argv[3],(np.clip(o,0,1)[...,::-1]*255).astype(np.uint8))
