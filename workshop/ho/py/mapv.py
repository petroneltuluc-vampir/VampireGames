# a look at the plan from above, with everything nobody can walk through
import sys; no=int(sys.argv[1]); from plan import *; from PIL import Image,ImageDraw
s=[storey1,storey2,storey3][no-1](); s.build(); q=44; W,H=int(40*q),int(21.5*q); im=Image.new('RGB',(W,H),(20,16,24)); d=ImageDraw.Draw(im); P=lambda x,z:((x+20)*q,(z+10.75)*q)
for r in s.R.values(): d.rectangle([*P(r.x0,r.z0),*P(r.x1,r.z1)],fill=(92,78,72)); 
for w in s.walls: d.rectangle([*P(w[0],w[1]),*P(w[2],w[3])],fill=(220,210,190))
for b in s.solid:
    if b[0]=='b': d.rectangle([*P(b[1],b[2]),*P(b[3],b[4])],fill=(150,110,70) if b[5]<1.3 else (190,120,60),outline=(40,20,10))
    else: d.ellipse([*P(b[1]-b[3],b[2]-b[3]),*P(b[1]+b[3],b[2]+b[3])],fill=(150,110,70) if b[4]<1.3 else (190,120,60),outline=(40,20,10))
for w in s.wins: a=(w['p'],w['u0'],w['p'],w['u1']) if w['ax']=='x' else (w['u0'],w['p'],w['u1'],w['p']); d.line([*P(a[0],a[1]),*P(a[2],a[3])],fill=(120,170,255),width=7)
for L in s.lights: x,y,z=L['p']; d.ellipse([P(x,z)[0]-4,P(x,z)[1]-4,P(x,z)[0]+4,P(x,z)[1]+4],fill=(255,220,90))
C=dict(bag=(255,40,60),key=(255,230,0),shard=(120,220,220),board=(255,255,255),radio=(120,255,120),crank=(255,230,0),clue=(255,230,0),start=(80,255,80),up=(80,255,80),chime=(120,220,220),bottles=(120,220,220),boss=(255,0,255),exit=(80,255,80),gate=(255,230,0),diary=(255,255,255),piano=(120,255,120))
for k,L in s.items.items():
    if k in('npc','cloth','walk','block'): continue
    for v in L:
        n=[a for a in v[1:] if not isinstance(a,(str,list))]; x,z=(n[0],n[2]) if k in('bag','key','radio','board','crank','clue','gate','diary') else (n[0],n[1]); a,b=P(x,z); r=5 if k not in('shard','chime') else n[2]*q
        d.ellipse([a-r,b-r,a+r,b+r],outline=C.get(k,(255,255,255)),fill=C.get(k,(255,255,255)) if r==5 else None); d.text((a+6,b-6),k,fill=C.get(k,(255,255,255)))
for n in s.items['npc']:
    a,b=P(n['x'],n['z']); d.ellipse([a-7,b-7,a+7,b+7],fill=(200,60,220)); d.line([a,b,a+18*math.sin(n['ry']),b+18*math.cos(n['ry'])],fill=(255,160,255),width=3); d.text((a+8,b+4),n['pose']+str(n['lvl']),fill=(255,190,255))
    if 'path' in n: d.line([c for p in n['path'] for c in P(*p)],fill=(200,60,220),width=1)
for r in s.R.values(): d.text(P(r.x0+.2,r.z0+.2),r.n,fill=(255,255,255))
im.save(S+f'ho/s/map{no}.png'); t={}
for p in s.P: t[p['room']]=t.get(p['room'],0)+sum(len(f)-2 for f in p['F'])
print(no,'triangles',sum(t.values()),t,'lights',len(s.lights),'flames',len(s.flames),'npc',len(s.items['npc']),'bags',len(s.items['bag']))
