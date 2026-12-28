# puts the light vehicles into one text file and the pictures into racing/:  packveh.py REPO name...
import sys,os,numpy as np,gzip; from PIL import Image
R=sys.argv[1]; B=os.path.dirname(os.path.abspath(__file__))+'/out/'; IDS=sys.argv[2:]
AL=''.join(chr(c) for c in range(33,127) if chr(c) not in "\\'`$<"); P=len(AL)-65
def num(v,o):
    if v<64: o.append(AL[v])
    elif v<64+P*64: v-=64; o.append(AL[64+v//64]); o.append(AL[v%64])
    else: assert v<262144,v; o.append(AL[64+P]); o.append(AL[v>>12]); o.append(AL[(v>>6)&63]); o.append(AL[v&63])
zz=lambda d:d*2 if d>=0 else -d*2-1
def order(F):
    n=len(F); E={}
    for i,f in enumerate(F):
        for a in range(3): e=(min(f[a],f[(a+1)%3]),max(f[a],f[(a+1)%3])); E.setdefault(e,[]).append(i)
    done=np.zeros(n,bool); out=[]
    for s in range(n):
        if done[s]: continue
        q=[s]; done[s]=True
        while q:
            i=q.pop(); out.append(i); f=F[i]
            for a in range(3):
                for j in E[(min(f[a],f[(a+1)%3]),max(f[a],f[(a+1)%3]))]:
                    if not done[j]: done[j]=True; q.append(j)
    return F[np.array(out)]
# these three mirror too much of the sky: weaker, while real metal stays as it is
LACQ=('bike','insect','surf')
def lacquer(m): a=np.asarray(m).copy(); a[...,0]=np.interp(a[...,0]/255.,[0,.36,.70,1],[0,.158,.70,1])*255; return Image.fromarray(a)
D=[]; tt=0
for w in IDS:
    z=np.load(B+w+'.low.npz'); o=[]; G=list(z['groups']); num(len(G),o); num(int(z['sym']),o); num(int(z['hard']),o)
    for g in G:
        X,V,U,F=np.round(z['P'+g]*400).astype(int),z['V'+g],np.round(z['U'+g]*2048).astype(int),z['F'+g]; F=order(F); num(len(V),o); num(len(X),o); num(len(F),o); tt+=len(F)*(2 if z['sym'] else 1); r=-np.ones(len(V),int); rp=-np.ones(len(X),int); hw=hp=0; new=[]; pn=[]
        for f in F:
            for v in f:
                if r[v]<0: r[v]=hw; hw+=1; num(0,o); new.append(v)
                else: num(int(hw-r[v]),o)
        for v in new:
            p=V[v]
            if rp[p]<0: rp[p]=hp; hp+=1; num(0,o); pn.append(p)
            else: num(int(hp-rp[p]),o)
        for A in(X[pn],U[new]):
            for a in range(A.shape[1]):
                for d in np.diff(A[:,a],prepend=0): num(zz(int(d)),o)
        assert hw==len(V) and hp==len(X),(hw,len(V),hp,len(X))
    D.append((w,''.join(o)))
    Image.open(B+w+'-c.png').convert('RGB').save(R+'/racing/skin-%s.webp'%w,quality=80,method=6); m=Image.open(B+w+'-m.png').convert('RGB'); m=lacquer(m) if w in LACQ else m; m.resize((m.width//2,m.height//2),Image.BOX).save(R+'/racing/mask-%s.webp'%w,quality=76,method=6); print(w,len(D[-1][1]),'signs, skin',os.path.getsize(R+'/racing/skin-%s.webp'%w),'mask',os.path.getsize(R+'/racing/mask-%s.webp'%w))
# the clear wing of the insect: a coarse net and a picture with the veins
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/py'); os.chdir(os.path.dirname(os.path.abspath(__file__))+'/py')
from vwing import wing
P,F,col,al=wing('w',1,(.26,.30,-.46),(1.95,.74,-1.02),lead=.20,trail=.52,bend=.10,seed=3,grid=True); n,m=P.shape[:2]; i=np.round(np.linspace(0,n-1,15)).astype(int); j=np.round(np.linspace(0,m-1,8)).astype(int); W=np.round(P[i][:,j]*400).astype(int).ravel(); srgb=np.clip(col,0,1)**(1/2.2); a=np.concatenate([srgb,np.clip(al*1.15,0,1)[...,None]],-1); im=Image.fromarray((np.transpose(a,(1,0,2))[::-1]*255).astype(np.uint8),'RGBA').resize((512,192),Image.LANCZOS); im.save(R+'/racing/wing.webp',quality=80,method=6); print('wing',os.path.getsize(R+'/racing/wing.webp'))
t="// The vehicles in the race: light copies of the sculpted ones, written as text (made by a script, not by hand)\nexport const SIGNS = '"+AL+"';\nexport const DATA = {\n"+',\n'.join("  "+w+": '"+d+"'" for w,d in D)+'\n};\n// one clear wing of the insect: points along it, points across it, then x, y, z of each (400 = 1)\nexport const WING = ['+','.join(str(v) for v in [15,8,*W])+'];\n'
open(R+'/racing/vehicles.js','w').write(t); print('triangles',tt,'bytes',len(t),'zipped',len(gzip.compress(t.encode())))
