import sys; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/n21/plan'); from dust import *; import dust
A=[(401, -144, 76), (335, 176, 74), (290, 343, 59), (19, 233, 58), (57, 40, 59), (-206, 158, 78), (-396, 246, 56), (-387, -96, 78), (-343, -247, 66), (-52, -435, 85), (88, -311, 68), (36, -80, 57), (118, 48, 56), (324, -289, 59)]
B=[(373, -186, 73), (363, 229, 71), (244, 323, 86), (-51, 317, 57), (-7, 82, 57), (-335, 228, 58), (-412, 43, 57), (-353, -234, 63), (-245, -318, 74), (13, -472, 64), (16, -291, 80), (16, -111, 65), (91, 31, 59), (284, -353, 59)]
D=[(210, -294, 62), (403, 7, 63), (385, 207, 74), (75, 26, 60), (45, 177, 70), (-147, 306, 77), (-328, 277, 64), (-431, -30, 74), (-347, -154, 73), (-233, -361, 59), (-7, -335, 57), (-258, -42, 58), (-56, -13, 81), (81, -282, 57)]
ims=[]
for n,C in (('A',A),('B',B),('D',D)):
    E,m,X,bad,Sh=lay(C); st,_=stats(X); W=860; f=lambda p:(W/2+p[0]*.95,W/2+p[1]*.95); im=Image.new('RGB',(W,W),(24,28,36)); d=ImageDraw.Draw(im)
    for i in range(len(X)): d.line([f(X[i]),f(X[(i+1)%len(X)])],fill=(120,150,120),width=14)
    for s in Sh: q=[(s['x']+s['tx']*u-s['tz']*w,s['z']+s['tz']*u+s['tx']*w) for u,w in ((-s['h'],-s['hw']),(s['h'],-s['hw']),(s['h'],s['hw']),(-s['h'],s['hw']))]; d.polygon([f(p) for p in q],outline=(255,200,90)); d.text(f((s['x'],s['z'])),s['name']+(' rev' if s['rev'] else ''),fill=(255,230,160))
    for i in range(0,len(X),150): d.text(f(X[i]),str(i),fill=(255,255,255))
    d.text((10,8),n+str(st)+str(bad),fill=(255,255,255)); ims.append(im); print(n,round(m,3),[(s['name'],s['i'],s['room']) for s in Sh])
o=Image.new('RGB',(860*3,860)); [o.paste(i,(860*k,0)) for k,i in enumerate(ims)]; o.save(sys.argv[1])
