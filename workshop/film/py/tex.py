# pictures for the church: from the workshop of the city, plus a floor of old flagstones and a carpet
import numpy as np, cv2; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; O=S+'film/tex/'
srgb=lambda C:np.where(C<=.0031308,C*12.92,1.055*np.power(np.maximum(C,1e-9),1/2.4)-.055); w=lambda n,a:cv2.imwrite(O+n,(np.clip(a,0,1)[...,::-1]*255+.5).astype(np.uint8))
for n in('stone','stoneD','wood','slate'):
    z=np.load(S+'ct/cells/'+n+'.npz'); a=z['alb'].astype(np.float32); m=z['nor'].astype(np.float32); w(n+'_a.png',srgb(a)); w(n+'_n.png',m*.5+.5); w(n+'_m.png',z['msc'].astype(np.float32)); print(n,a.mean((0,1)),z['msc'].astype(np.float32).mean((0,1)),m.mean((0,1)))
for n in('stained','altar','canvas'): z=np.load(S+'ct/extra/'+n+'.npz'); a=z['A']; a=cv2.resize(a,(1024,1024),interpolation=cv2.INTER_CUBIC); cv2.imwrite(O+n+'_a.png',a[...,::-1]); cv2.imwrite(O+n+'_x.png',z['X'][...,3])
rng=np.random.RandomState(3); M=2048
def fn(s,seed,p=1.8): # soft noise that repeats, 0..1
    r=np.random.RandomState(seed); f=np.fft.fftfreq(M)*M; k=np.hypot(*np.meshgrid(f,f)); a=np.where((k>0),1/np.maximum(k,s)**p,0); q=np.fft.ifft2(np.fft.fft2(r.randn(M,M))*a).real; q=(q-q.mean())/q.std(); return q
# flagstones: rows of different height, stones of different width, 6.4 m x 6.4 m
rows=np.array([.92,.70,1.05,.84,.62,.98,.72,.57]); rows=rows/rows.sum()*M; y0=0; idm=np.zeros((M,M),np.int32); ed=np.full((M,M),1e3,np.float32); X,Y=np.meshgrid(np.arange(M),np.arange(M)); wx=fn(3,11)*7; wy=fn(3,12)*7; i=1
for h in rows:
    ws=rng.uniform(.55,1.35,6); ws=ws/ws.sum()*M; x0=rng.uniform(0,M)
    for q in ws:
        dx=np.mod(X+wx-x0,M); dy=np.mod(Y+wy-y0,M); k=(dx<q)&(dy<h); e=np.minimum(np.minimum(dx,q-dx),np.minimum(dy,h-dy)); idm[k]=i; ed[k]=e[k]; i+=1; x0+=q
    y0+=h
r=rng.rand(400,6); ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); n1=fn(6,1,1.6); n2=fn(40,2,1.3); n3=fn(2,3,2.); cr=np.abs(fn(5,4,1.9)); crack=ss(.035,.0,cr)*(r[idm,3]<.22); jo=ss(2.,11.+3*0,ed+n2*1.2); wear=ss(0,46,ed+n1*9)
H=jo*(.62+.38*wear)+.10*(r[idm,0]-.5)+.055*n1+.030*n2-.35*crack*jo; col=np.array([.150,.140,.152])*(.62+.62*r[idm,1])[...,None]; col=col*(1+.10*(r[idm,2]-.5)[...,None]*np.array([1.,0,-1.])); col=col*(1+.20*n1+.10*n2)[...,None]; col=col*(.30+.70*jo[...,None])*(1-.55*crack[...,None]); dirt=ss(.2,1.6,n3)[...,None]*.45; col=col*(1-dirt)+np.array([.055,.045,.042])*dirt
w('floor_a.png',srgb(np.clip(col,0,1))); gx=(np.roll(H,-1,1)-np.roll(H,1,1))*.5*9; gy=(np.roll(H,-1,0)-np.roll(H,1,0))*.5*9; N_=np.stack([-gx,gy,np.ones_like(H)],-1); N_/=np.linalg.norm(N_,axis=-1,keepdims=True); w('floor_n.png',N_*.5+.5); wet=ss(-.2,1.1,n3+.25*n1); ro=np.clip(.44-.20*wet+.10*n2*.5+.32*(1-jo),.10,.95); w('floor_r.png',np.stack([ro]*3,-1))
print('floor ok')
