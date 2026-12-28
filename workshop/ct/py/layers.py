# which picture stands on which layer (pixels of a 512 sheet: x0, y0, x1, y1 from the top left). Layers with windows come first.
F=(0,0,512,512)
Q=[(0,0,256,256),(256,0,512,256),(0,256,256,512),(256,256,512,512)]
WINDOWS=['win0','win1','win2','win3','win4','win5','tower','shop','shopB','shopC','shopD','shoplit']
L=[(n,[(n,F)]) for n in WINDOWS]
L+=[('doorsA',[('door0',(0,0,294,512)),('door2',(302,0,488,380))]),('doorsB',[('door1',(0,0,294,512)),('grate',(302,0,488,163)),('acbox',(302,171,435,264)),('ebox',(302,272,379,396)),('vent',(389,272,485,368))])]
NWIN=len(L)
L+=[(n,[(n,F)]) for n in ('wall0','wall1','wall2','wall3','wall4','wall5')]
L+=[('stripA',[('edge0',(0,1,512,134)),('edge1',(0,137,512,270)),('edge2',(0,273,512,406)),('plinthG',(0,409,512,511))]),('stripB',[('edge3',(0,1,512,134)),('edge4',(0,137,512,270)),('edge5',(0,273,512,406)),('plinthD',(0,409,512,511))])]
L+=[(n,[(n,F)]) for n in ('shutter','road0','road1','road2','walk0','walk1','cobble','grass','dirt','roof','slate','stone','stoneD','wood','rust','concrete','white')]
S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/ct/'
EXTRA=[(n,S+'extra/'+n+'.npz') for n in('curtains','cracks','posters','neon0','neon1','stained','altar','canvas','bark')]+[('rooms%d'%i,['room%d'%(i*4+k) for k in range(4)]) for i in range(3)]+[('room_'+n,['shop_'+n]) for n in('shop','shopB','shopC','shopD','shoplit')]
CUTS=['ivy','ivyb','weeds','fence','mesh','litter','leaves','blood','zebra','graf0','graf1','graf2']
