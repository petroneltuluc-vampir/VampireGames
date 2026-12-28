import sys,cv2,numpy as np
# grid.py out.jpg columns prefix names...
S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/ct/shots/'; n=int(sys.argv[2]); R=[]
for k in sys.argv[4:]:
    k=k.split(':')[0]; a=cv2.imread(S+sys.argv[3]+'-'+k+'.png'); a=np.zeros((400,500,3),np.uint8) if a is None else a; cv2.putText(a,k,(8,20),0,.6,(255,255,255),2,cv2.LINE_AA); cv2.putText(a,k,(8,20),0,.6,(0,0,0),1,cv2.LINE_AA); R.append(a)
while len(R)%n: R.append(np.zeros_like(R[0]))
cv2.imwrite(sys.argv[1],np.concatenate([np.concatenate(R[i:i+n],1) for i in range(0,len(R),n)],0),[cv2.IMWRITE_JPEG_QUALITY,90])
