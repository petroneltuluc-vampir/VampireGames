from vscene import *
CAM=dict(az=52,el=33,dist=5.4,fov=30,target=(0,.0,.2),roll=-20)
def mats(): return vmats.standard(paint=vmats.surfart,gem=lambda:vmats.crystal(k=1.1),trim=lambda:vmats.paint('trim',wear=0.,chips=0.,flake=.1,rough=.25,metalfl=.05,dirt=.3),glow=lambda:vmats.glow('glow',3.2,.12))
def plight(p,e,col,r=.05): l=bpy.data.lights.new('p','POINT'); l.energy=e; l.color=col; l.shadow_soft_size=r; o=bpy.data.objects.new('p',l); bpy.context.collection.objects.link(o); o.location=B(p); return o
RAY=((.55,.0,.32),(1.,.05,.62),(1.,.35,.86),(1.,.88,1.))
def build(view='main'):
    parts('surf',M=mats()); az={'back':150,'rear':155,'left':-90,'jet':60}.get(view,float(view[1:].split(',')[0]) if view[0]=='c' else CAM['az']); el=CAM['el']; env(refl=.8); lights(az=az)
    for sd in(1,-1): flame('jet%d'%sd,[(sd*.205,-.170,-1.50),(sd*.205,-.175,-1.75),(sd*.205,-.18,-2.0),(sd*.205,-.185,-2.32)],[.060,.075,.055,.03],az,el,cols=RAY,seed=4+sd,sheets=3,k=5.,rough=.45); plight((sd*.205,-.17,-1.62),6,(1.,.10,.70))
    plight((0,.34,2.02),5,(1.,.12,.72)); return dict(bloom=.6)
VIEWS=dict(nose=dict(az=42,el=30,fov=10,target=(0,.18,1.62)),jet=dict(az=140,el=14,fov=13,target=(.1,-.1,-1.4)),mid=dict(az=60,el=50,fov=13,target=(0,.05,.3)))
def extra_low(HI,GR): # the artwork takes the colour of the racer
    from PIL import Image
    a=np.asarray(Image.open(OUTD+'art-surf-m.png').convert('RGB')).astype(np.float32)/255; H,W=a.shape[:2]
    for o in HI[GR[0]]:
        if o.name.startswith('hi') and o.name.split('_')[1].startswith('paint'):
            me=o.data; n=len(me.vertices); q=np.empty(n*3,np.float32); me.vertices.foreach_get('co',q); q=q.reshape(-1,3); i=np.clip(((q[:,0]+.60)/1.20*W).astype(int),0,W-1); j=np.clip(((2.46+q[:,1])/4.56*H).astype(int),0,H-1); at=me.attributes['Msk']; at.data.foreach_set('vector' if at.data_type=='FLOAT_VECTOR' else 'color',(a[j,i] if at.data_type=='FLOAT_VECTOR' else np.concatenate([a[j,i],np.ones((n,1),np.float32)],1)).astype(np.float32).ravel())
LOW=dict(tris=2600,sym=False,groups=['0'],hard=40,close=.012)
