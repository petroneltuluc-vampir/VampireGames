# puts the relief into the source and writes racing/canyon.js
import numpy as np,base64,sys
S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/n15/'
D=np.load(S+'py/wall.npz')['D'].astype(np.float32); H,W=D.shape; q=D.reshape(96,H//96,128,W//128).mean((1,3)); b=np.clip((q+6)/9.9*255,0,255).round().astype(np.uint8)
s=open(S+'js/canyon.src.js').read(); assert s.count('@RELIEF@')==1; s=s.replace('@RELIEF@',base64.b64encode(b.tobytes()).decode()); open('/home/user/wizard-repo/racing/canyon.js','w').write(s); print('canyon.js',len(s)//1024,'KB, relief',q.min().round(1),q.max().round(1))
