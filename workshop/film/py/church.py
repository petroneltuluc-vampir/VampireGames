# the nave for the film: the church of the game, ten times as large (1 unit = 10 cm), with better floor, carpet, candles, light
import sys,os,math,numpy as np; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; sys.path.insert(1,S+'bl/py')
import bpy; from lib import G,mesh,area,world,look_at,B
T=S+'film/tex/'
def tex(g,f,uv,color=True,ext='REPEAT',ip='Linear'): n=g.n('ShaderNodeTexImage',{'interpolation':ip,'extension':ext},Vector=uv); n.image=bpy.data.images.load(T+f,check_existing=True); n.image.colorspace_settings.name='sRGB' if color else 'Non-Color'; return n.outputs[0]
def nmap(g,c,k=1.): return g.n('ShaderNodeNormalMap',{'space':'TANGENT','uv_map':'uv'},Strength=k,Color=c).outputs[0]
def uvn(g,k=1.): u=g.n('ShaderNodeUVMap',{'uv_map':'uv'}).outputs[0]; return u if k==1. else g.vscale(u,k)
def materials():
    M={}
    for n,tint,ro in(('stone',(.62,.58,.66),.82),('stoneD',(.6,.56,.64),.85),('wood',(1.,.8,.8),.6)):
        g=G('c_'+n); u=uvn(g); c=g.mix(1.,tex(g,n+'_a.png',u),g.mix(1.,g.attr('Col'),tint,'MULTIPLY'),'MULTIPLY'); p=g.pos(); q=g.noise(p,.09,5.,.6); c=g.mix(g.mul(g.ss(.45,.75,q),.55),c,g.mix(1.,c,(.35,.33,.38),'MULTIPLY')); ao=g.attr('ao','Fac'); c=g.mix(1.,c,g.mix(ao,(.45,.42,.48),(1,1,1)),'MULTIPLY'); M[n]=g.out(g.pbr(base=c,rough=ro,spec=.35,normal=nmap(g,tex(g,n+'_n.png',u,False),1.1)))
    g=G('c_rust'); c=g.attr('Col'); M['rust']=g.out(g.pbr(base=c,metal=.75,rough=.45,normal=g.bump(g.noise(None,3.,4.,.6),.3,.05)))
    g=G('c_white'); p=g.pos(); M['white']=g.out(g.pbr(base=g.attr('Col'),rough=.45,sss=.5,radius=(1.,.5,.2),sssscale=.5,spec=.4))
    g=G('c_canvas'); M['canvas']=g.out(g.pbr(base=g.mix(g.noise(None,2.,4.,.6),(.10,.004,.008),(.20,.010,.018)),rough=.9,sheen=.6,sheentint=(1.,.3,.3),normal=g.bump(g.noise(None,14.,3.,.6),.3,.05)))
    for n,k in(('stained',5.),('altar',9.)):
        g=G('c_'+n); u=uvn(g); c=tex(g,n+'_a.png',u); li=tex(g,n+'_x.png',u,False); e=g.mix(1.,c,c,'MULTIPLY'); em=g.n('ShaderNodeEmission',Color=g.mix(.35,c,e),Strength=g.mul(li,k)).outputs[0]; pb=g.pbr(base=(.03,.03,.035),rough=.4,metal=.6); M[n]=g.out(g.n('ShaderNodeAddShader',i0=em,i1=pb).outputs[0]); M[n]['k']=k
    g=G('c_floor'); p=g.pos(); xy=g.n('ShaderNodeCombineXYZ',X=g.mul(g.n('ShaderNodeSeparateXYZ',Vector=p).outputs[0],1/64.),Y=g.mul(g.n('ShaderNodeSeparateXYZ',Vector=p).outputs[1],1/64.)).outputs[0]
    n=g.n('ShaderNodeNormalMap',{'space':'OBJECT'},Strength=1.); c=tex(g,'floor_a.png',xy); q=g.noise(p,.035,4.,.55); c=g.mix(g.mul(g.ss(.42,.7,q),.5),c,g.mix(1.,c,(.45,.42,.45),'MULTIPLY')); ro=g.n('ShaderNodeSeparateColor',Color=tex(g,'floor_r.png',xy,False)).outputs[0]; nn=tex(g,'floor_n.png',xy,False); g.put(n.inputs['Color'],nn); M['floor']=g.out(g.pbr(base=c,rough=g.add(ro,-.06),spec=.55,coat=.25,coatrough=.12,normal=n.outputs[0]))
    g=G('c_carpet'); u=uvn(g); s=g.n('ShaderNodeSeparateXYZ',Vector=u).outputs; a=g.m('ABSOLUTE',s[0]); y=s[1]
    line=lambda x0,w:g.mul(g.ss(x0-w,x0-w+.012,a),g.ss(x0+w,x0+w-.012,a)); fr=g.m('ABSOLUTE',g.m('SINE',g.mul(y,3.1416*.62))); zig=g.ss(.030,.012,g.m('ABSOLUTE',g.add(a,g.mul(g.add(fr,-.5),-.045)))) ; b1=line(.955,.010); b2=line(.800,.008); orn=g.mul(g.mul(g.ss(.82,.83,a),g.ss(.935,.925,a)),g.ss(.30,.18,g.m('ABSOLUTE',g.add(g.m('SINE',g.mul(y,3.1416*1.24)),g.m('SINE',g.mul(a,47.)))))); k=g.m('MAXIMUM',g.m('MAXIMUM',b1,b2),orn)
    cu=g.m('COSINE',g.mul(s[0],6.2832*2.5)); cv=g.m('COSINE',g.mul(y,6.2832/3.3)); an=g.m('ABSOLUTE',g.add(cu,cv)); net=g.mul(g.ss(.22,.12,an),g.ss(.79,.77,a)); wo=g.noise(None,.22,4.,.6); base=g.mix(net,g.mix(wo,(.105,.004,.007),(.19,.008,.013)),(.055,.002,.004)); c=g.mix(g.mul(k,.9),base,(.42,.23,.055)); w2=g.noise(None,9.,2.,.5); M['carpet']=g.out(g.pbr(base=c,rough=.92,sheen=.7,sheenrough=.35,sheentint=(1.,.35,.3),spec=.15,normal=g.bump(g.add(w2,g.mul(wo,.8)),.5,.08)))
    g=G('c_iron'); n=g.noise(None,5.,5.,.65); M['iron']=g.out(g.pbr(base=g.mix(n,(.035,.032,.036),(.085,.070,.062)),metal=.85,rough=g.add(.32,g.mul(n,.35)),normal=g.bump(g.noise(None,8.,4.,.6),.35,.03)))
    g=G('c_gold'); n=g.noise(None,4.,5.,.65); M['gold']=g.out(g.pbr(base=g.mix(n,(.80,.46,.13),(.42,.22,.07)),metal=1.,rough=g.add(.22,g.mul(n,.25)),normal=g.bump(g.noise(None,9.,4.,.6),.3,.03)))
    g=G('c_wax'); z=g.attr('h','Fac'); M['wax']=g.out(g.pbr(base=(.78,.62,.44),rough=.38,sss=.8,radius=(1.,.45,.16),sssscale=.45,spec=.45,emit=g.mix(g.ss(.55,1.,z),(.30,.05,.01),(1.,.38,.09)),emits=g.mul(g.ss(.35,1.,z),.9),normal=g.bump(g.noise(None,4.,3.,.5),.25,.05)))
    g=G('c_flame'); z=g.attr('h','Fac'); f=g.ramp(z,[(0,(.05,.12,.9)),(.14,(.9,.28,.05)),(.45,(1.,.62,.18)),(1,(1.,.40,.07))]); st=g.ramp(z,[(0,.05),(.15,.35),(.5,1.),(1,.55)]); M['flame']=g.out(g.n('ShaderNodeEmission',Color=f,Strength=g.mul(st,38.)).outputs[0])
    return M
