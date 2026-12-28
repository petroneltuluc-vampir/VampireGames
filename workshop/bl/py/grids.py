import sys; sys.path.insert(0,'.')
import faces; from body import *
K=dict(vlad=2,nocta=1,volt=1,nyx=1,brute=0,amazon=0,giant=0,capra=1)
for n in sys.argv[1:]:
    b=faces.capra_body(K[n]) if n=='capra' else Body(getattr(faces,n)(K[n])); b.grid(); b.save('../cc/%s.grid'%n); print(n,b.eyes['l'],b.shoulder)
    for k,v in marks(b).items():
        if k in('lips','ear','nose','top') or k.startswith('neck') or k.startswith('sh'): print('  ',k,v)
