from clay import *; import faces
clay([('v%d'%k,faces.vlad(k)) for k in range(3)]+[('n%d'%k,faces.nocta(k)) for k in range(3)],'../c1.png',W=300,spp=16)
