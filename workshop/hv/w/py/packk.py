# plain pictures of the comic style in one file: packk.py OUT.bin who..
import sys,json,struct,io; from PIL import Image
o=sys.argv[1]; J={}; B=b''; rep=[]
for w in sys.argv[2:]:
    b=io.BytesIO(); Image.open('../out/'+w+'-k.png').save(b,'WEBP',quality=76,alpha_quality=40,method=6,exact=True); b=b.getvalue(); J[w]=[len(B),len(b)]; B+=b; rep.append('%s %dK'%(w,len(b)//1024))
j=json.dumps(J,separators=(',',':')).encode(); j+=b' '*(-(4+len(j))%4); open(o,'wb').write(struct.pack('<I',len(j))+j+B); print(', '.join(rep)); print('file',(4+len(j)+len(B))//1024,'KB')
