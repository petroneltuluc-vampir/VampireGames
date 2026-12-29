p='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/veh/cc/heavy.cpp'; t=open(p).read()
def sub(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]); t=t.replace(a,b)
# a clear gap in front of the big plates, where the tubes can be seen
sub("static const float PA[]={-.13f,.035f,-.13f,.860f,-.32f,.985f,-1.08f,.985f,","static const float PA[]={-.36f,.035f,-.36f,.875f,-.53f,.985f,-1.10f,.985f,")
sub("static const float PB[]={.125f,.175f,.125f,.955f,.200f,.985f,","static const float PB[]={.105f,.175f,.105f,.955f,.180f,.985f,")
sub("float bx=ext(max(fabsf(z+.665f)-.205f,fabsf(w-.690f)-.150f)","float bx=ext(max(fabsf(z+.735f)-.205f,fabsf(w-.690f)-.150f)")
sub("float v=vent(z,w,-.665f,.690f,.090f,6,.052f);","float v=vent(z,w,-.735f,.690f,.090f,6,.052f);")
sub("float b3=ext(max(fabsf(z+.42f)-.17f,fabsf(w-.185f)-.075f)","float b3=ext(max(fabsf(z+.66f)-.17f,fabsf(w-.185f)-.075f)")
sub("e2=max(fabsf(z+.665f)-.205f,fabsf(w-.690f)-.150f); a2=fabsf(z+.665f)-.205f>","e2=max(fabsf(z+.735f)-.205f,fabsf(w-.690f)-.150f); a2=fabsf(z+.735f)-.205f>")
sub("if(z>-.90f&&z<-.43f&&w>.525f&&w<.855f&&h>.045f)","if(z>-.97f&&z<-.50f&&w>.525f&&w<.855f&&h>.045f)")
sub("float zz=z+.42f;","float zz=z+.66f;"); sub("else if(z<0) red=max(red,z+.180f);","else if(z<0) red=max(red,z+.410f);")
sub("max(.175f-z,z-.735f)","max(.155f-z,z-.735f)")
# the tubes: thicker, with a pipe for cooling beside them
sub("k?.0285f:.0300f,.006f));","k?.0350f:.0375f,.006f)); { V cc=a+V(.052f,.022f,0),dd=V(cc.x,cc.y,k?.10f:.10f); A.add(BRASS,cyl(q,cc,dd,.0125f,.003f)); }")
sub("A.add(DARK,ext(r-.045f,fabsf(z-.900f)-.052f,.008f)); A.add(DARK,ext(r-.045f,fabsf(z+.000f)-.052f,.008f)); A.add(BRASS,ext(r-.041f,fabsf(z-.900f)-.066f,.004f)); A.add(BRASS,ext(r-.041f,fabsf(z)-.066f,.004f));","for(float zz:{.900f,-.300f}){ A.add(DARK,ext(r-.056f,fabsf(z-zz)-.050f,.008f)); A.add(BRASS,ext(r-.050f,fabsf(z-zz)-.064f,.004f)); } { float sl=ext(r-.047f,fabsf(z+.105f)-.070f,.006f); if(fine) sl=max(sl,-max(fabsf(per(z+.105f,.034f))-.0085f,.040f-r)); A.add(DARK,sl); }")
sub("static V WH=RGB(176,170,156),RE=RGB(128,20,20),ORA=RGB(224,104,20),GU=RGB(66,70,72),ST=RGB(158,158,160);","static V WH=RGB(150,145,130),RE=RGB(92,15,17),ORA=RGB(196,88,18),GU=RGB(58,62,62),ST=RGB(182,182,184);")
# old paint: runs of dirt down the slope, scratches along the ship, soot behind
sub("    // small print","    { float st=fbm(V(z*16.f,w*2.2f,3.f+p.x*0)),sc=fbm(V(z*2.4f,w*46.f,9.f)),sp=fbm(V(z*7.f,w*7.f,1.f)); k=k*mixf(1.f,.62f,.85f*ss(.50f,.74f,st)*ss(.05f,.8f,w)); k=mix(k,RGB(92,86,76),.55f*ss(.60f,.72f,sc)*ss(.42f,.62f,sp)); k=mix(k,RGB(52,48,44),.60f*ss(.60f,.72f,fbm(V(z*13.f,w*13.f,5.f)))*ss(.40f,.60f,sp)); k=k*mixf(1.f,.55f,.8f*ss(-1.55f,-2.35f,z)*ss(.35f,.65f,n2)); }\n    // small print")
open(p,'w').write(t)
p='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/veh/py/v_heavy.py'; t=open(p).read()
sub("vmats.paint('paint',wear=1.15,flake=.05,coat=.45,rough=.40,metalfl=.05,dirt=1.)","vmats.paint('paint',wear=1.35,flake=.0,coat=.10,rough=.56,metalfl=.0,dirt=1.15)")
sub("vmats.paint('skin',wear=1.0,flake=.1,coat=.25,rough=.42,metalfl=.3)","vmats.paint('skin',wear=1.2,flake=.05,coat=.10,rough=.48,metalfl=.35)")
open(p,'w').write(t); print('ok')
