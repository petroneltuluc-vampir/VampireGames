import sys; sys.path.insert(0,'.')
from fit import *; from lib import *; import faces
sex=sys.argv[1]; which=sys.argv[2]; out=sys.argv[3]; b=Full(getattr(faces,which)(int(sys.argv[4]) if len(sys.argv)>4 else 0),sex)
print('scale',round(b.k,3),'head',b.V[b.used][:,1].max().round(2),'hand roll',round(b.roll,2)); L=b.V[b.used]; print('box',L.min(0).round(2),L.max(0).round(2))
for n in ('L_UpperArm','L_Forearm','L_Hand','L_Thigh','Neck','Head'): print(n,b.J[n].round(2))
id='me' if sex=='m' else 'vampF'; P=PP.J['people'][id]; V=PP.get('<i2',P['pos']).reshape(-1,3)/1500.; F=PP.get('<u2',P['i0']).reshape(-1,3).astype(int)
reset(1500,900,24); g=G('a'); A=g.out(g.pbr(base=(.55,.35,.28),rough=.5)); g=G('b'); B_=g.out(g.pbr(base=(.25,.4,.6),rough=.5)); 
mesh('mine',b.V+np.array([-7.2,0,0]),b.F,A,sub=1); mesh('old',V+np.array([7.2,0,0]),F,B_); mesh('mine2',b.V,b.F,A,sub=1); g=G('c'); g.out(g.n('ShaderNodeMixShader',i0=.5,i1=g.n('ShaderNodeBsdfTransparent').outputs[0],i2=g.pbr(base=(.1,.3,.9),rough=.5)).outputs[0]); mesh('old2',V,F,g.mat)
area([-6,18,16],[0,9,0],8,6000); area([12,10,14],[0,9,0],8,2500,(.8,.9,1)); world(k=6.); camera([0,9.2,0],19.5,60.); render(out)
