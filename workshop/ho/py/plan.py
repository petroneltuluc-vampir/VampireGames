# the three storeys of the house: rooms, openings, furniture, lamps, places of the game
from furn import *; import furn
PIH=math.pi/2; RY=dict(N=math.pi,S=0.,W=PIH,E=-PIH)
class Plan(Storey):
    def at(s,rn): s.room=rn; s.r=s.R[rn]; return s.r
    def wall(s,sd,f,a,*q,d=0.,y=0.,**k): # against a wall: a = place along it (x or z), d = distance of the middle from the wall
        r=s.r; x,z={'N':(a,r.z1-d),'S':(a,r.z0+d),'W':(r.x0+d,a),'E':(r.x1-d,a)}[sd]; return s.put(f,x,z,RY[sd],*q,y=y,**k)
    def item(s,kind,*v): s.items.setdefault(kind,[]).append([s.room]+[round(float(q),3) if not isinstance(q,(str,list)) else q for q in v])
    def npc(s,pose,x,z,ry=0.,y=0.,lvl=1,**k): s.items.setdefault('npc',[]).append(dict(room=s.room,pose=pose,x=round(x,3),z=round(z,3),ry=round(ry,3),y=round(y,3),lvl=lvl,**k))
    def loot(s,x,y,z,ry=0.): s.item('bag',x,y,z,ry) # a blood bag to drink
    def put(s,f,x,z,ry=0.,*a,**k): # carpets are quiet: the game knows where they lie
        if f is rug: s.item('soft',x,z,ry,a[0] if a else 3.,a[1] if len(a)>1 else 2.)
        elif f is runner: s.item('soft',x,z,ry,a[0] if a else 8.,a[1] if len(a)>1 else 1.7)
        return Storey.put(s,f,x,z,ry,*a,**k)
    def sc(s,sd,a,y=1.85,**k): s.wall(sd,sconce,a,y=y,**k)
    def win(s,sd,a,w=1.35,h=2.55,y0=.85,curt=None,open_=.45,rad=True,**k):
        s.door(s.room,None,a,w,h,y0,'win',side=sd,**k)
        if curt: s.wall(sd,curtain,a,w+.10,h+.12-.05,curt,open_,.05,int(abs(a)*10)%97)
        if rad and y0>.75: s.wall(sd,radiator,a,8)
def coffinrow(s,L):
    for i,(x,z,ry,lid,who) in enumerate(L):
        s.put(coffin,x,z,ry,lid,.34 if lid!='lean' else .34,'wood' if i%3 else 'woodd','#7a1420' if i%2 else '#4a2a5a')
        if who: s.npc('coffin',x,z,ry,.53,lvl=who)
def stairs_up(s,cx,z0,z1,w=2.2,gap=2.1,sh=None,rl=True): # two flights round a middle, landing at the back (z0 side). front at z1
    n=9; y=1.7; zf=z1-2.0; zl=z0+2.3
    furn.flight(s,cx+gap/2,cx+gap/2+w,zf,zl,0,y,n); s.bbox(cx-gap/2-w,cx+gap/2+w,y-.16,y,z0,zl,'stone',b=.01,skipb=False); furn.flight(s,cx-gap/2-w,cx-gap/2,zl,zf,y,2*y,n); s.bbox(cx-gap/2-w,cx-gap/2,2*y-.16,2*y,zf,z1,'stone',b=.01,skipb=False)
    if rl: furn.rail(s,[(cx+gap/2+.06,0,zf),(cx+gap/2+.06,y,zl)]); furn.rail(s,[(cx-gap/2-.06,y,zl),(cx-gap/2-.06,2*y,zf)]); furn.rail(s,[(cx-gap/2-.06,2*y,zf),(cx-gap/2-.06,2*y,z1)]); furn.rail(s,[(cx-gap/2-.06,y,zl),(cx+gap/2+.06,y,zl)])
    s.solid.append(('b',cx-gap/2-w,z0,cx+gap/2+w,zl,1.7,s.room)); s.solid.append(('b',cx-gap/2-w,zl,cx-gap/2,zf,3.,s.room)); s.solid.append(('b',cx+gap/2,zl,cx+gap/2+w,zf-1.1,1.4,s.room)); s.solid.append(('b',cx+gap/2-.05,zf-1.2,cx+gap/2+.12,zf,1.,s.room))
def stairs_down(s,x0,x1,z0,z1): # a hole in the floor with steps down (they go to -z), rail on three sides
    n=9; dz=(z1-z0)/n
    for i in range(n): b=z1-dz*i; a=b-dz; y=-.19*(i+1); s.bbox(x0,x1,y-.045,y,a-.03,b,'stone',b=.008,skipb=False); s.add('stone',[(x0,y,b),(x1,y,b),(x1,y+.145,b),(x0,y+.145,b)],[[3,2,1,0]] if False else [[1,0,3,2]])
    for x,f in((x0,[0,1,2,3]),(x1,[3,2,1,0])): s.add('plast',[(x,-2.2,z1),(x,-2.2,z0),(x,0,z0),(x,0,z1)],[f])
    s.add('plast',[(x0,-2.2,z0),(x1,-2.2,z0),(x1,0,z0),(x0,0,z0)],[[0,1,2,3]]); s.add('dark',[(x0,-2.2,z1),(x1,-2.2,z1),(x1,-2.2,z0),(x0,-2.2,z0)],[[0,1,2,3]])
    furn.rail(s,[(x0-.06,0,z1-.1),(x0-.06,0,z0-.06),(x1+.06,0,z0-.06),(x1+.06,0,z1-.1)]); s.solid.append(('b',x0-.12,z0-.12,x1+.12,z1,1.,s.room))
def floor_hole(s,rn,x0,x1,z0,z1): # floor of a room with a hole for the stairs
    r=s.R[rn]; f=r.floor; r.floor=None; w,h=SIZE[f]; s.room=rn; P=sbox(r.x0,r.z0,r.x1,r.z1)-sbox(x0,z0,x1,z1)
    for c in quads(P): s.add(f,[(a,0,b) for a,b in c][::-1],[[0,1,2,3][:len(c)]],uv=[(a/w,-b/h) for a,b in c][::-1])
    r.floor2=f
