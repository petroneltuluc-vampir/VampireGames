# The free MakeHuman base mesh (CC0) and its shape targets, as plain numbers
import numpy as np, gzip, json, os
D='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/bl/dl/mpfb2/src/mpfb/data/'
_c={}
def _obj():
    if 'o' in _c: return _c['o']
    v=[];vt=[];f=[];ft=[];g=[];cur=''
    for l in open(D+'3dobjs/base.obj'):
        if l.startswith('v '): v.append([float(x) for x in l.split()[1:4]])
        elif l.startswith('vt '): vt.append([float(x) for x in l.split()[1:3]])
        elif l.startswith('g '): cur=l.split()[1]
        elif l.startswith('f '):
            p=[x.split('/') for x in l.split()[1:]]; f.append([int(x[0])-1 for x in p]); ft.append([int(x[1])-1 for x in p]); g.append(cur)
    _c['o']=(np.array(v),np.array(vt),np.array(f),np.array(ft),np.array(g)); return _c['o']
def _t(name):
    if name in _c: return _c[name]
    i=[];d=[]
    with gzip.open(D+'targets/'+name+'.target.gz','rt') as fh:
        for l in fh:
            p=l.split()
            if len(p)==4 and not l.startswith('#'): i.append(int(p[0])); d.append([float(x) for x in p[1:]])
    _c[name]=(np.array(i,int),np.array(d).reshape(-1,3)); return _c[name]
def faces_of(layer):
    return np.array(sorted(int(k) for k in json.load(gzip.open(D+'uv_layers/'+layer+'.json.gz'))))
class Human:
    def __init__(s,sex='male',race={'caucasian':1.},muscle=.5,weight=.5,age='young',old=0.):
        V,s.VT,s.F,s.FT,s.G=_obj(); s.V=V.copy()
        for r,w in race.items():
            s.t(f'macrodetails/{r}-{sex}-{age}',w*(1-old))
            if old: s.t(f'macrodetails/{r}-{sex}-old',w*old)
        mu={'minmuscle':max(0,1-2*muscle),'averagemuscle':1-abs(2*muscle-1),'maxmuscle':max(0,2*muscle-1)}; we={'minweight':max(0,1-2*weight),'averageweight':1-abs(2*weight-1),'maxweight':max(0,2*weight-1)}
        for a,x in mu.items():
            for b,y in we.items():
                if x*y>0:
                    s.t(f'macrodetails/universal-{sex}-{age}-{a}-{b}',x*y*(1-old)); s.t(f'macrodetails/proportions/{sex}-{age}-{a}-{b}-idealproportions',x*y*.8)
                    if old: s.t(f'macrodetails/universal-{sex}-old-{a}-{b}',x*y*old)
    def t(s,name,w):
        if abs(w)<1e-6: return s
        i,d=_t(name); s.V[i]+=d*w; return s
    def lr(s,name,w):
        a,b=name.split('/'); return s.t(a+'/l-'+b,w).t(a+'/r-'+b,w)
    def m(s,spec):
        """'nose/nose-hump:.4 chin/chin-width:-.3 eyes/*eye-scale:.2' ; sign picks incr or decr; * = both sides"""
        P={'incr':'decr','up':'down','out':'in','forward':'backward','convex':'concave','round':'','pointed':''}
        for w in spec.split():
            n,x=w.rsplit(':',1); x=float(x); a,b=n.split('/',1); names=[b] if '*' not in b else [b.replace('*','l-'),b.replace('*','r-')]
            for q in names:
                p=a+'/'+q
                if os.path.exists(D+'targets/'+p+'.target.gz'): s.t(p,x); continue
                ok=False
                for pos,neg in [('incr','decr'),('up','down'),('out','in'),('forward','backward'),('convex','concave'),('uncompress','compress')]:
                    if os.path.exists(D+'targets/'+p+'-'+pos+'.target.gz'): s.t(p+'-'+(pos if x>0 else neg),abs(x)); ok=True; break
                if not ok: raise SystemExit('no target '+p)
        return s
    def e(s,spec):
        for w in spec.split():
            n,x=w.split(':'); 
            for q in ([n] if '*' not in n else [n.replace('*','left'),n.replace('*','right')]): s.t('expression/units/caucasian/'+q,float(x))
        return s
    def verts(s,g): return np.unique(s.F[s.G==g])
    def center(s,g): return s.V[s.verts(g)].mean(0)
    def part(s,*g):
        k=np.isin(s.G,g); f=s.F[k]; ids,inv=np.unique(f,return_inverse=True); return s.V[ids],inv.reshape(f.shape),ids,np.where(k)[0]