def nave(M):
    z=np.load(S+'ct/prop/churchin.npz'); P=z['nP']*10; P[:,1]-=1.65; L=['rust','white','stone','stoneD','wood','concrete','dirt','slate','canvas','bark','grass','wall0','wall3','cobble','roof','stained','neon0','posters','wall5','wall1','wall2','shutter','altar']; I=z['nI'].reshape(-1,3); lay=z['nS'][I[:,0],0]; col=z['nC'][:,:3]; out={}
    for l in np.unique(lay):
        n=L[l]; F=I[lay==l]
        if n=='cobble': continue
        c=col[F[:,0]]; m=P[F].mean(1)
        if n=='canvas': F=F[~((np.abs(m[:,0])<16)&(m[:,1]<1.))] # the old carpet goes
        if n=='white': F=F[(c.max(1)<.95)] if False else F
        u,inv=np.unique(F,return_inverse=True); Fq=inv.reshape(-1,3); uv=z['nU'][u][Fq.ravel()]
        o=mesh('ch_'+n,P[u],Fq,M[n],smooth=False,attrs={'Col':col[u],'ao':z['nA'][u]},uv=uv); o.data.normals_split_custom_set_from_vertices(B(z['nN'][u]).astype(np.float32)); o.data.update(); out[n]=o
    # floor, carpet
    q=[(-92,0,170),(92,0,170),(92,0,-201),(-92,0,-201)]; out['floor']=mesh('floor',np.array(q,float),np.array([[0,1,2,3]]),M['floor'],smooth=False)
    rng=np.random.RandomState(2); nz_,nx=520,41; zz=np.linspace(165,-146,nz_); xx=np.linspace(-1,1,nx); X,Zz=np.meshgrid(xx,zz); wv=.10*np.sin(Zz*.21)+.05*np.sin(Zz*.53+X*2.1)+.05*np.sin(X*5+Zz*.12); y=.16+.10*np.clip(wv,0,1)*(1-.3*np.abs(X))+.05*(np.abs(X)>.97); wd=13.2+.10*np.sin(Zz*.09); V=np.stack([X*wd,y,Zz],-1).reshape(-1,3); i=np.arange(nz_*nx).reshape(nz_,nx); F=np.stack([i[1:,:-1],i[1:,1:],i[:-1,1:],i[:-1,:-1]],-1).reshape(-1,4); uv=np.stack([X,-Zz/13.2],-1).reshape(-1,2); out['carpet']=mesh('carpet',V,F,M['carpet'],uv=uv[F.ravel()])
    return out
