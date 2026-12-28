t=open('chars2.cpp').read()
def R(a,b):
    global t; assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
R("bool ram=C->L.skin.x<.3f;","bool ram=C->L.skin.y<.01f;")
R('{{"capra",{RGB(214,170,196),RGB(150,80,130),RGB(196,84,130),RGB(150,10,60)','{{"capra",{RGB(112,56,108),RGB(58,20,66),RGB(92,26,84),RGB(176,12,48)')
open('chars2.cpp','w').write(t)
t=open('chars2.cpp').read(); L=t.split('\n')
for i,l in enumerate(L):
    if '{{"capra"' in l: assert 'RGB(70,24,84)' in l; L[i]=l.replace('RGB(70,24,84)','RGB(92,10,28)')
open('chars2.cpp','w').write('\n'.join(L))
