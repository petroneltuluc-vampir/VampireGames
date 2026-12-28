import struct,json,sys
from PIL import Image
import io
for f in ('vampire-city.bin','vampire-people.bin'):
    try: b=open('/home/user/wizard-repo/'+f,'rb').read()
    except Exception as e: print(e); continue
    n=struct.unpack('<I',b[:4])[0]; J=json.loads(b[4:4+n]); base=4+n
    def walk(o,p=''):
        if isinstance(o,dict):
            for k,v in o.items(): walk(v,p+'/'+k)
        elif isinstance(o,list) and len(o)==2 and all(isinstance(x,int) for x in o):
            d=b[base+o[0]:base+o[0]+o[1]]
            if d[:4]==b'RIFF':
                im=Image.open(io.BytesIO(d)); n=p.strip('/').replace('/','_'); im.save(f'{sys.argv[1]}/{f[8:12]}-{n}.png'); print(f,p,im.size,im.mode,o)
        elif isinstance(o,list):
            for i,v in enumerate(o): walk(v,p+'/'+str(i))
    walk(J); print(f,{k:(v if len(str(v))<700 else str(v)[:300]) for k,v in J.items()})
