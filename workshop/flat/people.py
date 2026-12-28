import sys,cv2,numpy as np
d=sys.argv[1]+'/'; cv2.setNumThreads(2)
N=['me','vampM','vampF','hum0','hum1','hum2','hum3','zom0','zom1','zom2','zom3']; sheet=[]
def flat(img,mask,k,sg,med,lw=1.0,seed=3):
    """k colours; every spot takes the colour that rules its neighbourhood, so small spots vanish"""
    m=cv2.medianBlur(img,med) if med>1 else img
    lab=cv2.cvtColor(m,cv2.COLOR_BGR2LAB).astype(np.float32); lab[...,0]*=lw; P=lab[mask]
    cv2.setRNGSeed(seed); _,_,C=cv2.kmeans(P[::3],k,None,(3,40,.3),3,cv2.KMEANS_PP_CENTERS)
    w=mask.astype(np.float32); best=None; sc=np.zeros(mask.shape,np.float32)-1; L=np.zeros(mask.shape,int)
    lbl=np.argmin(((lab[:,:,None]-C[None,None])**2).sum(-1),-1)
    for i in range(k):
        s=cv2.GaussianBlur(((lbl==i)&mask).astype(np.float32),(0,0),sg); u=s>sc; sc[u]=s[u]; L[u]=i
    out=np.zeros_like(img)
    for i in range(k):
        q=(lbl==i)&mask
        if q.any(): out[L==i]=np.median(img[q],0)
    return out
for n in N:
    t=cv2.imread(d+f'peop-people_{n}_tex.png',cv2.IMREAD_UNCHANGED); t=cv2.resize(t,(1152,768),interpolation=cv2.INTER_AREA)
    a=t[...,3] if t.shape[2]==4 else np.full(t.shape[:2],255,np.uint8); c=t[...,:3].copy(); z=n[:3]=='zom'; H,W=768,1152; h=W//2
    mask=c.max(-1)>10; mask=cv2.morphologyEx(mask.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((7,7)))>0
    if n in('me','vampM'): mask[:]=True
    out=c.copy(); f=int(H*.45); f2=int(H*.7)
    out[:,:h]=flat(c[:,:h],mask[:,:h],5 if z else 6,16 if z else 3.5 if n in('me','vampM','vampF') else 6,21 if z else 9)
    out[:f,h:]=flat(c[:f,h:],mask[:f,h:],5 if z else 6,4 if z else 1.8,9 if z else 5)
    if (a[f2:,h:]>20).any() and mask[f2:,h:].any(): out[f2:,h:]=flat(c[f2:,h:],mask[f2:,h:],2,3,5)
    for lo in (slice(f,f2),): # the ear-side strip and hair beside the eyes
        x=h+int(W*.18); 
        if mask[lo,x:].any(): out[lo,x:]=flat(c[lo,x:],mask[lo,x:],2,3,5)
    a=np.where(a>110,255,0).astype(np.uint8); cv2.imwrite(d+f'flat-{n}.png',np.dstack([out,a])); sheet.append(cv2.resize(out,(533,355),interpolation=cv2.INTER_AREA))
sheet.append(np.zeros_like(sheet[0])); cv2.imwrite(d+'v4.png',np.vstack([np.hstack(sheet[i:i+3]) for i in range(0,12,3)]))