# ================================================================ first storey: the flats
def storey1():
    s=Plan(1); h=3.4; A=s.add_room
    A('lobby',-19,-11.12,-10,1.58,h,'cement','plast','oil'); A('hall',-10.88,19,-1.58,1.58,h,'tilef','plast','oil')
    A('kitchen',-19,-12.12,1.82,10,h,'tilef','plast','tilew',sh=1.5); A('living',-11.88,-4.62,1.82,10,h,'parq','papC',None); A('bed',-4.38,1.88,1.82,10,h,'parq','papD','socle'); A('dining',2.12,9.88,1.82,10,h,'parq','papA','socle'); A('bath',10.12,13.38,1.82,10,h,'tilef','plast','tilew'); A('music',13.62,19,1.82,10,h,'parq','papB','socle')
    A('porter',-10.88,-5.62,-10,-1.82,h,'plank','papB','socle'); A('laundry',-5.38,2.88,-10,-1.82,h,'cement','plast','oil',corn=2); A('store',3.12,9.38,-10,-1.82,h,'plank','plast',None,corn=2); A('stairs',9.62,19,-10,-1.82,6.6,'cement','plast','oil')
    D=s.door; D('lobby','hall',0,2.6,2.85,kind='arch'); D('lobby','kitchen',-15.4,1.35); D('kitchen','living',6.6,1.55); D('living','hall',-8.6,1.5); D('living','bed',8.3,1.3); D('bed','hall',-1.6,1.3); D('bed','dining',4.4,2.2,2.5,kind='hole',seed=3); D('dining','hall',6.0,1.8); D('bath','hall',11.75,1.15); D('bath','music',3.6,1.15); D('music','hall',16.4,1.5)
    D('porter','hall',-8.2,1.25); D('lobby','porter',-5.2,1.5,2.15,1.05,kind='door'); D('porter','laundry',-8.4,1.2); D('laundry','hall',-1.4,1.6); D('laundry','store',-7.6,2.0,2.4,kind='hole',seed=9); D('store','hall',6.4,1.5); D('stairs','hall',14.3,3.0,3.0,kind='arch',gate=1)
    # --- entrance hall
    s.at('lobby'); s.win('S',-16.6,moon=.0); s.win('S',-13.2,curt='#4a3a2a',open_=.6); s.wall('S',boards,-16.6,1.4,1.7,3,4,y=.9)
    s.put(chandelier,-15,-4.2,0,2.35,h,6,.45,2.6,.7); s.put(rug,-15,-4.2,0,3.4,2.3)
    s.wall('E',mailboxes,-8.2,4,3,y=.72); s.wall('E',picture,-2.75,LORD['wanted'],.62,y=1.72); s.wall('S',sheet,-14.9,LORD['rules'],.62,y=1.62); s.wall('S',boxc,-14.9,.70,.02,.05,y=1.98) if 0 else 0
    s.wall('N',clock,-17.9,y=2.2); s.wall('N',coatrack,-17.9,d=.35); s.wall('W',plant,-3.0,2,d=.4); s.wall('W',plant,-1.75,5,d=.35); s.wall('E',plant,-1.9,7,d=.35)
    s.put(armchair,-17.9,-7.6,PIH,'#5a3a2a'); s.put(armchair,-17.7,-5.7,PIH+.2,'#5a3a2a'); s.put(round_table,-17.6,-6.65,0,.34,.55); s.put(newspaper,-17.6,-6.65,.6,y=.55,hit=False); s.wall('S',drawers,-18.2,d=.28); s.put(candles,-18.2,-9.7,0,4,.13,3,y=.955,hit=False)
    s.put(papers,-13.4,-6.6,0,3,9,.9); s.put(rubble,-12.0,-9.4,0,2,9,.5); s.put(boxc,-11.7,-6.9+.0,.3) if 0 else 0; s.put(crate,-12.0,-9.0,.2,.6,.5); s.put(boxc,-12.05,-9.02,-.2,y=.5,hit=False)
    # front door: two wings with glass above
    s.wall('W',frontdoor,0.); s.item('start',-17.4,0.,PIH); s.sc('N',-12.3); s.sc('W',-9.0+.4,lit=False) if 0 else 0; s.wall('W',picture,-8.8,LORD['castle'],.9,y=1.9)
    # --- corridor
    s.at('hall'); s.put(runner,4.0,0,0,28.6,1.7)
    for i,(sd,x,on) in enumerate((('N',-10.1,1),('S',-6.4,0),('N',-5.6,1),('S',.9,1),('N',3.4,0),('N',8.6,1),('S',10.6,1),('N',14.4,0),('N',18.2,1))): s.sc(sd,x,lit=bool(on),w=10.)
    s.wall('S',flatdoor,-3.4,1); s.wall('S',flatdoor,3.7,3); s.wall('N',flatdoor,1.6,2); s.wall('N',flatdoor,9.75,4); s.wall('S',flatdoor,9.2,5) if 0 else 0
    s.wall('S',drawers,8.4,d=.27); s.put(tablelamp,8.4,-1.33,0,.40,7.,y=.955,hit=False); s.wall('N',picture,12.9+.75,LORD['grigore'],.72,y=1.95); s.wall('N',picture,-3.6,LORD['nero'],.72,y=1.95); s.wall('S',picture,-9.9,LORD['castle'],.62,y=1.9); s.wall('E',plant,.9,3,d=.35); s.wall('E',picture,0,LORD['drac'],.95,y=1.95); s.wall('S',plant,11.9,8,d=.32); s.wall('N',chair,-10.4,d=.3) if 0 else 0
    s.put(papers,-4.2,.5,0,5,6,.6); s.put(shards,1.7,.35,0,3,18,.5); s.item('shard',1.7,.35,.75); s.wall('S',sheet,12.35,LORD['stairs'],.42,y=1.75)
    # --- kitchen
    r=s.at('kitchen'); s.win('N',-15.6,1.5,2.4,1.1,curt='#8a6a3a',open_=.62); s.wall('W',counter,5.0,2.4,d=.30); s.wall('W',cooker,6.55,d=.30); s.wall('W',counter,7.75,1.7,False,d=.30); s.wall('W',cupboard,4.6,1.5,y=1.62,d=.17); s.wall('W',cupboard,7.75,1.5,y=1.62,d=.17); s.wall('W',pot,6.42,.13,.16,y=.90,d=.2,hit=False)
    s.wall('N',fridge,-17.75,d=.33); s.put(table,-15.2,5.4,PIH,1.5,.85); s.put(chair,-16.0,5.8,PIH+.1); s.put(chair,-14.4,5.0,-PIH-.2); s.put(chair,-15.1,6.55,math.pi+.3,None); s.put(plate,-15.35,5.75,0,y=.76,hit=False); s.put(plate,-15.05,5.1,0,y=.76,hit=False); s.put(candle,-15.2,5.45,0,.16,.024,5.,y=.76,hit=False)
    for i,(x,z) in enumerate(((-18.75,4.35),(-18.8,4.55),(-18.72,7.3),(-18.78,7.5),(-18.70,8.1))): s.put(bottle,x,z,0,i,.29,y=.90,hit=False)
    s.wall('E',cupboard,3.4,1.1,1.05,.36,d=.19); s.wall('E',calendar_,8.9,y=1.7) ; s.put(bulb,-15.2,5.4,0,2.3,h,0,lit=False); s.loot(-14.98,.76,5.62,.4); s.loot(-17.82,.87,9.62,0.); s.npc('stand',-17.0,8.3,-2.6,lvl=1,see=1); s.put(shards,-13.4,8.7,0,8,12,.35); s.item('shard',-13.4,8.7,.55)
    # --- living room
    s.at('living'); s.win('N',-10.0,curt='#7a3a1a',open_=.35); s.win('N',-6.7,curt='#7a3a1a',open_=.75); s.wall('E',tv,4.3,d=.30); s.put(rug,-8.0,4.6,PIH,3.0,2.2); s.put(sofa,-8.9,4.3,PIH,2.05,'#6a4a2a'); s.put(armchair,-7.9,6.55,2.5,'#4a5a3a'); s.put(table,-7.5,4.3,PIH,1.1,.55,.42); s.put(glass,-7.45,4.0,0,y=.42,hit=False); s.put(glass,-7.6,4.62,0,y=.42,hit=False); s.put(newspaper,-7.4,4.4,.2,y=.42,hit=False)
    s.put(floorlamp,-9.35,5.75,0,1.6,13.); s.wall('N',bookcase,-8.35,1.25,2.1,.30,4,d=.16); s.wall('W',bookcase,3.0,1.1,2.1,.30,5,d=.16); s.wall('W',picture,9.0,LORD['castle'],.8,y=1.95); s.wall('S',drawers,-5.7,d=.27); s.wall('S',radio,-5.9,y=.955,d=.2,hit=False); s.item('radio',-5.9,1.1,2.05); s.wall('S',plant,-10.9,11,d=.4); s.wall('S',picture,-10.4,LORD['varga'],.7,y=1.9)
    s.npc('sit',-8.85,3.85,PIH,.50,lvl=1,see=1,tv=1); s.npc('sit',-8.85,4.75,PIH,.50,lvl=2,see=1,tv=1); s.loot(-7.55,.42,4.12,.3); s.put(leaf,-11.88,7.39,-PIH,.76,2.4,1.75,-1)
    # --- bedroom
    s.at('bed'); s.win('N',-1.3,1.5,curt='#3a4a6a',open_=.55); s.put(rug,-1.9,5.2,PIH,3.0,2.0); s.wall('W',bed,5.0,1.75,2.05,'#2c3c5a',3,d=1.13); s.wall('W',stand,3.72,d=.24); s.wall('W',stand,6.28,d=.24); s.wall('W',candle,3.72,.17,.024,6.,y=.59,d=.22,hit=False); s.wall('S',wardrobe,-3.55,d=.33); s.wall('S',drawers,.55,d=.27); s.wall('S',mirror,.55,.7,.95,y=1.05)
    s.put(coffin,.55,8.6,PIH,'ajar',.34,'woodd','#7a1420'); s.npc('bed',-3.05,4.62,PIH,.68,lvl=2); s.npc('bed',-3.05,5.42,PIH,.68,lvl=1); s.item('key',-4.12,.62,6.28); s.put(papers,.6,5.6,0,9,5,.5); s.put(chair,-3.7,8.95+.4,2.6); s.wall('E',picture,8.4,LORD['vesper'],.72,y=2.0); s.loot(-4.16,.59,3.58,.2)
    # --- dining room
    s.at('dining'); s.win('N',4.3,curt='#5a1620',open_=.4); s.win('N',7.7,curt='#5a1620',open_=.4); s.put(rug,6.0,6.0,0,4.8,2.9); s.put(table,6.0,6.0,0,3.5,1.15,.76,'woodd','#6a1a20')
    for i,x in enumerate((4.85,5.6,6.4,7.15)): s.put(chair,x,5.15,.04*i,'#5a1620'); s.put(chair,x,6.85,math.pi-.05*i,'#5a1620'); s.put(plate,x,5.62,0,y=.772,hit=False); s.put(plate,x,6.38,0,y=.772,hit=False); s.put(glass,x+.20,5.72,0,y=.772,hit=False) if i!=1 else 0; s.put(glass,x+.18,6.28,0,y=.772,hit=False) if i!=2 else 0
    s.put(chair,3.95,6.0,PIH,'#5a1620'); s.put(chair,8.05,6.0,-PIH,'#5a1620'); s.put(candelabra,5.2,6.0,0,.42,3,3.2,y=.772,hit=False); s.put(candelabra,6.85,6.0,.5,.42,3,3.2,y=.772,hit=False); s.put(chandelier,6,6,0,2.5,h,8,.52,1.6,.6); s.wall('E',drawers,4.2,1.3,.95,.5,d=.28); s.wall('E',candles,4.2,5,.16,8,y=.985,d=.26,hit=False); s.wall('E',picture,8.0,LORD['grigore'],.8,y=2.05); s.wall('S',picture,3.4,LORD['nero'],.85,y=2.0); s.wall('S',picture,8.6,LORD['vesper'],.85,y=2.0); s.wall('W',bookcase,8.3,1.4,2.1,.3,9,d=.17); s.sc('S',4.45); 
    s.npc('sit',5.6,6.80,math.pi,.50,lvl=2,see=1); s.npc('sit',7.15,5.18,0,.50,lvl=2,see=1); s.npc('sit',4.02,6.0,PIH,.50,lvl=3,see=1); s.loot(6.15,.772,5.72,.5); s.loot(7.42,.772,6.2,2.); s.loot(9.62,.985,3.75,-1.2)
    # --- bath
    s.at('bath'); s.win('N',11.75,.95,2.5,1.75,rad=False); s.put(tub,11.75,8.75,PIH); s.npc('tub',11.75,8.75,PIH,.36,lvl=2); s.wall('W',basin,5.2,d=.22); s.wall('W',mirror,5.2,.6,.85,y=1.15); s.wall('W',radiator,7.0,7); s.put(tube_,11.75,5.4,PIH,3.12,1.2,17.,GREEN); s.wall('E',stool,6.3,d=.35); s.loot(13.03,.56,6.3,.2); s.wall('E',cupboard,7.4,.8,.6,.25,y=1.4,d=.13); s.put(shards,11.4,6.6,0,5,14,.4,'#8aa09a'); s.item('shard',11.4,6.6,.6); s.put(fabmat,11.75,7.7,0)
    # --- music room
    s.at('music'); s.win('N',15.0,curt='#3a4a3a',open_=.7); s.win('N',17.6,curt='#3a4a3a',open_=.5); s.wall('E',piano,6.0,d=.34); s.item('piano',17.9,6.0); s.wall('E',stool,6.0,d=1.05,hit=False); s.item('key',18.62,1.24,6.45); s.put(rug,16.0,6.0,PIH,3.,2.2); s.put(standcandle,18.45,4.65,0); s.put(chair,15.0,5.0,PIH,'#3a4a3a'); s.put(chair,14.95,5.8,PIH+.15,'#3a4a3a'); s.put(chair,15.05,6.7,PIH-.1,'#3a4a3a'); s.put(sofa,14.15,8.6-.1,PIH,1.7,'#3a4a3a'); s.wall('E',bookcase,8.7,1.3,2.1,.3,12,d=.17); s.wall('S',picture,14.6,LORD['castle'],.8,y=2.0); s.wall('E',plant,2.6,21,d=.42); s.npc('stand',17.6,8.9,0.1,lvl=2,see=1); s.npc('sit',14.25,8.2,PIH,.50,lvl=1,see=1); s.loot(14.85,.50,5.0,.6)
    # --- porter
    s.at('porter'); s.win('S',-8.3,1.3,curt='#6a5a3a',open_=.5); s.put(table,-9.9,-5.2,PIH,1.5,.75); s.put(tablelamp,-10.1,-4.75,0,.44,15.,y=.76,hit=False); s.put(chair,-9.15,-5.2,-PIH); s.put(newspaper,-9.8,-5.4,1.3,y=.76,hit=False); s.wall('E',picture,-5.4,LORD['keys'],.9,y=1.65); s.item('board',-5.65,1.65,-5.4); s.wall('E',calendar_,-6.6,y=1.7); s.wall('E',ironbed,-3.3,d=1.05) if 0 else 0; s.put(ironbed,-6.2,-3.4,math.pi); s.npc('bed',-6.2,-3.35,math.pi,.60,lvl=1); s.wall('W',bookcase,-8.6,1.2,2.1,.3,31,.7,d=.17); s.wall('S',drawers,-6.5,d=.28); s.wall('S',radio,-6.5,y=.955,d=.2,hit=False); s.item('radio',-6.5,1.1,-9.8); s.wall('W',coatrack,-2.7,'#3a3028',d=.4); s.put(rug,-8.0,-6.2,0,2.4,1.7); s.loot(-9.72,.76,-4.95,1.); s.wall('W',sheet,-3.35,LORD['wanted'],.5,y=1.75)
    # --- laundry with hanging sheets
    s.at('laundry'); s.win('S',-3.4,1.2,2.5,1.6,rad=False); s.win('S',.8,1.2,2.5,1.6,rad=False)
    for j,(z,L) in enumerate(((-3.9,((-3.9,1.9),(-1.55,1.7),(1.35,2.0))),(-5.7,((-3.0,2.0),(-.4,2.0),(1.75,1.6))),(-7.5,((-1.9,2.0),(.35,1.8))))): 
        furn.rope(s,(-5.38,2.16,z),(2.88,2.16,z)); [s.put(sheets,x,z,0,w,1.62,'#b8b2a4' if (i+j)%3 else '#7a2a30',i*7+j,hit=False) for i,(x,w) in enumerate(L)]; s.item('cloth',[[x-w/2,z,x+w/2,z] for x,w in L])
    s.put(bulb,-1.2,-6.6,0,2.5,h,20.,WARM,False); [s.wall('S',washer,x,d=.33) for x in(-4.9,-1.7,-.95)]; s.wall('W',basin,-5.4,d=.24); s.put(basket,-4.7,-4.6,0); s.put(basket,2.2,-4.9,1.); s.put(basket,-2.6,-8.9,2.); s.npc('walk',-2.6,-4.8,0,lvl=1,see=1,path=[[-4.4,-4.8],[2.2,-4.8],[2.2,-6.6],[-4.2,-6.6]]); s.loot(-4.9,.90,-9.62,.1); s.wall('E',shelf,-3.6,1.4,1.9,.42,4,'boxes',3,d=.24)
    # --- store room
    s.at('store'); s.win('S',6.2,1.1,2.6,1.7,rad=False); s.wall('S',boards,6.2,1.1,.9,2,8,y=1.7); s.put(bulb,6.2,-5.6,0,2.45,h,15.,WARM)
    for x,z,a,q in((8.75,-9.4,.1,.66),(8.05,-9.5,0,.6),(8.8,-8.65,-.1,.62),(3.65,-3.2,.15,.62),(3.7,-3.95,-.1,.6)): s.put(crate,x,z,a,q,.52)
    s.put(crate,8.5,-9.35,.3,.6,.5,y=.52,hit=False); s.put(boxc,3.68,-3.3,.3,y=.52,hit=False); [s.put(barrel,x,z,0) for x,z in((4.0,-9.4),(4.7,-9.55),(8.85,-3.0))]; s.wall('E',shelf,-6.3,1.6,1.95,.42,4,'jars',5,d=.25); s.wall('E',shelf,-4.6,1.4,1.95,.42,4,'boxes',6,d=.25); s.put(planks,5.6,-8.6,.4,3); s.item('key',3.7,.545,-3.95); 
    for i,(x,z) in enumerate(((6.9,-9.6),(7.1,-9.4),(6.7,-9.35),(7.25,-9.65))): s.put(bottle,x,z,0,i,.29,hit=False)
    s.item('bottles',6.95,-9.45,.5); s.npc('walk',6.0,-4.0,0,lvl=2,see=1,path=[[4.6,-6.8],[7.6,-6.8],[7.4,-3.2],[4.6,-3.2]]); s.loot(8.8,.89,-3.0,.4)
    # --- staircase
    s.at('stairs'); stairs_up(s,14.3,-10,-1.82); s.put(cage,14.3,-5.4,0,1.7,1.7,6.4); s.win('S',14.3,2.2,5.6,2.5,rad=False); s.sc('W',-3.0,y=2.0,w=8.); s.sc('E',-3.0,y=2.0,w=8.); s.item('up',16.4,-3.2); s.wall('W',plant,-2.6+.0,33,d=.4) if 0 else 0; s.put(boxc,10.2,-2.5,.3); s.put(bulb,14.3,-3.0,0,2.75,6.6,12.,WARM)
    s.items['walk']=[['hall',[[-9.6,0],[17.4,0]]]]; s.npc('walk',4.0,.0,PIH,lvl=2,see=1,path=[[-9.4,.0],[17.6,.0]])
    s.moon=(.42,.56,.72); return s
