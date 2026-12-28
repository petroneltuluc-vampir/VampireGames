# reads vampire-people.bin: skeletons, clips, meshes
import json,struct,numpy as np
F='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/hv/w/old-people.bin'
class People:
    def __init__(s,f=F):
        s.buf=open(f,'rb').read(); n=struct.unpack('<I',s.buf[:4])[0]; s.J=json.loads(s.buf[4:4+n]); s.base=4+n
    def get(s,t,ol): o,l=ol; return np.frombuffer(s.buf,dtype=t,count=l,offset=s.base+o)
def qm(q):
    x,y,z,w=np.moveaxis(np.asarray(q,float),-1,0); n=np.sqrt(x*x+y*y+z*z+w*w); x,y,z,w=x/n,y/n,z/n,w/n
    return np.stack([np.stack([1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],-1),np.stack([2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],-1),np.stack([2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)],-1)],-2)
def bind(J,P):
    "world matrices of the bind pose"
    W=[]
    for b in range(len(J['bones'])):
        M=np.eye(4); M[:3,:3]=qm(P['bq'][b]); M[:3,3]=P['bp'][b]; p=J['parent'][b]; W.append(M if p<0 else W[p]@M)
    return np.array(W)
if __name__=='__main__':
    p=People(); J=p.J
    print({k:(v if k not in('people','clips','beard') else '...') for k,v in J.items() if k not in('people','clips')})
    for s in 'mf': print(s,{k:(c['n'],round(c['stride'],2)) for k,c in J['clips'][s].items()})
    for id in J['people']:
        P=J['people'][id]; W=bind(J,P); print(id,P['sex'],'n',P['n'],'i0',P['i0'][1]//3,'i1',P['i1'][1]//3,'tex',P['tex'][1],[k for k in P if k not in('sex','n','pos','nor','uv','bone','wei','i0','i1','bp','bq','tex')])
    for id in ('me','vampF'):
        P=J['people'][id]; W=bind(J,P); print(id)
        for b,n in enumerate(J['bones']): print('  %-22s'%n,'par',J['parent'][b],W[b][:3,3].round(3),'x',W[b][:3,0].round(2),'y',W[b][:3,1].round(2),'z',W[b][:3,2].round(2))
        V=p.get('<i2',P['pos']).reshape(-1,3)/15000; print('  box',V.min(0).round(3),V.max(0).round(3))
