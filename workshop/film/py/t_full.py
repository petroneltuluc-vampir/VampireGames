import sys; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/film/py')
from scene import *
s=Scene(threads=4); print('hidden skin points',s.A.nhid,'of',len(s.A.sk['V'])); s.fast(); s.size(int(sys.argv[1]),None,int(sys.argv[2])); s.passes(); os.makedirs(S+'film/f/t',exist_ok=True)
for f in sys.argv[3:]: s.at(int(f)/mo.FPS); s.full(S+'film/f/t/%04d.png'%int(f))
