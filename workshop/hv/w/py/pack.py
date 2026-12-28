# the file with all people for the game: pack.py OUT.bin [comic.bin] ; old figures stay as long as there is no new one
import sys,json,struct,io,os,numpy as np; from PIL import Image
sys.path.insert(0,'.'); import ppl,texp
OUT='../out/'; O=ppl.People('/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/hv/w/old-people.bin'); J=O.J
IDS='me vampM vampF nero vesper grigore varga drac ada ilka emil hum0 hum1 hum2 hum3 zom0 zom1 zom2 zom3 keeper scrubs'.split(); only=os.environ.get('ONLY'); buf=io.BytesIO()
def add(b):
    while buf.tell()%4: buf.write(b'\0')
    o=buf.tell(); buf.write(b); return o
PO=bool(os.environ.get('BODIES')); N={} if PO else {k:v for k,v in J.items() if k not in('people','clips')}
if not PO: N['clips']={}
for s in ('' if PO else 'mf'):
    N['clips'][s]={}
    for k,c in J['clips'][s].items(): q=O.get('<i2',c['q']); p=O.get('<i2',c['p']); N['clips'][s][k]=dict(c,q=[add(q.tobytes()),len(q)],p=[add(p.tobytes()),len(p)])
N['people']={}; rep=[]
def webp(im,q=82,aq=60): b=io.BytesIO(); im.save(b,'WEBP',quality=q,alpha_quality=aq,method=6,exact=True); return b.getvalue()
for id in IDS:
    f=OUT+id+'.low.npz'
    if not os.path.exists(f) or (only and id not in only.split(',')): 
        if id in J['people'] and id not in('me','vampM','vampF'): continue
        continue
    z=np.load(f.replace('.low.','.low2.')); P=np.round(z['P']*15000).astype(np.int64); assert np.abs(P).max()<32767,(id,np.abs(z['P']).max()); nn=np.round(z['N']*127).astype(np.int8); uv=z['U'].copy(); uv[:,1]=1-uv[:,1]; uv=np.round(np.clip(uv,0,1)*65535).astype(np.uint16); w=np.round(z['W']*255).astype(int); w[:,0]+=255-w.sum(1); c=np.round(np.clip(z['C'],0,1.27)*200).astype(np.uint8)
    # order the points as the near copy uses them, triangles for the cache of the graphics chip
    import meshoptimizer as mo
    F=z['F'].astype(np.uint32).ravel(); F1=z['F1'].astype(np.uint32).ravel(); a=np.zeros_like(F); mo.optimize_vertex_cache(a,F,len(F),len(P)); F=a; a=np.zeros_like(F1); mo.optimize_vertex_cache(a,F1,len(F1),len(P)); F1=a
    im=Image.open(OUT+id+'-c.png'); t=webp(im,int(os.environ.get('WQ','80')))
    N['people'][id]=dict(sex=str(z['sex']),n=len(P),pos=[add(P.astype('<i2').tobytes()),P.size],nor=[add(nn.tobytes()),nn.size],uv=[add(uv.astype('<u2').tobytes()),uv.size],bone=[add(z['B'].astype(np.uint8).tobytes()),z['B'].size],wei=[add(w.astype(np.uint8).tobytes()),w.size],wav=[add(c.tobytes()),c.size],i0=[add(F.astype('<u2').tobytes()),len(F)],i1=[add(F1.astype('<u2').tobytes()),len(F1)],bp=[[round(float(x),5) for x in b] for b in z['bp']],bq=[[round(float(x),6) for x in b] for b in z['bq']],eye=[round(float(x),4) for x in z['eye']],tex=[add(t),len(t)]); rep.append('%s %dv %dt/%dt tex %dK'%(id,len(P),len(F)//3,len(F1)//3,len(t)//1024))
js=json.dumps(N,separators=(',',':')).encode(); js+=b' '*((4-(4+len(js))%4)%4); open(sys.argv[1],'wb').write(struct.pack('<I',len(js))+js+buf.getvalue()); print('\n'.join(rep)); print('file',(4+len(js)+buf.tell())//1024,'KB')