def lathe(pr,n=20,c=(0,0,0)):
    pr=np.array(pr,float); a=np.linspace(0,2*np.pi,n,endpoint=False); V=np.stack([pr[:,0][:,None]*np.sin(a),np.repeat(pr[:,1][:,None],n,1),pr[:,0][:,None]*np.cos(a)],-1).reshape(-1,3)+np.array(c); i=np.arange(len(pr)*n).reshape(len(pr),n); F=np.stack([i[:-1],np.roll(i,-1,1)[:-1],np.roll(i,-1,1)[1:],i[1:]],-1).reshape(-1,4); return V,F
def tube(P,r,n=8):
    P=np.array(P,float); T_=np.gradient(P,axis=0); T_/=np.linalg.norm(T_,axis=1,keepdims=True); up=np.array([0,0,1.]) if abs(T_[:,2]).max()<.9 else np.array([1.,0,0]); a=np.cross(T_,up); a/=np.linalg.norm(a,axis=1,keepdims=True); b=np.cross(T_,a); q=np.linspace(0,2*np.pi,n,endpoint=False); r=np.broadcast_to(np.asarray(r,float),(len(P),)); V=(P[:,None]+(a[:,None]*np.cos(q)[None,:,None]+b[:,None]*np.sin(q)[None,:,None])*r[:,None,None]).reshape(-1,3); i=np.arange(len(P)*n).reshape(len(P),n); F=np.stack([i[:-1],i[1:],np.roll(i,-1,1)[1:],np.roll(i,-1,1)[:-1]],-1).reshape(-1,4); return V,F
