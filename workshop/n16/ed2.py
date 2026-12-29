p='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/veh/cc/needle.cpp'; t=open(p).read()
def sub(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]); t=t.replace(a,b)
sub("{3.00f,.000f,.021f,.020f,.35f,.15f,-.15f,.35f},{2.55f,.002f,.044f,.040f,.35f,.15f,-.15f,.35f},{2.10f,.006f,.074f,.064f,.35f,.15f,-.15f,.35f},{1.70f,.012f,.118f,.092f,","{3.00f,.000f,.026f,.025f,.35f,.15f,-.15f,.35f},{2.55f,.002f,.055f,.050f,.35f,.15f,-.15f,.35f},{2.10f,.006f,.090f,.076f,.35f,.15f,-.15f,.35f},{1.70f,.012f,.130f,.100f,")
sub("float gu=cone(q,V(.505f,.000f,.46f),V(.468f,-.018f,1.00f),.045f,.062f); d=smin(d,gu,.045f); d=smax(d,-ell(q,V(.466f,-.018f,1.055f),V(.045f,.045f,.120f)),.016f);","float gt; float gu=bez(q,V(.520f,.004f,.30f),V(.500f,-.006f,.72f),V(.470f,-.018f,1.06f),.036f,.046f,&gt,8)-.012f*ss(.80f,1.f,gt); d=smin(d,gu,.050f); d=smax(d,-ell(q,V(.468f,-.018f,1.105f),V(.037f,.037f,.150f)),.014f);")
sub("A.add(HORN,cone(q,V(.466f,-.018f,.92f),V(.452f,-.022f,1.46f),.0165f,.0020f)); A.add(GLOW,torus(q,V(.466f,-.018f,.965f),V(0,0,1),.026f,.0065f));","A.add(HORN,cone(q,V(.468f,-.018f,.96f),V(.452f,-.022f,1.52f),.0165f,.0020f)); A.add(GLOW,torus(q,V(.468f,-.018f,1.012f),V(0,0,1),.026f,.0065f));")
sub("static V PALE=RGB(158,178,168),GREY=RGB(92,88,120),VIO=RGB(40,22,58),WEBC=RGB(84,80,108);","static V PALE=RGB(136,166,156),GREY=RGB(82,78,112),VIO=RGB(38,20,56),WEBC=RGB(80,74,106);")
open(p,'w').write(t); print('ok')
