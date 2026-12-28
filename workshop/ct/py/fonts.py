# woff -> ttf, own copies for drawing the signs
import glob,os
from fontTools.ttLib import TTFont
S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/ct/fonts/'
for d in sorted(glob.glob(S+'dl_*')):
    n=os.path.basename(d)[3:]; L=sorted(glob.glob(d+'/package/files/*-latin-*normal.woff2')); L=[f for f in L if 'latin-ext' not in f] or sorted(glob.glob(d+'/package/files/*-latin-*normal.woff')); best=[f for f in L if '-700-' in f] or L
    if not best: print('none',n); continue
    f=TTFont(best[0]); f.flavor=None; f.save(S+n+'.ttf'); print(n,os.path.basename(best[0]))
