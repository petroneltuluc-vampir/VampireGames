import sys,json; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/n21/plan'); from choose import *; import p5,p6
SH={'carrier':(86,35),'ring cruiser':(66,60),'freighter':(76,34),'leviathan':(62,30),'battleship':(92,40)}
C=[(430,-250,70),(430,170,80),(250,400,68),(150,125,62),(-50,120,62),(-110,400,72),(-385,330,80),(-440,-40,80),(-205,-100,62),(-265,-395,72),(0,-420,72),(55,-130,60),(215,-125,58),(250,-410,68)]
# [leg, ship, how far its middle is from the middle of the straight, turned round]
PUT=[(0,'carrier',46,0),(2,'leviathan',0,0),(4,'ring cruiser',0,0),(6,'battleship',12,0),(8,'freighter',0,0),(10,'leviathan',0,1),(12,'carrier',0,1)]
def lay(C,t=3072):
    E,m=fit(C,t); X,L,bad=course(E); T=[]; n=len(E)
    for i in range(n):
        a,b,c=[np.array(E[j%n][:2],float) for j in (i-1,i,i+1)]; d1=(b-a)/np.linalg.norm(b-a); d2=(c-b)/np.linalg.norm(c-b); T.append(E[i][2]*math.tan(abs(math.atan2(d1[0]*d2[1]-d1[1]*d2[0],d1@d2))/2))
    S=[]
    for leg,name,sh,rev in PUT:
        a=np.array(E[leg][:2],float); b=np.array(E[(leg+1)%n][:2],float); u=(b-a)/np.linalg.norm(b-a); L0=T[leg]; L1=np.linalg.norm(b-a)-T[(leg+1)%n]; mid=(L0+L1)/2+sh; p=a+u*mid; h,hw=SH[name]; i=int(np.argmin(np.hypot(*(X-p).T))); S.append(dict(name=name,x=p[0],z=p[1],tx=u[0],tz=u[1],h=h,hw=hw,rev=rev,i=i,room=(round(mid-h-L0),round(L1-mid-h))))
    return E,m,X,bad,S
if __name__=='__main__':
    E,m,X,bad,S=lay(C); st,_=stats(X); print('factor',round(m,3),st,'bad',bad); print(p5.legs(E))
    for s in S: print('  ',s['name'],'rev' if s['rev'] else '','at',s['i'],'straight before and behind',s['room'])
    # ships as fixed pieces, then ramps between them
    fix=[(s['i']-s['h']-(40 if s['name']=='battleship' else 14),s['i']+s['h']+14,40,'ship',(s['i'],s['h'],s['name'])) for s in S]
    J,H=allRamps(X,100); gaps=[(a[1],b[0]) for a,b in zip(fix,fix[1:]+[(len(X)+30,)])]; print('open sand between the ships',[(a,b,b-a) for a,b in gaps]); print('  best ramp in each',[min([(c,a) for a,c in J if g0+4<a and a+120<g1] or [None],key=lambda q:q or 0) for g0,g1 in gaps])
    p6.show([('dust',E,X,bad,0,[],[])],sys.argv[1],1.0,1)
    im=Image.open(sys.argv[1]); d=ImageDraw.Draw(im); W=860; f=lambda p:(W/2+p[0]*1.02,W/2+p[1]*1.02)
    for s in S:
        q=[(s['x']+s['tx']*u-s['tz']*w,s['z']+s['tz']*u+s['tx']*w) for u,w in ((-s['h'],-s['hw']),(s['h'],-s['hw']),(s['h'],s['hw']),(-s['h'],s['hw']))]; d.polygon([f(p) for p in q],outline=(255,200,90)); d.text(f((s['x'],s['z'])),s['name']+(' rev' if s['rev'] else ''),fill=(255,230,160))
    im.save(sys.argv[1])
