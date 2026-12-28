import numpy as np, json, struct
names=['minotaur','knight','oracle','sphinx','giant','titan']; head=[]; blob=b''
for n in names:
    z=np.load(n+'.npz'); L=[]
    for i in range(2):
        v,t,nr,m,a=[z[k+str(i)] for k in 'vtnma']; lo=v.min(0); hi=v.max(0); q=np.round((v-lo)/(hi-lo)*65535).astype('<u2')
        L.append(dict(o=len(blob),n=len(v),t=len(t),lo=[round(float(x),4) for x in lo],hi=[round(float(x),4) for x in hi]))
        for b in (q.tobytes(),t.astype('<u2').tobytes(),np.round(nr*127).astype(np.int8).tobytes(),(np.minimum(m,3)*64+np.round(a*63)).astype(np.uint8).tobytes()): blob+=b+b'\0'*(-len(b)%4)
    head.append(dict(name=n,lod=L))
h=json.dumps(head,separators=(',',':')).encode(); h+=b' '*(-len(h)%4); open('megaliths.bin','wb').write(struct.pack('<I',len(h))+h+blob); print(4+len(h)+len(blob))
