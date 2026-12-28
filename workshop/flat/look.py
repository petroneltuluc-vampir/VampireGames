import sys; sys.path.insert(0,sys.argv[1]); from geo import *
d=sys.argv[1]+'/'; pre=sys.argv[2]; B,P=load(); rows=[]
for back in (0,1):
    r=[]
    for k,p in P.items():
        t=cv2.imread(d+(f'peop-people_{k}_tex.png' if pre=='orig' else f'flat-{k}.png'))
        r.append(front(p,t,430,back,x=.33)); 
    rows.append(np.hstack(r))
hd=[]
for k,p in P.items():
    t=cv2.imread(d+(f'peop-people_{k}_tex.png' if pre=='orig' else f'flat-{k}.png')); e=p['bp'][6]; hd.append(front(p,t,146*2,False,1.45,1.85,.1).repeat(1,0))
h=np.hstack(hd); w=max(r.shape[1] for r in rows+[h]); rows=[np.pad(r,((0,0),(0,w-r.shape[1]),(0,0))) for r in rows+[h]]; cv2.imwrite(d+f'look-{pre}.png',np.vstack(rows))
for k,p in P.items():
    m=(p['uv'][:,0]>.6)&(p['uv'][:,0]<.66)&(p['uv'][:,1]>.6)&(p['uv'][:,1]<.68); q=p['pos'][m]; r=q[q[:,0]>0]; print(k,p['sex'],'height',p['pos'][:,1].max().round(3),'eye',r.mean(0).round(4).tolist(),'x',p['pos'][:,0].max().round(2))
