p='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/veh/cc/shoe.cpp'; t=open(p).read()
def sub(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]); t=t.replace(a,b)
sub("HOOF=RGB(150,136,116)","HOOF=RGB(124,110,90)")
sub("k=mix(k,RGB(150,132,112),.45f*ss(.52f,.75f,n2));","{ float st=fbm(V(s*3.f,u*26.f+y_s(p.y),2.f)),sp=fbm(p*17.f); k=mix(k,RGB(74,62,52),.55f*ss(.50f,.74f,st)); k=mix(k,RGB(168,152,126),.40f*ss(.56f,.74f,n2)); k=mix(k,RGB(60,50,44),.65f*ss(.63f,.72f,sp)); float ed=ss(.045f,.0f,fabsf(s-(1.12f+1.60f*(u+.048f)))*.55f); k=mix(k,RGB(66,56,48),ed*.6f); }")
sub("static inline bool y_in(float y){return y>.14f;}","static inline bool y_in(float y){return y>.14f;}\nstatic inline float y_s(float y){return -y*18.f;}")
open(p,'w').write(t); print('ok')
