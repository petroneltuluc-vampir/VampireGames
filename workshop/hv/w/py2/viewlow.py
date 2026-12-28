# looks at light copies: viewlow.py who.. [far] [face] ; -> tmp/vl.png
import sys; sys.path.insert(0,'.')
from fig import *
import texp
from PIL import Image
who=[a for a in sys.argv[1:] if a not in('far','face','back','tex')]; ims=[]
for w in who:
    texp.make(w); reset(64,64,4); z=np.load(OUT+w+'.low.npz'); g=G('t'); t=g.n('ShaderNodeTexImage',Vector=g.n('ShaderNodeUVMap',{'uv_map':'uv'}).outputs[0]); t.image=bpy.data.images.load(os.path.abspath(OUT+w+'-c.png')); t.image.alpha_mode='CHANNEL_PACKED'; e=g.n('ShaderNodeEmission',Color=t.outputs[0],Strength=.75); m=g.out(g.n('ShaderNodeAddShader',i0=e.outputs[0],i1=g.pbr(base=t.outputs[0],rough=g.add(.75,g.mul(t.outputs[1],-.5)),metal=g.mul(t.outputs[1],.6))).outputs[0]); F=z['F1'] if 'far' in sys.argv else z['F']; U=z['U']; U=np.stack([U[:,0],U[:,1]],1); o_=mesh('low',z['P']*10,F,m,uv=U[F.ravel()]); o_.data.normals_split_custom_set_from_vertices(B(z['N']).tolist())
    vs=[('front',0),('front',180),('front',50)] if 'face' not in sys.argv else [('face',0),('face',40),('bust',150)]
    for i,(v,y) in enumerate(vs):
        fl=TMP+'vl%s-%d.png'%(os.environ.get('VT',''),i); full=v=='front'; shoot(fl,v,y,460,650 if full else 540,8,k=.6); im=Image.open(fl).convert('RGBA'); b=Image.new('RGBA',im.size,(46,48,58,255)); b.alpha_composite(im); ims.append(b.convert('RGB'))
if 'tex' in sys.argv: ims.append(Image.open(OUT+who[0]+'-c.png').convert('RGB').resize((ims[0].height,)*2))
H=max(i.height for i in ims); o=Image.new('RGB',(sum(i.width for i in ims),H)); x=0
for i in ims: o.paste(i,(x,0)); x+=i.width
o.save(TMP+'vl%s.png'%os.environ.get('VT',''))
