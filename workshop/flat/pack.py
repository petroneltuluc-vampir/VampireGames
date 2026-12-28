import sys,json,struct,cv2
d=sys.argv[1]+'/'; J={};o=0;D=[]
for k in 'me vampM vampF hum0 hum1 hum2 hum3 zom0 zom1 zom2 zom3'.split():
    im=cv2.imread(d+f'flat-{k}.png',-1); ok,b=cv2.imencode('.webp',im,[cv2.IMWRITE_WEBP_QUALITY,101]); b=b.tobytes(); J[k]=[o,len(b)]; o+=len(b); D.append(b)
h=json.dumps(J).encode(); open('/home/user/wizard-repo/vampire-comic.bin','wb').write(struct.pack('<I',len(h))+h+b''.join(D)); print(o,J)
