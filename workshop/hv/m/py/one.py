# a picture of a vehicle:  one.py name out.png width samples [view]
import sys,os; sys.path.insert(0,'.')
from vscene import *
import importlib, vmats
who,OUT,W,SPP=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); view=sys.argv[5] if len(sys.argv)>5 else 'main'
start(W,SPP,ar=1.42)
mod=importlib.import_module('v_'+who); C=mod.build(view)
if view[0]=='c': qq=[float(x) for x in view[1:].split(',')]
V=dict(dict(main=dict(),back=dict(az=180-28,el=20,target=(0,.25,-.2),dist=11,fov=24),side=dict(az=90,el=6,fov=27),left=dict(az=-90,el=6,fov=27),top=dict(az=0.01,el=89,fov=30),front=dict(az=0,el=8,fov=20),nose=dict(az=40,el=14,fov=11,target=(.1,.05,1.6)),jet=dict(az=60,el=20,fov=11,target=(.7,.1,-.8)),rear=dict(az=155,el=22,fov=13,target=(.2,.2,-1.2)),mid=dict(az=55,el=28,fov=10,target=(0,.35,.4))),**getattr(mod,'VIEWS',{}))
q=dict(getattr(mod,'CAM',{})); q.update(V.get(view,{})) if view!='main' else None; q.update(dict(zip(('az','el','dist','roll','fov'),qq))) if view[0]=='c' and view!='card' else None; cam(**q)
if view in('main','back') or view[0]=='c': fit(**getattr(mod,'FIT',{}))
render(OUT,bloom=C.get('bloom',.5) if isinstance(C,dict) else .5)
if '-bg' in sys.argv:
    from PIL import Image
    a=Image.open(OUT).convert('RGBA'); b=Image.new('RGBA',a.size,(46,40,96,255)); b.alpha_composite(a); b.convert('RGB').save(OUT)
