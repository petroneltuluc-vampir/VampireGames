import sys; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/n11/it/py')
from pap import *; import cv2
def cutout(n): # the person without the glowing background
    im=face(n).resize((384,384),Image.LANCZOS); a=np.asarray(im)[...,::-1].copy(); m=np.full((384,384),cv2.GC_PR_BGD,np.uint8); m[:14]=cv2.GC_BGD; m[:200,:14]=cv2.GC_BGD; m[:200,-14:]=cv2.GC_BGD; cv2.ellipse(m,(192,190),(95,125),0,0,360,cv2.GC_PR_FGD,-1); cv2.ellipse(m,(192,180),(52,72),0,0,360,cv2.GC_FGD,-1); m[345:,90:294]=cv2.GC_FGD; m[270:330,150:234]=cv2.GC_FGD; b=np.zeros((1,65)); f=np.zeros((1,65)); cv2.grabCut(a,m,None,b,f,7,cv2.GC_INIT_WITH_MASK); k=np.where((m==1)|(m==3),255,0).astype(np.uint8); k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); c,l,s,_=cv2.connectedComponentsWithStats(k); k=np.where(l==1+np.argmax(s[1:,4]),255,0).astype(np.uint8) if c>1 else k; k=cv2.GaussianBlur(cv2.erode(k,np.ones((3,3),np.uint8)),(0,0),1.2); return Image.fromarray(np.dstack([np.asarray(im),k]))
if __name__=='__main__':
    L=['me','ilka','ada','mira','drac','varga','nero']; o=Image.new('RGB',(len(L)*250,500),'#5f8fb0')
    for i,n in enumerate(L): c=cutout(n).resize((246,246)); o.paste(c,(i*250,0),c); o.paste(face(n).resize((246,246)),(i*250,250))
    o.save('cut.jpg',quality=88)
