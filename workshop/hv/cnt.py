import json,struct,sys
def rd(f):
    b=open(f,'rb').read(); n=struct.unpack('<I',b[:4])[0]; return json.loads(b[4:4+n]),4+n
import glob
for f in ('/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/hv/oldsite/vampire-people.bin','/home/user/wizard-repo/vampire-people.bin','/home/user/wizard-repo/vampire-story.bin'):
    J,_=rd(f); print(f[-40:]); print('  '.join('%s n%d %d/%d'%(k,p['n'],p['i0'][1]//3,p['i1'][1]//3) for k,p in J['people'].items()))
J,_=rd('/home/user/wizard-repo/vampire-machines.bin'); print({k:(sum(g['p'][1]//3 for g in v['g'])) for k,v in J.items()})
