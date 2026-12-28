# portrait of a figure for the story cards: face.py who out.png size samples hairdensity [yaw] [sister] ; transparent background, layers for the comic version beside it
import sys,importlib; sys.path.insert(0,'.')
from fig import *
from passes import render2
who,OUTF,SZ,SP,HQ=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); yaw=float(sys.argv[6]) if len(sys.argv)>6 else 16.; sis=sys.argv[7] if len(sys.argv)>7 else None; T0=time.time(); mod=importlib.import_module('figs_'+who)
reset(SZ,SZ,SP); 
_b=Fig.__init__
f=mod.build(); 
if sis: f.sis=sis
pre=(sis or who)+'_f'; f.gaze=(math.sin(math.radians(yaw))*26.,16.6+.3,math.cos(math.radians(yaw))*26.); f.sculpt(mod.PROG if hasattr(mod,'PROG') else who,float(os.environ.get('CELL','.032')),pre); mod.mats_(f)
if hasattr(mod,'sheets'): mod.sheets(f)
P={}; exec('P='+(os.environ.get('POSE') or '{}')); f.pose(P); f.cloth(1); f.parts(pre); mod.head(f,HQ); print('scene %.1f'%(time.time()-T0),flush=True)
e=np.asarray(f.b.h.center('joint-l-eye') if 0 else (0,16.7,1.2) if f.b.J['Neck'][1]>15. else (0,16.05,.5),float); H=float(os.environ.get('H','4.7')); c=np.array([0,e[1]+float(os.environ.get('UP','-.28')),e[2]-1.1])
s=bpy.context.scene; keep=set(bpy.data.objects); ar=lambda p,size,power,color=(1,1,1),**q: area(c+np.asarray(p,float),c,size,power,color,**q); sg=1.
rc=eval(os.environ.get('RIM','(1.,.22,.12)')); lc=eval(os.environ.get('RIM2','(.25,.50,1.)'))
ar((-5.6,4.6,5.2),2.2,900,(1.,.93,.85)); ar((6.2,.3,6.),6.,75,(.50,.62,1.)); ar((-5.2,2.0,-4.8),1.8,1300,lc,size_y=5.); ar((5.4,1.8,-4.6),1.8,1750,rc,size_y=5.); ar((.6,7.2,-2.4),2.6,330,(.85,.9,1.)); ar((.8,-6.,5.),5.,60,(1.,.62,.5)); ar((-1.7,1.9,10.),.8,50,vis_diffuse=False); world(k=1.4)
camera(c,H,dist=26.); new=[o for o in bpy.data.objects if o not in keep]; piv=bpy.data.objects.new('piv',None); bpy.context.collection.objects.link(piv)
for o in new: o.parent=piv
piv.rotation_euler=(0,0,math.radians(yaw)); bpy.context.view_layer.update(); render2(OUTF); import resource; print('done %.1f, memory %.1f GB'%(time.time()-T0,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6))
