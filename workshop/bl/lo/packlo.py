# puts the twelve light busts into one small text file:  packlo.py OUT.js
import sys, numpy as np, gzip
IDS='vlad nocta krix vespira volt nyx ssar zsira gogmog idada falx marea rigel vega'.split(); B='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/bl/lo/out/'
AL=''.join(chr(c) for c in range(33,127) if chr(c) not in "\\'`$<"); assert len(AL)>=92-3
# numbers as text: 0..63 one sign; up to 1599 two signs; more: four signs
P=len(AL)-65
def num(v,o):
    if v<64: o.append(AL[v])
    elif v<64+P*64: v-=64; o.append(AL[64+v//64]); o.append(AL[v%64])
    else: assert v<262144,v; o.append(AL[64+P]); o.append(AL[v>>12]); o.append(AL[(v>>6)&63]); o.append(AL[v&63])
zz=lambda d:d*2 if d>=0 else -d*2-1
KN={'matte':0,'gloss':1,'metal':2,'glow':3,'wing':4,'rib':5}; SMALL=('tooth','lip','mouth','gem','eye','brow','fang','lash','glow','pearl','sign')
srgb=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.power(np.maximum(c,1e-9),1/2.4)-.055)
def order(F):
    "triangles in a run where each touches the one before, so that the numbers stay small"
    n=len(F); E={}
    for i,f in enumerate(F):
        for a in range(3): e=(min(f[a],f[(a+1)%3]),max(f[a],f[(a+1)%3])); E.setdefault(e,[]).append(i)
    done=np.zeros(n,bool); out=[]; 
    for s in range(n):
        if done[s]: continue
        q=[s]; done[s]=True
        while q:
            i=q.pop(); out.append(i); f=F[i]
            for a in range(3):
                for j in E[(min(f[a],f[(a+1)%3]),max(f[a],f[(a+1)%3]))]:
                    if not done[j]: done[j]=True; q.append(j)
    return F[np.array(out)]
def smooth(Vs,Fs,test):
    "pulls folded triangles flat again: their points move towards the middle of their neighbours (all patches together)"
    off=np.cumsum([0]+[len(v) for v in Vs]); V=np.concatenate(Vs).astype(float); F=np.concatenate([f+o for f,o in zip(Fs,off)]); ids={}; I=np.array([ids.setdefault(tuple(np.round(p,4)),len(ids)) for p in V]); P=np.array(list(ids.keys())); G=I[F]; ring={}; E={}
    for t,f in enumerate(G):
        for q in range(3): a,b=f[q],f[(q+1)%3]; ring.setdefault(a,set()).add(b); ring.setdefault(b,set()).add(a); E.setdefault((min(a,b),max(a,b)),[]).append(t)
    nb={}
    for t in E.values():
        if len(t)==2: nb.setdefault(t[0],[]).append(t[1]); nb.setdefault(t[1],[]).append(t[0])
    edge={v for e,t in E.items() if len(t)!=2 for v in e}
    for k in range(30):
        N=np.cross(P[G[:,1]]-P[G[:,0]],P[G[:,2]]-P[G[:,0]]); N/=np.linalg.norm(N,axis=1)[:,None]+1e-12
        bad=[t for t,l in nb.items() if len(l)>2 and test(P[G[t]].mean(0)) and np.mean([N[t]@N[q] for q in l])<.3]
        if not bad: break
        for v in {v for t in bad for v in G[t]}-edge: P[v]+=.5*(P[list(ring[v])].mean(0)-P[v])
    print('smooth',k,'left',len(bad)); V=P[I].astype(np.float32); return [V[off[i]:off[i+1]] for i in range(len(Vs))]
FIX={'vega':lambda p:abs(p[0])<.9 and p[1]>8.2 and p[2]<-.2} # the back of her cap
tv=tt=0; DATA=[]
for w in IDS:
    o=[]
    z=dict(np.load(B+w+'.npz')); G={}
    if w in FIX:
        n=int(z['n']); W=[i for i in range(n) if str(z['m%d'%i]) in('metal','skin','suit')]
        for i,v in zip(W,smooth([z['V%d'%i] for i in W],[z['F%d'%i] for i in W],FIX[w])): z['V%d'%i]=v
    for i in range(int(z['n'])):
        nm=str(z['m%d'%i]).split('_')[-1]; k=(5,1) if str(z['m%d'%i]).endswith('_glow') and str(z['m%d'%i])[:2] in('w1','w2') else (KN[str(z['k%d'%i])],int(nm in SMALL)); V,F,C=z['V%d'%i],z['F%d'%i],z['C%d'%i]; 
        if k[0]==3: k=(3,1)
        if k[0]==4: k=(4,1)
        L=G.setdefault(k,[[],[],[],0]); L[0].append(V); L[1].append(F+L[3]); L[2].append(C); L[3]+=len(V)
    num(len(G),o)
    for (k,s),(V,F,C,_) in sorted(G.items()):
        V=np.concatenate(V); F=np.concatenate(F); C=np.concatenate(C); Q=np.round(V*100).astype(int); c=np.round(np.clip(srgb(C),0,1)*63).astype(int); F=order(F)
        r=-np.ones(len(V),int); hw=0; L=[]
        for f in F:
            for v in f:
                if r[v]<0: r[v]=hw; hw+=1; L.append(0)
                else: L.append(hw-r[v])
        inv=np.argsort(np.where(r<0,1<<30,r))[:hw]; Q,c=Q[inv],c[inv]; num(k*2+s,o); num(hw,o); num(len(F),o); tv+=hw; tt+=len(F)
        for v in L: num(int(v),o)
        for A in (Q,c):
            for a in range(3):
                for d in np.diff(A[:,a],prepend=0): num(zz(int(d)),o)
    DATA.append((w,''.join(o)))
t="// The heads and chests of the riders in the race: light copies of the sculpted characters, written as text (made by a script, not by hand)\nexport const SIGNS = '"+AL+"';\nexport const DATA = {\n"+',\n'.join("  "+w+": '"+d+"'" for w,d in DATA)+'\n};\n'
open(sys.argv[1],'w').write(t); print('points',tv,'triangles',tt,'bytes',len(t),'zipped',len(gzip.compress(t.encode())))
