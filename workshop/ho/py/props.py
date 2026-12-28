# things of the house that move or can be taken -> d/props.npz: name_P, _N, _U, _C, _M, _I
import sys; from furn import *; import furn
def corners(parts):
    P=[];N=[];U=[];C=[];M=[];I=[]
    for p in parts:
        V=p['V']; F=p['F']; n=[normal(V,f) for f in F]; L=[np.linalg.norm(q) for q in n]; ok=[i for i in range(len(F)) if L[i]>1e-9]; nu=[n[i]/max(L[i],1e-12) for i in range(len(F))]; ids={}; vid=[ids.setdefault(tuple(q),len(ids)) for q in np.round(V*4000).astype(int)]; adj={}
        for i in ok:
            for v in F[i]: adj.setdefault(vid[v],[]).append(i)
        cc=math.cos(math.radians(p['crease'])); loc={}; col=np.clip(p['t'],0,4.)
        for i in ok:
            b=[]
            for j,v in enumerate(F[i]):
                m=sum((n[a] for a in adj[vid[v]] if nu[a]@nu[i]>cc),np.zeros(3)); m=m/(np.linalg.norm(m)+1e-12); uv=p['UV'][i][j]; k=(vid[v],*np.round(m*100).astype(int),*np.round(np.asarray(uv)*2048).astype(int))
                if k not in loc: loc[k]=len(P); P.append(V[v]); N.append(m); U.append(uv); C.append((*col,p['glow'])); M.append((p['lay'],p['b']&7))
                b.append(loc[k])
            for j in range(1,len(b)-1): I.append((b[0],b[j],b[j+1]))
    return [np.array(q,t) for q,t in((P,np.float32),(N,np.float32),(U,np.float32),(C,np.float32),(M,np.int32),(I,np.uint32))]
def make(f): k=HK(); f(k); return k
def bagp(k): furn.bag(k,0,0,0,0.,1.2,True)
def keyp(k):
    furn.key(k,3.3); n=len(k.P); k.bar((.0,.075,0),(.035,.02,.012),.0022,'plain',n=3,col='#b0a080'); V=np.array([(-.032,-.052,0),(.032,-.052,0),(.032,.04,0),(0,.055,0),(-.032,.04,0)]); [k.add('paper',V+np.array([0,0,z]),[f],col='#d8c89a') for z,f in((.0012,[0,1,2,3,4]),(-.0012,[4,3,2,1,0]))]; m=len(k.P)-2; k.spin(m,np.zeros(3),rz=-.5); k.move(m,(.062,-.02,.014))
def crankp(k):
    k.bar((-.16,0,0),(.10,0,0),.014,'iron',n=6); k.bbox(-.185,-.13,-.03,.03,-.03,.03,'iron',b=.006,skipb=False); k.bbox(.075,.125,-.028,.028,-.018,.018,'iron',b=.006,skipb=False); k.bar((.10,0,.0),(.10,0,.19),.011,'iron',n=6); k.lathe([(.015,.0),(.021,.02),(.018,.07),(.021,.12),(.010,.135),(.0001,.136)],0,0,'wood',n=9); q=k.P[-1]; q['V']=np.array([(x+.10,-z,y+.045) for x,y,z in q['V']])
def paperp(k): # an old plan, a little curled
    for sg in(1,-1):
        V=[];U=[]
        for j in range(5):
            for i in range(4): u,v=i/3,j/4; V.append(((u-.5)*.34*sg,(v-.5)*.44,.035*math.sin(v*3.0)+.02*math.cos(u*3.)+sg*.0008)); U.append((u if sg>0 else 1-u,v))
        F=[[j*4+i,j*4+i+1,(j+1)*4+i+1,(j+1)*4+i] for j in range(4) for i in range(3)]; a,b,c,d=LORD['plan'][1] if 'plan' in LORD else (0,0,1,1); k.add(LORD['plan'][0] if 'plan' in LORD else 'paper',V,F,uv=[((a+(c-a)*u)/1024,1-(d-(d-b)*v)/1024) for u,v in U],crease=80.)
def wing(sg,w=3.0,h=2.75):
    def f(k):
        furn.gate(k,w,h); k.P=[p for p in k.P if (p['V'][:,0].mean()*sg>.0005 or abs(p['V'][:,0].mean())<=.0005 and sg>0)]
        for p in k.P: p['V']=p['V']-np.array([sg*(w/2-.03),0,0])
    return f
def door(sg,w,h,cell=(512,4,1020,1020),bands=False): # hinge at 0, closed it reaches to x = -sg*w
    def f(k):
        x0,x1=sorted((0,-sg*w)); t=.05; k.bbox(x0,x1,.012,h,-t/2,t/2,'woodd',b=.004,skipb=False)
        for q in(1,-1): V=[(x0,.012,t/2+.002),(x1,.012,t/2+.002),(x1,h,t/2+.002),(x0,h,t/2+.002)]; V=V if q>0 else [(x1,.012,-t/2-.002),(x0,.012,-t/2-.002),(x0,h,-t/2-.002),(x1,h,-t/2-.002)]; a,b,c,d=cell; k.add('doors',V,[[0,1,2,3]],uv=[(a/1024,1-d/1024),(c/1024,1-d/1024),(c/1024,1-b/1024),(a/1024,1-b/1024)])
        e=-sg*(w-.09)
        for z in(1,-1): k.tube([(e,1.04,z*.025),(e,1.04,z*.085),(e+sg*.11,1.04,z*.085)],.012,'brass',n=5,bits=WET)
        if bands: [k.bbox(x0+.03,x1-.03,y-.045,y+.045,z*(t/2)-.008,z*(t/2)+.012,'iron',b=.004,skipb=False) for y in(.42,1.55,h-.35) for z in(1,-1)]; [k.lathe([(.016,.0),(.012,.010),(.0001,.014)],0,0,'brass',n=6) or k.P[-1].update(V=np.array([(x+px,-c+y,t/2+.012+b) for x,b,c in k.P[-1]['V']])) for y in(.42,1.55,h-.35) for px in np.linspace(x0+.1,x1-.1,5)]
    return f
L=dict(bag=bagp,key=keyp,crank=crankp,paper=paperp,gL=wing(-1),gR=wing(1),dL=door(-1,1.15,2.9),dR=door(1,1.15,2.9),sec=door(1,1.35,2.35,bands=True))
if __name__=='__main__':
    print({k:v for k,v in LORD.items()}); o={}
    for n,f in L.items():
        q=corners(make(f).P); [o.__setitem__(f'{n}_{a}',b) for a,b in zip('PNUCMI',q)]; print(n,len(q[0]),len(q[5]),q[0].min(0).round(3),q[0].max(0).round(3))
    np.savez(S+'ho/d/props.npz',**o)