def frontdoor(k):
    k.bbox(-1.05,1.05,0,3.05,0,.05,'woodd',b=0); 
    for sg in(-1,1): 
        a,b=(.02,.90) if sg>0 else(-.90,-.02); k.bbox(a,b,.02,2.35,.05,.09,'woodv',b=.01); [k.bbox(a+.10,b-.10,y0,y1,.09,.115,'woodv',b=.014) for y0,y1 in((.18,.80),(.92,1.05))]; k.add('glow',[(a+.12,1.18,.093),(b-.12,1.18,.093),(b-.12,2.20,.093),(a+.12,2.20,.093)],[[0,1,2,3]],col='#5a4a78',glow=.35); [k.bbox((a+b)/2-.012,(a+b)/2+.012,1.18,2.20,.09,.105,'iron',b=0),k.bbox(a+.12,b-.12,1.66,1.69,.09,.105,'iron',b=0)]; k.tube([(sg*.10,1.05,.09),(sg*.10,1.05,.15),(sg*.10,1.30,.15),(sg*.10,1.30,.09)],.011,'brass',n=6,bits=WET)
    [k.bbox(x0,x1,0,2.95,0,.10,'woodv',b=.015) for x0,x1 in((-1.12,-.92),(.92,1.12))]; k.bbox(-1.12,1.12,2.38,2.50,0,.11,'wood',b=.01); k.bbox(-1.18,1.18,2.95,3.08,0,.16,'wood',b=.02); k.add('glow',[(-.90,2.52,.055),(.90,2.52,.055),(.90,2.93,.055),(-.90,2.93,.055)],[[0,1,2,3]],col='#5a4a78',glow=.35); [k.bar((x,2.50,.07),(x*1.0,2.95,.07),.012,'iron',n=4) for x in(-.6,-.3,0,.3,.6)]; return []
