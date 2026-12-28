import json,struct
cars=json.load(open('cars.json')); d=bytearray(open('cars.geo','rb').read()); J={'cars':cars,'cells':json.load(open('cells.json'))}
for k in ('cars','atlas','aux'): b=open(k+'.webp','rb').read(); J['t_'+k]=[len(d),len(b)]; d+=b
j=json.dumps(J,separators=(',',':')).encode(); j+=b' '*(-len(j)%4); o=struct.pack('<I',len(j))+j+bytes(d); open('/home/user/wizard-repo/vampire-city.bin','wb').write(o); print(len(o))
