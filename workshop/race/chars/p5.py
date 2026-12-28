t=open('chars2.cpp').read()
def R(a,b):
    global t; assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
R("if(C->L.horn.x<.1f){ if(m==BROW) return V(.012f,.008f,.012f); V h=toHead(p); if(m==SKIN){","if(C->L.horn.x<.1f){ bool ram=C->L.skin.x<.3f; if(ram&&m==BROW) return V(.012f,.008f,.012f); V h=toHead(p); if(ram&&m==SKIN){")
R("ramHorns(A,q-V(.10f,.06f,-.06f),.90f);","ramHorns(A,(q-V(.12f,.06f,-.04f))*(1/1.24f),.95f);")
R("RGB(222,196,160)","RGB(48,38,46)")
L=t.split('\n')
for i,l in enumerate(L):
    if '{{"capra"' in l: assert ',.96f,-.88f}' in l; L[i]=l.replace(',.96f,-.88f}',',.88f,-.82f}')
open('chars2.cpp','w').write('\n'.join(L))