class Heap: # many small shapes in one object
    def __init__(s): s.d={}
    def add(s,m,VF,h=None):
        V,F=VF; L=s.d.setdefault(m,[[],[],[],0]); L[0].append(V); L[1].append(F+L[3]); L[2].append(np.zeros(len(V)) if h is None else h); L[3]+=len(V)
    def out(s,M): return [mesh('hp_'+m,np.concatenate(L[0]),np.concatenate(L[1]),M[m],attrs={'h':np.concatenate(L[2])}) for m,L in s.d.items()]
def candle(H,flames,x,y,z,r,h,rng,drip=True):
    "wax with a soft hollow top and runs; a flame above"
    n=18; a=np.linspace(0,2*np.pi,n,endpoint=False); k=[0,.02,.3,.6,.85,.96,1.,.985,.95]; rr=[1.12,1.02,1.0,.98,.97,.98,.93,.70,.12]; ph=rng.uniform(0,6.28,4); V=[]; hh=[]
    for t,q in zip(k,rr): w=1+(.07*np.cos(3*a+ph[0])+.05*np.cos(5*a+ph[1])+.04*np.cos(8*a+ph[2]))*(drip)*(.5+.5*t); V.append(np.stack([x+r*q*w*np.sin(a),y+h*t+(.10*r*np.cos(2*a+ph[3]) if t>.9 and q>.5 else 0*a),z+r*q*w*np.cos(a)],-1)); hh.append(np.full(n,max(0,1-(1-t)*h/(5.5*r))))
    i=np.arange(len(k)*n).reshape(len(k),n); F=np.stack([i[:-1],np.roll(i,-1,1)[:-1],np.roll(i,-1,1)[1:],i[1:]],-1).reshape(-1,4); H.add('wax',(np.concatenate(V),F),np.concatenate(hh)); H.add('iron',tube([(x,y+h*.95,z),(x+.02,y+h+.16,z),(x+.05,y+h+.26,z)],.028,5)); flames.append((x+.02,y+h+.20,z,rng.uniform(.8,1.15)))
def stand(H,fl,L,x,z,rng,tall=16.,arms=3): # an iron candle stand
    b=[(2.6,0),(2.7,.25),(2.2,.55),(.7,1.1),(.42,1.8),(.55,2.2),(.34,2.7),(.30,tall*.45),(.62,tall*.47),(.62,tall*.49),(.30,tall*.51),(.26,tall-1.6),(.55,tall-1.2),(.40,tall-.8),(1.15,tall-.1),(1.25,tall),(1.05,tall+.02),(0,tall-.05)]; H.add('iron',lathe(b,18,(x,0,z))); candle(H,fl,x,tall,z,.50,rng.uniform(2.6,3.8),rng); a0=rng.uniform(0,6.28)
    for i in range(arms):
        a=a0+i*2*np.pi/arms; d=np.array([math.sin(a),0,math.cos(a)]); R=3.0; y0=tall-4.6; t=np.linspace(0,1,16)[:,None]; P=np.array([x,y0,z])+d*R*(np.sin(t*np.pi/2)**.8)+np.array([0,1.,0])*(-1.5*np.sin(t*np.pi)+2.7*t**2.2); H.add('iron',tube(P,.17,7)); e=P[-1]; H.add('iron',lathe([(.14,-.3),(.32,-.1),(.85,.05),(.95,.18),(.8,.16),(0,.12)],14,e)); candle(H,fl,e[0],e[1]+.12,e[2],.38,rng.uniform(1.8,3.2),rng)
    L.append((x,tall+3.6,z,1.))
