# packs all finished pictures: uint32 length of the header, JSON [[name, offset, length], ...], then the pictures
import json,struct,subprocess,os,sys; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; R='/home/user/wizard-repo/'
N=subprocess.run(['node',S+'n11/t/list.js','names'],capture_output=True,text=True,env={**os.environ,'S':S[:-1]}).stdout.split(); N=[n for n in N if not n.isdigit()]; N+=[n for n in('bloodbag','outfit','crown') if n not in N]
miss=[n for n in N if not os.path.exists(S+f'n11/it/out/{n}.r.webp')]; print(len(N),'names, missing:',miss)
for k,f in(('r','vampire-items.bin'),('c','vampire-items-comic.bin')):
    b=b''; T=[]
    for n in N:
        if n in miss: continue
        d=open(S+f'n11/it/out/{n}.{k}.webp','rb').read(); T.append([n,len(b),len(d)]); b+=d
    h=json.dumps(T,separators=(',',':')).encode(); h+=b' '*(-(4+len(h))%4); open(R+f,'wb').write(struct.pack('<I',len(h))+h+b); print(f,len(T),4+len(h)+len(b))
