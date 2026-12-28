import sys; sys.path.insert(0,'.')
import faces; from body import *
for a in sys.argv[1:]:
    n,k=a.split(':'); b=faces.star_body(n,int(k)); b.grid(); b.save('../cc/%s.grid'%n); print(n,'eye',b.eyes['l'][0].round(3),round(b.eyes['l'][1],3),'shoulder',b.shoulder.round(2))
    for k,v in marks(b).items():
        if k!='prof': print('  ',k,v)
    print('   prof',' '.join('%.2f:%.2f'%(y,z) for y,z in marks(b)['prof']))
    for y in np.arange(6.0,9.5,.25):
        c2=np.array([[x,y,.2] for x in np.arange(0,2.4,.02)]); j=np.where(b.d(c2)<0)[0]; c=np.array([[0,y,z] for z in np.arange(-1.8,2.0,.02)]); i=np.where(b.d(c)<0)[0]; print('   y%.2f half width %.2f back %.2f'%(y,c2[j[-1]][0] if len(j) else 0,c[i[0]][2] if len(i) else 0))
