p='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/veh/cc/shoe.cpp'; t=open(p).read()
def sub(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]); t=t.replace(a,b)
sub("k=mix(k,RGB(60,50,44),.65f*ss(.63f,.72f,sp));","k=mix(k,RGB(78,66,56),.34f*ss(.60f,.74f,sp));")
# the inner wall: narrower, cut into pieces, with a bronze edge and bolts on top
sub("float bd=ext(max(fabsf(u+.198f)-.040f,fabsf(y-.018f)-.098f),en,.012f); if(bd<.2f){","float bd=ext(max(fabsf(u+.206f)-.032f,fabsf(y-.018f)-.098f),en,.012f); if(bd<.2f){ if(fine) bd+=.013f*bump(.0045f,.006f,per(s-.0705f,.141f))*(y>.095f||fabsf(y-.018f)>.060f); if(fine) A.add(BRASS,ell(V(per(s,.141f),y-.115f,u+.206f),V(),V(.0105f,.0065f,.0105f))+((s>2.22f)?1.f:0.f)); A.add(TRIM,ext(max(fabsf(u+.170f)-.0085f,fabsf(y-.112f)-.012f),en,.004f));")
open(p,'w').write(t); print('ok')