def floorcandles(H,fl,L,x,z,n,rng,R=4.):
    P=[]
    for i in range(n):
        for _ in range(30):
            q=np.array([x+rng.uniform(-R,R),z+rng.uniform(-R,R)*.8]); 
            if all(np.hypot(*(q-p))>1.35 for p in P): break
        P.append(q); h=rng.uniform(1.2,5.2); r=rng.uniform(.42,.72); H.add('wax',lathe([(r*2.3,0),(r*1.9,.10),(r*1.2,.22),(r*1.0,.3)],16,(q[0],.0,q[1])),np.zeros(64)); candle(H,fl,q[0],.05,q[1],r,h,rng)
    L.append((x,4.6,z,.75))
def candles(M):
    rng=np.random.RandomState(12); H=Heap(); fl=[]; L=[]
    for z in(56,30,4,-22,-48,-74,-100,-126):
        for s in(-1,1): stand(H,fl,L,s*20.5+rng.uniform(-.5,.5),z+rng.uniform(-1.,1.)+(1.5 if s>0 else 0),rng)
    for x,z,n in((-38,44,7),(39,20,7),(-39,-14,6),(38,-36,8),(-38,-58,7),(39,-86,7),(-38,-108,7),(38,-132,7),(-26,-140,8),(27,-142,8)): floorcandles(H,fl,L,x,z,n,rng)
    for x,h in((-15.5,4.2),(-13.,3.),(-10.2,3.6),(15.5,4.),(12.8,2.6),(10.4,3.4)): candle(H,fl,x,14.35,-173+rng.uniform(-3,3),.55,h,rng)
    L.append((0,21.,-168,2.2)); obs=H.out(M); a=np.linspace(0,2*np.pi,12,endpoint=False); pr=[(.02,0),(.115,.10),(.155,.26),(.135,.48),(.075,.78),(.028,1.02),(.0,1.16)]; V,F=lathe(pr,12); me=mesh('flame0',V,F,M['flame'],attrs={'h':V[:,1]/1.16}); fo=[]
    for i,(x,y,z,k) in enumerate(fl): o=me if i==0 else bpy.data.objects.new('flame%d'%i,me.data); 
    for i,(x,y,z,k) in enumerate(fl):
        o=me if i==0 else bpy.data.objects['flame%d'%i]
        if i: bpy.context.collection.objects.link(o)
        o.location=(x,-z,y); o.scale=(k*1.5,k*1.5,k*1.5); o.visible_shadow=False; o.visible_diffuse=False; fo.append(o)
    # light of each group: one soft lamp
    lo=[]
    for i,(x,y,z,k) in enumerate(L):
        l=bpy.data.lights.new('cl%d'%i,'POINT'); l.energy=0; l.color=(1.,.50,.16); l.shadow_soft_size=1.6; o=bpy.data.objects.new('cl%d'%i,l); bpy.context.collection.objects.link(o); o.location=(x,-z,y); o.visible_camera=False; o.visible_glossy=False; lo.append((o,k,(x,y,z)))
    return obs,fo,fl,lo
def moon():
    "red light through the big window, blue light through the windows on the right"
    a=area((0,62,-190),(0,18,30),58,1.,(1.,.13,.07),size_y=72); a.data.spread=math.radians(130); a.visible_glossy=False; o=[('red',a,1.)]; BZ=46.667
    for i in range(6):
        z=-200+BZ*(i+.5); b=area((86,56,z),(6,2,z+16),20,1.,(.30,.42,1.),size_y=44); b.data.spread=math.radians(70); b.visible_glossy=False; o.append(('blue%d'%i,b,1.))
        b=area((-86,56,z),(-6,2,z+16),20,1.,(.42,.34,1.),size_y=44); b.data.spread=math.radians(70); b.visible_glossy=False; o.append(('vio%d'%i,b,.45))
    return o
if __name__=='__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True); M=materials(); n=nave(M); obs,fo,fl,lo=candles(M); mo=moon(); print('flames',len(fl),'lamps',len(lo)); bpy.ops.wm.save_as_mainfile(filepath=S+'film/d/church.blend',compress=False)
