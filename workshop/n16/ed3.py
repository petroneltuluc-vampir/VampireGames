p='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/veh/cc/needle.cpp'; t=open(p).read()
def sub(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]); t=t.replace(a,b)
# a bone ring that holds the engine and the claws; the shell of the seat grows out of the hull
sub("d=smax(d,-bowl(p),.020f); ","{ V o=p-EC; if(len(o)<.8f) d=smin(d,torus(o,V(0,0,.165f),V(0,0,1),.262f,.058f),.075f); } d=smax(d,-bowl(p),.020f); d=smin(d,seatback(p),.050f); ")
sub("{ float e=len(p-EC)-ER-.012f; if(e<.2f) d=smax(d,-e,.012f); } // room for the engine","{ float e=len(p-EC)-ER-.010f; if(e<.2f) d=smax(d,-e,.008f); } // room for the engine")
i=t.index("A.add(BONE,box(V(o.x*(wd-.04f)"); j=t.index(";",i)+1; t=t[:i]+t[j:]
sub("static float eye(V q){","static float seatback(V p){ V o=rX(p-V(0,.350f,-.612f),.30f); float wd=.96f+.5f*max(0.f,o.y)+5.f*max(0.f,o.y-.10f)*max(0.f,o.y-.10f); return box(V(o.x*wd,o.y,o.z-.5f*o.x*o.x),V(0,-.04f,-.050f),V(.186f,.232f,.030f),.028f); }\nstatic float eye(V q){")
sub("static const Tube F3({V(.400f,.060f,-.98f),","static const Tube F3({V(.270f,.080f,-.86f),V(.430f,.055f,-1.03f),")
open(p,'w').write(t)
p='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/veh/py/v_needle.py'; t=open(p).read()
sub("parts('needle',M=mats());","P=parts('needle',M=mats());"); sub("    for p,e in(((0,.10,-1.95),7)","    L=[l for l in bpy.context.scene.objects if l.type=='LIGHT']; noglare(P['gem'],keep=[l.name for l in L[-3:]])\n    for p,e in(((0,.10,-1.95),7)")
open(p,'w').write(t); print('ok')