def calendar_(k): return sheet(k,LORD['cal'],.34)
def fabmat(k): k.add('fab',[(-.5,.012,.32),(.5,.012,.32),(.5,.012,-.32),(-.5,.012,-.32)],[[0,1,2,3]],col='#7a2a2c'); return []
# ================================================================ second storey: the sleeping hall and the blood store
def storey2():
    s=Plan(2); h=3.4; A=s.add_room
    A('hall',-19,19,-1.58,1.58,h,'tilef','plast','oil'); A('sleep1',-7.88,-1.42,1.82,10,h,'plank','papD',None); A('sleep2',-1.18,5.18,1.82,10,h,'plank','plast',None); A('sleep3',5.42,11.88,1.82,10,h,'plank','papB',None); A('varga',-19,-8.12,1.82,10,h,'parq','papA','socle'); A('capes',12.12,19,1.82,10,h,'parq','papD','socle')
    A('blood',1.62,9.38,-10,-1.82,h,'tilef','tilew','tilew',corn=2); A('shop',-5.88,1.38,-10,-1.82,h,'plank','brick',None,corn=0); A('books',-12.38,-6.12,-10,-1.82,h,'parq','papB','socle'); A('stairs',9.62,19,-10,-1.82,h,'cement','plast','oil'); A('up',-19,-12.62,-10,-1.82,6.6,'cement','plast','oil')
    D=s.door; D('sleep1','sleep2',5.9,4.4,2.75,kind='hole',seed=21); D('sleep2','sleep3',5.6,4.6,2.7,kind='hole',seed=22); D('sleep1','hall',-5.2,1.6); D('sleep3','hall',8.6,1.8); D('sleep1','varga',6.2,1.6); D('varga','hall',-13.4,1.5); D('sleep3','capes',5.2,1.5); D('capes','hall',15.6,1.4); D('blood','hall',6.4,1.6); D('blood','shop',-7.4,1.3); D('shop','books',-7.6,1.25); D('books','hall',-9.0,1.5); D('stairs','hall',14.3,3.0,3.0,kind='arch'); D('up','hall',-15.8,3.0,3.0,kind='arch',gate=1)
    # --- corridor, blocked in the middle
    s.at('hall'); s.put(runner,10.2,0,0,17.,1.7); s.put(runner,-10.6,0,0,16.,1.7)
    for sd,x,on in(('N',18.2,1),('S',11.3,1),('N',10.6,0),('N',2.8,1),('S',3.6,0),('S',-7.2,1),('N',-7.4,0),('N',-10.6,1),('S',-12.0,0),('N',-17.6,1),('S',18.2,0)): s.sc(sd,x,lit=bool(on),w=10.)
    s.put(wardrobe,-1.1,.75,.35,1.3,2.15,.62); s.put(sofa,-.5,-.75,1.9,1.9,'#4a3a2a'); s.put(crate,.55,.85,.3); s.put(crate,.5,.2,.8,.6,.5); s.put(crate,.5,.8,-.2,.55,.48,y=.52,hit=False); s.put(planks,-.2,.2,1.2,5,9,2.0,y=.55); s.put(rubble,.4,-.3,0,7,16,1.); s.put(rubble,-1.9,-.6,0,8,12,.8); s.solid.append(('b',-1.7,-1.58,.9,1.58,2.,'hall')); s.item('block',-.4,0)
    s.wall('N',picture,4.8,LORD['varga'],.8,y=1.95); s.wall('N',picture,-3.2,LORD['drac'],.9,y=1.95); s.wall('S',flatdoor,-2.9,4); s.wall('N',flatdoor,12.6,6); s.wall('S',drawers,2.6,d=.27); s.put(candles,2.6,-1.32,0,5,.14,4,y=.955,hit=False); s.wall('E',plant,-.9,3,d=.4); s.wall('E',picture,0.2,LORD['castle'],.9,y=1.9); s.put(shards,4.6,.2,0,3,18,.5); s.item('shard',4.6,.2,.75); s.put(papers,-5.6,.3,0,15,7,.8); s.wall('W',plant,1.0,4,d=.4); s.wall('W',clock,0,y=2.1)
    s.npc('walk',9.0,0,PIH,lvl=2,see=1,path=[[2.2,0],[17.8,0]]); s.npc('walk',-9.0,0,PIH,lvl=2,see=1,path=[[-4.0,0],[-18.0,0]])
    # --- the sleeping hall: three flats knocked into one
    s.at('sleep1'); s.win('N',-6.1,curt='#3a0f16',open_=.5); s.win('N',-3.2,curt='#3a0f16',open_=.25); [s.put(beam,-4.65,z,0,6.4) for z in(3.6,6.2,8.6)]
    coffinrow(s,((-6.5,8.55,0,'off' if 0 else 'ajar',0),(-2.35,8.4,.0,'none',2),(-3.75,8.5,.05,'none',3),(-6.75,3.4,PIH,'lean' if 0 else 'closed',0)))
    s.npc('hang',-5.4,6.2,.4,3.02,lvl=2); s.npc('hang',-3.0,3.6,-.5,3.02,lvl=1); [s.put(lantern,x,z,0,6.,hit=False) for x,z in((-5.2,8.9),(-7.4,5.0))]; s.put(candles,-2.0,2.4,0,6,.24,4); s.loot(-6.75,.955,3.1,.3)
    s.at('sleep2'); s.win('N',.4,curt='#3a0f16',open_=.6); s.win('N',3.5,curt='#3a0f16',open_=.45); [s.put(beam,2.0,z,0,6.3) for z in(3.6,6.2,8.6)]
    coffinrow(s,((-.45,8.5,0,'none',2),(1.0,8.55,0,'off',0),(2.95,8.5,-.04,'none',2),(4.4,8.5,.02,'ajar',0),(1.9,3.0,PIH,'none',3)))
    s.npc('hang',.6,6.2,2.2,3.02,lvl=2); s.npc('hang',3.4,6.2,1.2,3.02,lvl=1); s.npc('hang',4.2,3.6,.2,3.02,lvl=2); [s.put(lantern,x,z,0,6.,hit=False) for x,z in((3.7,7.2),(-.6,2.3),(4.75,2.3))]; s.put(shards,2.1,5.2,0,4,20,.6); s.item('shard',2.1,5.2,.85); s.put(candles,2.2,9.6,0,6,.22,6)
    s.at('sleep3'); s.win('N',7.2,curt='#3a0f16',open_=.4); s.win('N',10.2,curt='#3a0f16',open_=.55); [s.put(beam,8.65,z,0,6.4) for z in(3.6,6.2,8.6)]
    coffinrow(s,((6.3,8.5,0,'none',2),(7.75,8.5,.03,'closed',0),(9.35,8.5,-.03,'none',1),(10.9,8.5,0,'none',2),(6.6,2.95,PIH,'ajar',0)))
    s.npc('hang',7.2,6.2,-.6,3.02,lvl=1); s.npc('hang',10.4,3.6,.9,3.02,lvl=2); [s.put(lantern,x,z,0,6.,hit=False) for x,z in((8.5,9.6),(11.3,4.0),(5.9,7.3))]; s.put(standcandle,11.4,2.4,0); s.loot(7.75,.955,8.3,.2); s.loot(6.9,.95,2.9,1.2)
    # --- Lord Varga's room
    s.at('varga'); s.win('N',-16.8,curt='#5a1018',open_=.5); s.win('N',-13.5,curt='#5a1018',open_=.6); s.win('N',-10.2,curt='#5a1018',open_=.4); s.put(rug,-13.6,6.0,0,4.4,2.9); s.wall('W',bed,6.0,2.1,2.15,'#5a1018',5,d=1.2); [s.put(post,x,z,0) for x in(-18.85,-16.65) for z in(4.86,7.14)]; s.put(canopy,-17.75,6.0,0); s.wall('W',stand,4.45,d=.24); s.wall('W',candle,4.45,.18,.026,6.,y=.59,d=.22,hit=False); s.wall('W',stand,7.6,d=.24)
    s.put(table,-12.4,6.2,0,1.9,.9,.76,'woodd'); s.put(chair,-12.4,7.05,math.pi,'#5a1018'); s.put(tablelamp,-13.05,6.2,0,.44,14.,'#8a3a2a',y=.76,hit=False); s.put(newspaper,-12.2,6.1,.2,y=.76,hit=False); s.item('diary',-12.3,.80,6.25); s.wall('S',bookcase,-17.6,1.4,2.3,.32,41,d=.18); s.wall('S',bookcase,-16.15,1.4,2.3,.32,42,d=.18); s.wall('S',bookcase,-11.2,1.4,2.3,.32,43,d=.18); s.wall('S',picture,-9.3,LORD['varga'],1.15,y=2.05); s.wall('E',picture,3.4,LORD['drac'],1.0,y=2.05); s.put(armchair,-10.0,8.7,-2.4,'#4a1a1c'); s.put(round_table,-9.1,8.0,0,.32,.55); s.loot(-9.1,.55,8.0,.3); s.loot(-12.0,.76,6.42,.8); s.put(chandelier,-13.6,6.0,0,2.45,h,8,.52,1.9,.5); s.wall('E',drawers,9.0,d=.28); s.wall('E',candles,9.0,4,.13,9,y=.955,d=.26,hit=False); s.npc('bed',-17.75,5.5,PIH,.68,lvl=3); s.npc('stand',-11.0,3.2,.4,lvl=2,see=1); s.sc('S',-14.6)
    # --- wardrobe: rows of capes
    s.at('capes'); s.win('N',15.6,1.4,curt='#2a2a3a',open_=.6); [s.put(rack,x,z,0,1.9,11,i+3) for i,(x,z) in enumerate(((13.6,3.6),(17.4,3.7),(14.2,5.6+.9),(17.3,5.8),(13.4,8.6),(17.4,8.0)))]; s.wall('E',mirror,2.6,.8,1.9,True,y=.12); s.wall('W',mirror,8.0-.4,.8,1.9,True,y=.12); s.put(bulb,15.6,4.9,0,2.45,h,14.); s.put(coatrack,18.3,9.3,0); s.put(rug,15.6,7.6,PIH,2.4,1.5); s.put(boxc,12.6,9.5,.2); s.put(boxc,18.4,5.0,.5,.5,.3,.4); s.npc('stand',15.7,8.8,math.pi,lvl=2,see=1); s.loot(12.6,.36,9.5,.4)
    # --- blood store
    s.at('blood'); [s.wall('S',coldcase,x,d=.29) for x in(3.0,4.65,6.3)]; s.wall('E',coldcase,-8.2,d=.29); s.wall('E',shelf,-4.4,1.7,1.95,.42,4,'bags',7,d=.24); s.wall('W',shelf,-3.6,1.6,1.95,.42,4,'bags',8,d=.24); s.put(steeltable,5.0,-5.7,0,2.0,.7); s.put(steeltable,7.0+.3,-6.0,PIH,1.6,.7) if 0 else 0; [s.put(ivstand,x,z,a) for x,z,a in((3.6,-5.0,.2),(6.35,-5.2,1.),(3.7,-6.7,.6),(6.3,-6.5,.1))]; s.put(tube_,3.8,-5.4,PIH,3.1,1.3,20.); s.put(tube_,7.0,-5.4,PIH,3.1,1.3,20.); s.put(tube_,5.4,-8.6,0,3.1,1.3,0.,lit=False)
    for i,x in enumerate((4.3,4.62,4.95,5.4,5.75)): bag(s,x,.842,-5.62+.1*(i%2),.3*i,1.35,True) if i not in(2,) else s.loot(x,.842,-5.6,.5)
    s.loot(9.0,.62+.0,-4.1,-PIH); s.loot(2.0,.62,-3.3,PIH); s.loot(5.6,.842,-5.85,1.4); s.put(crate,8.6,-2.5,.1,.6,.5); s.put(basin_,2.0,-5.6,PIH); s.npc('stand',5.0,-6.6,0,lvl=2,see=1); s.npc('walk',7.9,-6.6,0,lvl=3,see=1,path=[[7.9,-3.0],[7.9,-6.9],[2.7,-7.6],[2.7,-4.4]]); s.wall('N',sheet,3.6,LORD['rules'],.6,y=1.7); s.put(barrel,8.9,-6.4,0) if 0 else 0
    # --- workshop with the crank
    s.at('shop'); s.win('S',-2.2,1.4,2.5,1.2,rad=False); s.wall('S',boards,-2.2,1.4,1.2,2,12,y=1.25); s.wall('E',workbench,-4.6,2.0,d=.37); s.wall('E',tools,-4.6,1.5,y=1.25); s.put(workbench,-2.4,-5.2,.12,2.1); s.put(crank_,-2.1,-5.2,.3,y=.90,hit=False) if 0 else 0; s.item('crank',-2.15,.93,-5.22); s.put(bulb,-2.4,-5.0,0,2.3,h,20.); [s.put(crate,x,z,a,q,.5) for x,z,a,q in((-5.4,-2.5,.1,.62),(-5.35,-3.3,-.1,.6),(-4.7,-2.4,.2,.58),(.8,-9.5,0,.62))]; s.put(crate,-5.35,-2.6,.4,.55,.45,y=.5,hit=False); [s.put(barrel,x,z,0) for x,z in((.95,-8.75),(.35,-9.55))]; s.put(planks,-4.2,-8.9,.2,6,8); s.wall('W',shelf,-5.0,1.6,1.95,.42,4,'boxes',9,d=.24); s.put(rubble,-1.0,-9.0,0,5,12,.7); s.npc('stand',-3.3,-4.1,2.6,lvl=2,see=1); s.loot(.95,.86,-8.75,.3); s.put(coffin,-3.6,-7.3,.5,'none',.34,'woodl','#5a5248') 
    for i,(x,z) in enumerate(((-.2,-3.0),(-.05,-2.8),(-.35,-2.75))): s.put(bottle,x,z,0,i,.29,hit=False)
    s.item('bottles',-.2,-2.85,.45)
    # --- library
    s.at('books'); s.win('S',-9.2,1.4,curt='#2a3a2a',open_=.5)
    for z,x0 in((-4.0,-11.35),(-5.9,-7.2),(-7.9,-11.35)): s.put(bookcase,x0,z,0,1.9,2.25,.32,int(-z*10)); s.put(bookcase,x0,z-.34,math.pi,1.9,2.25,.32,int(-z*10)+1)
    s.wall('W',bookcase,-5.6,1.3,2.25,.32,55,d=.18); s.wall('E',bookcase,-3.4,1.5,2.25,.32,56,d=.18); s.put(table,-9.2,-8.6,0,1.4,.75); s.put(chair,-9.2,-9.3,0,'#3a4a34'); s.put(tablelamp,-8.75,-8.6,0,.44,15.,'#3a6a4a',y=.76,hit=False); s.put(newspaper,-9.3,-8.55,.1,y=.76,hit=False); s.npc('sit',-9.2,-9.28,0,.50,lvl=2,see=1); s.put(rug,-9.2,-5.2,PIH,3.,1.7); s.put(papers,-7.6,-7.6,0,19,8,.7); s.loot(-9.6,.76,-8.75,.6); s.sc('N',-7.4); s.npc('walk',-9.3,-4.9,0,lvl=1,see=1,path=[[-9.3,-2.8],[-9.3,-6.9],[-10.9,-6.9]])
    # --- the staircase we came up, and the one that goes on
    s.at('stairs'); floor_hole(s,'stairs',11.05,13.25,-8.2,-3.82); stairs_down(s,11.05,13.25,-8.2,-3.82); s.win('S',14.3,2.0,2.7,.85,moon=.0); s.sc('E',-3.2,w=8.); s.sc('W',-6.2,w=8.); s.put(cage,15.6,-6.6,0,1.7,1.7,3.35); s.item('start',12.2,-2.7,0.); s.put(plant,18.4,-9.4,0,35); s.put(crate,18.3,-2.6,.2); s.put(boxc,18.3,-2.6,.6,y=.52,hit=False)
    s.at('up'); stairs_up(s,-15.8,-10,-1.82,1.9,1.5); s.win('S',-15.8,1.9,5.6,2.5,rad=False); s.sc('W',-2.7,y=2.,w=8.); s.item('up',-14.1,-3.2); s.item('gate',-13.75,1.25,-1.55) ; s.put(bulb,-15.8,-2.9,0,2.8,6.6,11.)
    s.moon=(-.34,.56,.76); return s
