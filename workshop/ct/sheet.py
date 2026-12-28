import sys,cv2,numpy as np
# sheet.py out.jpg prefix [names...]: ten views on one picture
S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/ct/'; N=sys.argv[3:] or ['street','street2','cross','shops','wall','alley','roofs','church','fair','cars']
R=[]
for n in N:
    a=cv2.imread(S+'shots/'+sys.argv[2]+'-'+n+'.png'); a=np.zeros((560,1200,3),np.uint8) if a is None else a; R.append(cv2.resize(a,(1000,int(a.shape[0]*1000/a.shape[1])),interpolation=cv2.INTER_AREA))
if len(R)%2: R.append(np.zeros_like(R[0]))
cv2.imwrite(sys.argv[1],np.concatenate([np.concatenate(R[i:i+2],1) for i in range(0,len(R),2)],0),[cv2.IMWRITE_JPEG_QUALITY,90])
