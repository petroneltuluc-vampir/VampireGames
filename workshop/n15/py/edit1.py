s=open('wall.py').read()
a=s.index('# ---- blocks: columns'); b=s.index('# rough surface, soft pits')
new='''# ---- the rock: tall rounded bodies that stand in front of each other, each with a domed top and an undercut foot
def cuts(total,lo,hi):
    while True:
        L=[]; s=0
        while s<total-lo*.6: w=rg.uniform(lo,hi); L.append(w); s+=w
        k=total/s
        if .86<k<1.16: return np.cumsum([0]+[l*k for l in L])
bodies=[]   # x, top, half width, height, depth, lean
def far(x,y,sc=1.):
    m=99
    for b in bodies: dx=(x-b[0]+LX*1.5)%LX-LX/2; dy=(y-b[1]+LY*1.5)%LY-LY/2; m=min(m,np.hypot(dx/b[2],dy/9.))
    return m
for n,(lo,hi,hl,hh_,dl,dh,need) in enumerate([(8.5,12,30,44,-2.6,-1.0,.95),(5.5,9,16,32,-1.2,1.0,.8),(3.6,6.2,8,20,.4,2.2,.72),(2.4,4,4,11,1.2,2.9,.62)]):
    tries=0; got=0
    while tries<260 and got<(5,9,10,8)[n]:
        tries+=1; x,y=rg.uniform(0,LX),rg.uniform(0,LY)
        if far(x,y)<need: continue
        bodies.append((x,y,rg.uniform(lo,hi),rg.uniform(hl,hh_),rg.uniform(dl,dh),rg.uniform(-.07,.07))); got+=1
D=np.full((H,W),-4.6,f32)+(tile_noise(8,6,31,2)-.5)*2; ID=np.zeros((H,W),np.int16)
for k,(bx,by,hw,hg,d,le) in enumerate(bodies):
    dy=(PY-by+LY*1.02)%LY-LY*1.02+0.; dy=np.where(dy<-LY+1.5,dy+LY,dy)      # 0 at the top, negative below it
    dx=(PX-bx-le*dy+LX*1.5)%LX-LX/2; m=(np.abs(dx)<hw+.2)&(dy>-hg-.2)&(dy<.6); x=np.abs(dx[m]); y=dy[m]
    rt=hw*.92; rb=min(hw*.5,3.2); up_=y>-hg/2; c=np.where(up_,rt,rb); qy=np.where(up_,y+rt,-hg+rb-y); qx=x-hw+c; s=np.where((qx>0)&(qy>0),np.hypot(np.maximum(qx,0),np.maximum(qy,0))-c,np.maximum(qx,qy)-c)
    A=min(4.6,hw*.62); R=hw*.62; t=np.clip(-s/R,0,1); z=d+A*.35-A*(1-np.sqrt(np.maximum(0,1-(1-t)**2.2)))
    z=np.where(s>0,-19,z).astype(f32); o=D[m]; n=z>o; o[n]=z[n]; D[m]=o; q=ID[m]; q[n]=k+1; ID[m]=q
# ---- layers inside the rock: they follow the noise a little, and every body has moved up or down a bit
mv=rg.normal(0,.9,len(bodies)+1).astype(f32)[ID]; sy=PY*.80+Y*.20+(tile_noise(5,4,9,2)-.5)*2.4+mv
lay=cuts(LY,.45,2.9); L=len(lay)-1; tone=rg.random(L); off=rg.normal(0,1,L); idx=np.clip(np.searchsorted(lay,sy%LY,side='right')-1,0,L-1)
hard=rg.random(L+1).astype(f32); near=np.where(np.abs(sy%LY-lay[idx])<np.abs(lay[idx+1]-sy%LY),idx,idx+1); gl=np.minimum(np.abs(sy%LY-lay[idx]),np.abs(lay[idx+1]-sy%LY)); keep=tile_noise(7,18,11,3)
wd=.05+.13*hard[near]; groove=np.exp(-(gl/wd)**2)*np.clip((keep-.62+.34*hard[near])*6,0,1)
D+=gaussian_filter(off[idx].astype(f32),(Q*.06,Q*.02),mode='wrap')*.16-groove*(.18+.55*hard[near])
'''
s=s[:a]+new+s[b:]
# cracks without gaps
s=s.replace("n=int(rg.uniform(14,46)); wd=rg.uniform(.05,.11)","n=int(rg.uniform(60,240)); wd=rg.uniform(.05,.10)").replace("a+=rg.normal(0,.16); x+=np.cos(a)*.22; y+=np.sin(a)*.22","a+=rg.normal(0,.10); x+=np.cos(a)*.045; y+=np.sin(a)*.045").replace("R=int(.5*Q)","R=int(.35*Q)").replace("range(26)","range(20)")
s=s.replace("print('blocks',len(blocks)","print('bodies',len(bodies)")
open('wall.py','w').write(s)
p=open('paint.py').read()
p=p.replace("run=np.zeros_like(cre); a=cre.copy(); step=max(1,int(Q*.25))\nfor i in range(34): a=np.roll(a,-step,0)*.925; run=np.maximum(run,a)          # row 0 is the foot: down = towards smaller rows",
"run=np.zeros_like(cre); a=np.zeros(W,np.float32); k=.5**(1/(3.2*Q))\nfor y in range(2*H-1,-1,-1): a=np.maximum(a*k,cre[y%H]); run[y%H]=a          # row 0 is the foot: down = towards smaller rows")
p=p.replace("('#c98a58','#dba873','#e8c08d','#f1d6a9')","('#bd8757','#cfa374','#dcb68a','#e9cda3')").replace("np.array([.035,.045,.06],np.float32)","np.array([.03,.028,.03],np.float32)")
open('paint.py','w').write(p)