def post(k): k.lathe([(.055,0),(.05,.3),(.035,.36),(.035,1.0),(.05,1.06),(.03,1.12),(.03,2.2),(.05,2.24),(.0001,2.26)],0,0,'woodd',n=8,bits=WET); return []
def canopy(k,w=2.2,d=2.28): # roof and hangings of the bed (local x = world x)
    k.bbox(-w/2-.05,w/2+.05,2.20,2.27,-d/2-.05,d/2+.05,'woodd',b=.01,skipb=False); C='#4a0c14'
    for sg in(-1,1): k.grid(lambda u,v:((u-.5)*w,2.20-.30*(1-v)-.05*abs(sn(u*22))*(1-v),sg*(d/2+.03)),22,2,'fab',both=True,col=C)
    k.grid(lambda u,v:(w/2+.03,2.20-.30*(1-v)-.05*abs(sn(u*22))*(1-v),(.5-u)*d),22,2,'fab',both=True,col=C)
    for x,z in((-w/2+.12,-d/2),(-w/2+.12,d/2),(w/2-.02,-d/2),(w/2-.02,d/2)): k.grid(lambda u,v:(x+.13*cs(6.28*u)*(1-.45*sn(3.1*v)),.25+1.95*v,z+.07*sn(6.28*u)*(1-.45*sn(3.1*v))+.012*sn(u*40)),14,6,'fab',col=C)
    return []
