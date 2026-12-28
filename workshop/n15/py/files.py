# files.py race|flag|pictures : writes the pictures of the canyon into the game (racing/*.webp)
import sys,json,os,numpy as np; from PIL import Image
S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/n15/'; O='/home/user/wizard-repo/racing/'
def put(a,name,q): Image.fromarray(a).save(O+name,quality=q,method=6); print(name,a.shape[1],'x',a.shape[0],os.path.getsize(O+name)//1024,'KB')
def dim(f,k): a=(np.asarray(Image.open(f).convert('RGB')).astype(np.float32)/255)**2.2*np.array(k,np.float32); return (np.clip(a,0,1)**(1/2.2)*255+.5).astype(np.uint8)
for w in sys.argv[1:]:
    if w=='pictures':
        put(np.asarray(Image.open(S+'w4.png').convert('RGB')),'canyon-rock.webp',88)
        put(dim(S+'road.png',(.80,.785,.765)),'canyon-road.webp',85)
        if os.path.exists(S+'sand.png'): put(dim(S+'sand.png',(.80,.785,.765)),'canyon-sand.webp',85)
    else: # the light: colour of the light from everywhere above, the distance to the edge of the sun's shade below
        a=np.load(S+'bake/%s-lm.npy'%w); h=a.shape[0]; o=np.concatenate([a[:,:,:3],np.repeat(a[:,:,3:],3,2)],0); put(o,'canyon-light-%s.webp'%w,90)
        b=np.asarray(Image.open(O+'canyon-light-%s.webp'%w).convert('RGB')).astype(int); print('  largest error: light',abs(b[:h]-o[:h]).max(),'shade',abs(b[h:].mean(2)-o[h:,:,0]).max().round(1),'mean',abs(b[h:].mean(2)-o[h:,:,0]).mean().round(2),'max light',json.load(open(S+'bake/%s-lm.json'%w))['max'])
