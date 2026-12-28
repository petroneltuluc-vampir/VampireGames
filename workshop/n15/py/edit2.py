p=open('paint.py').read()
p=p.replace("k=rg.normal(0,1,(200,3)).astype(np.float32)[ID.astype(int)]; c*=1+k*np.array([.03,.028,.03],np.float32)","k=rg.normal(0,1,(200,2)).astype(np.float32)[ID.astype(int)]; c*=1+k[...,:1]*np.array([.045,.045,.045],np.float32)+k[...,1:]*np.array([.012,.0,-.03],np.float32)")
a=p.index("# light: more from above"); b=p.index("# soft steps")
p=p[:a]+'''# light: from the sky, more of it from above; and a key light from above, in front and a little from the side, with the shadows that the rock throws on itself
q=2; d=D.reshape(H//q,q,W//q,q).mean((1,3)); P=Q/q; Lx,Ly,Lz=(v/np.sqrt(.30**2+.74**2+.60**2) for v in(.30,.74,.60)); h=np.hypot(Lx,Ly); slope=Lz/h; pen=np.full_like(d,-9.)
for r in (.25,.4,.6,.9,1.3,1.8,2.5,3.4,4.6,6,8,10.5): z=np.roll(d,(-int(round(Ly/h*r*P)),-int(round(Lx/h*r*P))),(0,1)); pen=np.maximum(pen,(z-d)/r-slope)
lit=1-st(-.22,.22,gaussian_filter(pen,.6,mode='wrap')); lit=np.asarray(Image.fromarray(lit.astype(np.float32)).resize((W,H),Image.BICUBIC))
key=np.clip(NX*Lx+NY*Ly+NZ*Lz,0,1)*(.18+.82*lit); side=np.clip(NZ,0,1)
amb=np.clip(.5*sky+.5*up,0,1); e=np.clip(.62*amb*(.55+.45*side)+.62*key,0,1.1)**1.08
e*=1-.42*np.clip(groove,0,1)-.3*np.clip(crack,0,1)
'''+p[b:]
p=p.replace("e=np.where(True,.45*e+.55*steps(e,5),e)","e=.5*e+.5*steps(np.clip(e,0,1),5)")
p=p.replace("shade=lin(hexc('#5a3242'))*.62; k=np.clip(e,0,1)[...,None]; out=L*(k**1.05)*1.12+shade*(1-k)**1.6*.55","shade=lin(hexc('#5c3a44'))*.55; k=np.clip(e,0,1.05)[...,None]; out=L*k*1.10+shade*np.clip(1-k,0,1)**1.7*.6")
open('paint.py','w').write(p)
w=open('wall.py').read()
w=w.replace("wd=.05+.13*hard[near]","wd=.045+.12*hard[near]**2").replace("D+=gaussian_filter(off[idx].astype(f32),(Q*.06,Q*.02),mode='wrap')*.16-groove*(.18+.55*hard[near])","D+=gaussian_filter(off[idx].astype(f32),(Q*.10,Q*.03),mode='wrap')*.20-groove*(.10+.42*hard[near]**2)")
open('wall.py','w').write(w)
