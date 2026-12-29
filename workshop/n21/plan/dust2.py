import sys; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/n21/plan'); from dust import *; import dust
B=[(373, -186, 73), (363, 229, 71), (244, 323, 86), (-51, 317, 57), (-7, 82, 57), (-335, 228, 58), (-412, 43, 57), (-353, -234, 63), (-245, -318, 74), (13, -472, 64), (16, -291, 80), (16, -111, 65), (91, 31, 59), (284, -353, 59)]
def plan(C=B):
    E,m,X,bad,Sh=lay(C)
    fix=[(s['i']-s['h']-(38 if s['name']=='battleship' else 13),s['i']+s['h']+13,60,'ship',(s['i'],s['h'],s['name'])) for s in Sh]
    v,sel=choose(X,maxPass=0,maxCut=2,lo=100,fix=fix,foot=42,fly=62,lim=9); G=gates(len(X),sel); return E,X,bad,Sh,v,sel,G
if __name__=='__main__':
    E,X,bad,Sh,v,sel,G=plan(); print(round(v,1)); [print('  ',k,q) for k,q in sel]; print(len(G),'gates',G); 
    p6.show([('dust',E,X,bad,v,[q for q in sel if q[0]!='ship'],G)],sys.argv[1],1.0,1)
    im=Image.open(sys.argv[1]); d=ImageDraw.Draw(im); W=860; f=lambda p:(W/2+p[0]*1.02,W/2+p[1]*1.02)
    for s in Sh:
        q=[(s['x']+s['tx']*u-s['tz']*w,s['z']+s['tz']*u+s['tx']*w) for u,w in ((-s['h'],-s['hw']),(s['h'],-s['hw']),(s['h'],s['hw']),(-s['h'],s['hw']))]; d.polygon([f(p) for p in q],outline=(255,200,90)); d.text(f((s['x'],s['z'])),s['name']+(' rev' if s['rev'] else ''),fill=(255,230,160))
    im.save(sys.argv[1])