def basin_(k): return basin(k)
# ================================================================ third storey: the Keeper
def storey3():
    s=Plan(3); h=3.4; H=6.6; A=s.add_room
    A('stairs',-19,-12.62,-10,-1.82,h,'cement','plast','oil'); A('hall',-19,-6.12,-1.58,1.58,h,'plank','plast','oil'); A('keys',-19,-6.12,1.82,10,h,'plank','papA','socle'); A('den',-12.38,-6.12,-10,-1.82,h,'plank','papC',None)
    A('great',-5.88,11.88,-10,10,H,'parq','papA','socle',sh=1.15); A('secret',12.12,17.2,-3.2,3.2,3.2,'plank','brick',None,corn=0); A('garden',12.12,19,-10,-3.44,4.8,'cement','plast','oil')
    D=s.door; D('stairs','hall',-15.8,3.0,3.0,kind='arch'); D('hall','keys',-15.6,1.6); D('hall','keys',-8.2,1.6); D('hall','den',-9.3,1.3); D('hall','great',0,2.3,2.9,gate=2); D('great','secret',0,1.35,2.35,gate=3); D('great','garden',-6.8,2.6,3.2,kind='arch')
    s.at('stairs'); floor_hole(s,'stairs',-18.6,-16.6,-8.2,-3.82); stairs_down(s,-18.6,-16.6,-8.2,-3.82); s.win('S',-14.6,1.5,2.7,.85); s.sc('E',-4.6,w=8.); s.item('start',-17.6,-2.7,0.); s.put(crate,-13.1,-9.4,.1); s.put(crate,-13.2,-8.7,.3); s.put(boxc,-13.1,-9.3,.4,y=.52,hit=False); s.wall('E',plant,-2.4,41,d=.4)
    s.at('hall'); s.put(runner,-12.4,0,0,12.6,1.7); s.sc('N',-17.8,w=9.); s.sc('S',-7.4,w=9.); s.sc('N',-11.9,lit=False); s.sc('E',1.32,w=6.) if 0 else 0; s.wall('N',picture,-12.9,LORD['varga'],.8,y=1.95); s.wall('S',sheet,-11.4,LORD['rules'],.62,y=1.7); s.wall('W',picture,0,LORD['castle'],.9,y=1.95); s.npc('walk',-12.0,0,PIH,lvl=3,see=1,path=[[-17.8,0],[-7.0,0]]); s.wall('N',drawers,-10.4,d=.27); s.wall('N',candles,-10.4,5,.14,14,y=.955,d=.26,hit=False)
    # --- the room of the hanging keys: whoever brushes against them wakes the house
    s.at('keys'); s.win('N',-16.6,curt='#5a3a1a',open_=.4); s.win('N',-12.6,curt='#5a3a1a',open_=.55); s.win('N',-8.8,curt='#5a3a1a',open_=.4)
    for i,(x,z,w,d,n) in enumerate(((-13.4,3.1,1.5,1.9,9),(-11.2,5.6,1.6,1.6,9),(-14.2,6.6,1.6,1.5,9),(-9.0,6.9,1.7,1.6,9),(-11.6,8.6,1.7,1.4,8),(-17.3,6.0,1.5,1.7,8))): s.put(hangkeys,x,z,0,n,w,d,h,i+3,hit=False); s.item('chime',x,z,max(w,d)*.5)
    s.wall('E',keywall,4.4+.8,1.7,2.0,4,y=.7); s.wall('S',drawers,-11.9,d=.28); s.wall('S',tablelamp,-11.9,.42,12.,y=.955,d=.26,hit=False); s.put(table,-17.6,8.6,.1,1.4,.7); s.loot(-17.6,.76,8.6,.4); s.put(standcandle,-15.6,9.3,0); s.put(standcandle,-7.0,9.2,0); s.npc('stand',-16.2,8.4,2.4,lvl=2,see=1); s.npc('sit',-10.2,2.55,0.,.50,lvl=2,see=1); s.put(chair,-10.2,2.5,0.,'#4a2a1a'); s.loot(-11.5,.955,2.05,.2); s.wall('W',bookcase,3.4,1.3,2.1,.3,61,d=.17)
    # --- the Keeper's own room
    s.at('den'); s.win('S',-9.2,1.3,curt='#4a4a2a',open_=.5); s.put(ironbed,-11.7,-8.7,0,4); s.wall('E',keywall,-6.2,1.8,2.1,9,y=.6); s.put(table,-8.6,-5.6,PIH,1.3,.8); s.put(chair,-9.3,-5.6,PIH); s.put(tablelamp,-8.6,-5.2,0,.42,12.,'#7a5a3a',y=.76,hit=False); s.wall('W',wardrobe,-5.2,d=.33); s.wall('S',drawers,-7.2,d=.28); s.wall('S',radio,-7.2,y=.955,d=.2,hit=False); s.item('radio',-7.2,1.1,-9.8); s.loot(-8.5,.76,-5.9,.3); s.loot(-11.7,.62,-8.0,.9); s.wall('W',picture,-3.2,LORD['drac'],.8,y=1.95); s.wall('N',calendar_,-11.3,y=1.7); s.put(rug,-9.4,-7.2,0,2.4,1.6); s.npc('bed',-11.7,-8.65,0.,.60,lvl=3)
    # --- the great hall
    s.at('great'); 
    for x in(-1.6,3.0,7.6):
        for z in(-5.6,5.6): s.put(pillar,x,z,0,H,.36); [s.put(sconce,x+dx,z+dz,a,8.,y=2.25,hit=False) for dx,dz,a in(((0,.42,0.),) if z<0 else ((0,-.42,math.pi),))]
    for x in(-3.9,.7,5.3,9.7): s.win('S',x,1.6,5.4,1.9,rad=False); 
    for x in(-3.9,.7,5.3,9.7): s.win('N',x,1.6,5.4,1.9,curt=None,rad=False)
    s.put(runner,1.4,0,0,12.6,1.9); s.put(rug,9.4,0,PIH,4.2,2.9); s.put(throne,10.6,0,-PIH); s.item('boss',9.2,0,-PIH); s.put(chandelier,.7,0,0,3.7,H,10,.85,3.4,1.); s.put(chandelier,6.4,0,0,3.7,H,10,.85,3.4,.8); s.wall('W',keywall,-6.2,3.2,2.6,21,y=.5); s.wall('W',keywall,6.2,3.2,2.6,22,y=.5); s.wall('E',picture,3.4,LORD['nero'],1.1,y=2.3); s.wall('E',picture,5.2,LORD['vesper'],1.1,y=2.3); s.wall('E',picture,7.0,LORD['grigore'],1.1,y=2.3); s.wall('E',picture,8.8,LORD['varga'],1.1,y=2.3); s.wall('E',picture,-3.2,LORD['drac'],1.3,y=2.4)
    [s.put(standcandle,x,z,0,1.45,5.) for x,z in((11.3,2.0),(11.3,-2.0),(-5.3,1.9),(-5.3,-1.9))]; s.wall('N',bookcase,-1.6,2.2,3.0,.36,71,d=.2); s.wall('N',bookcase,7.5,2.2,3.0,.36,72,d=.2); s.wall('S',bookcase,-1.6,2.2,3.0,.36,73,d=.2); s.wall('S',bookcase,3.0,2.2,3.0,.36,74,d=.2); s.put(crate,-5.2,9.4,.1); s.put(crate,-5.2,8.7,-.1); s.put(boxc,-5.2,9.4,.4,y=.52,hit=False); s.put(barrel,11.2,9.3,0); s.loot(11.2,.86,9.3,.2); s.loot(-5.2,.52,8.7,.7); s.put(table,3.0,9.2,0,1.8,.8); s.loot(3.2,.76,9.2,1.); s.put(candles,2.5,9.2,0,5,.16,33,y=.76,hit=False)
    # --- behind his chair: the hidden room with the plan
    s.at('secret'); s.put(table,16.2,0,PIH,1.7,.8); s.wall('E',plan_,0.,y=1.72); s.item('clue',16.85,1.72,0.); s.wall('E',picture,-1.75,LORD['torn'],.95,y=1.75); s.put(candles,16.25,.62,0,5,.15,51,y=.76,hit=False); s.put(candles,16.25,-.62,0,5,.15,52,y=.76,hit=False); s.wall('N',bookcase,14.4,1.5,2.1,.3,81,d=.17); s.wall('S',shelf,14.6,1.6,1.95,.42,4,'bags',82,d=.24); s.loot(15.4,.62,-2.96,.1); s.put(crate,16.6,2.7,.1); s.put(papers,14.2,.4,0,83,9,.9); s.wall('E',picture,1.75,LORD['drac'],.8,y=1.75); s.put(rug,14.6,0,0,2.2,1.5)
    # --- winter garden: the way out
    s.at('garden')
    for z in(-8.9,-6.7,-4.5): s.door('garden',None,z,1.75,4.0,.12,'win',side='E')
    s.win('S',15.6,2.2,4.0,.6,rad=False); [s.put(plant,x,z,0,int(x*9+z*3)%50,1.6) for x,z in((13.0,-9.3),(14.0,-9.4),(12.7,-3.9),(18.4,-3.8),(17.9,-9.5),(12.7,-8.3))]; s.put(round_table,15.0,-4.6,0,.45); s.put(chair,15.9,-4.7,-PIH); s.item('exit',18.7,-6.7); s.put(rubble,16.4,-8.9,0,91,10,.6); s.sc('N',16.8,w=7.); s.put(shards,17.4,-5.4,0,92,14,.4); s.item('shard',17.4,-5.4,.5)
    s.moon=(.66,.50,-.56); return s
def plan_(k): k.bbox(-.62,.62,-.62,.62,0,.02,'woodl',b=.004,skipb=False); lay,px=LORD['plan']; k.pic(-.56,.56,-.56,.56,.024,lay,px); return []
def crank_(k): return crank(k,.8)
