p='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/veh/cc/shoe.cpp'; t=open(p).read()
def sub(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]); t=t.replace(a,b)
sub("Y[]={.168f,.160f,.112f,.056f,.030f,.022f}; return tab(s,X,Y,6); }","Y[]={.136f,.136f,.100f,.052f,.026f,.016f}; return tab(s,X,Y,6); }")
# the leaves: closed near the bow with thin lines of light, overlapping like feathers behind
i=t.index("static float leaf(int i"); j=t.index("\n",i)
t=t[:i]+"""static float leaf(int i,float s,float u,float y){ float w=lw(s),L=leafEnd(i),e=cl((s-L+.62f)/.62f); float ui=(i-3)*w+.034f*e*e; float gap=mixf(.0046f,-.0065f,ss(2.05f,3.0f,s)); float hw=(w*.5f-gap)*sqrtf(max(0.f,1-e*e)); hw=max(hw,FAT*.7f*(s<L)); float W=3.5f*w+.026f; float ar=sqrtf(max(.02f,1-u*u/(W*W))); float fl=ss(1.9f,3.0f,s); float H=topH(s)*mixf(ar,1.f,fl); H=max(H*(1-.35f*e),FAT*.8f); float tl=.46f*ss(1.9f,3.0f,s); float du=u-ui; float d=ext(fabsf(du)-hw,fabsf(y-midY(s)-tl*du+.10f*fl*du*du/w)-H,.0055f); return max(d,(s-L)*.7f); }"""+t[j:]
i=t.index("static float core(float s"); j=t.index("\n",i)
t=t[:i]+"""static float core(float s,float u,float y,float grow){ float w=lw(s),W=(3.5f*w-.012f)*(1-.55f*ss(2.2f,3.0f,s))+grow,ar=sqrtf(max(.0f,1-u*u/(W*W))); float H=max(topH(s)*mixf(ar,1.f,ss(1.9f,3.0f,s))-.030f-.012f*ss(2.2f,2.8f,s),.004f)+grow; return max(ext(fabsf(u)-W,fabsf(y-midY(s))-H,.004f)*.8f,(s-2.95f)*.8f); }"""+t[j:]
# the plate: hard bevelled armour in three pieces on each side
i=t.index("static float plate(float s"); j=t.index("\n",i)
t=t[:i]+"""static const float PLT[]={-.048f,.188f,.100f,.186f,.214f,.104f,.268f,-.006f,.238f,-.104f,.208f,-.104f,.236f,-.004f,.190f,.088f,.090f,.158f,-.048f,.160f};
static float plate(float s,float u,float y,float*pr=0){ float e=sdPoly(u,y,PLT,10)-.0f; if(pr)*pr=e; float d=e; d=smax(d,(s-(1.12f+1.60f*(u+.048f)))*.55f,.008f); float g=1e9; for(float k:{.415f,.885f}) g=min(g,fabsf(s-k-.42f*(u-.03f))-.0075f); return smax(d,-g,.006f); }"""+t[j:]
sub("pl+=.012f*g; pl+=.010f*max(bump(.004f,.005f,s-.445f-.25f*(u-.06f)),bump(.004f,.005f,s-.905f-.25f*(u-.06f))); pl+=.008f*bump(.0035f,.005f,u+.040f)*(s<1.05f); }","pl+=.012f*g; pl+=.007f*bump(.0035f,.005f,u-.128f-.02f*sinf(s*9.f))*(y>.08f); pl+=.008f*bump(.0035f,.005f,y+.040f)*(u>.2f); pl+=.007f*bump(.0035f,.005f,s-.655f)*(y<.17f||u>.13f); }")
sub("ss(.028f,.017f,fabsf(u-.062f))","ss(.028f,.020f,fabsf(u-.040f))"); sub("max(fabsf(s-n)-.046f,fabsf(u-.062f)-.0165f)","max(fabsf(s-n)-.046f,fabsf(u-.040f)-.0150f)")
sub("A.add(GLOW,max(nh-.012f,fabsf(pr+.034f)-.009f)); }","A.add(GLOW,ext(nh-.006f,fabsf(y-.158f)-.006f,.002f)); }")
i=t.index("          if(fine&&fabsf(pr)<.05f&&y>-.05f)"); j=t.index("\n",i); t=t[:i]+"          if(fine&&u>.10f&&u<.27f&&fabsf(pl)<.04f){ V b(0,0,0); float along=per(s,.1175f); for(float k:{.0f,1.f}){ float uu=mixf(.150f,.254f,k),yy=mixf(.1545f,.030f,k); A.add(STEEL,ell(V(along,(u-uu)*.62f+(y-yy)*.78f,(u-uu)*.78f-(y-yy)*.62f),V(),V(.0088f,.0062f,.0088f))+((s>1.2f+.35f*k)?1.f:0.f)); } } } }"+t[j:]
sub("if(s>.95f) A.add(GLOW,max(core(s,u,y,.0135f),.98f-s));","A.add(GLOW,max(core(s,u,y,.0085f),max(.10f-s,s-2.75f)));")
# the keystone: smaller, bronze with a lamp
i=t.index("    // the keystone in front"); j=t.index("    // two ring throwers"); t=t[:i]+"""    // the keystone in front
    if(in(q,V(0,-.14f,1.25f),V(.13f,.30f,1.85f))){ float hh=.212f-1.7f*max(0.f,z-1.560f)*max(0.f,z-1.560f)-.55f*max(0.f,z-1.66f); float ky=sdPoly(x,z,(const float[]){0,1.375f,.044f,1.410f,.060f,1.600f,.034f,1.762f,0,1.800f,-.01f,1.800f,-.01f,1.375f},7); A.add(TRIM,smax(ext(ky,max(y-hh,-.12f-y),.010f),-ext(max(x-.0185f,fabsf(z-1.50f)-.085f),fabsf(y-hh)-.014f,.003f),.004f)); A.add(GLOW,ext(max(x-.0165f,fabsf(z-1.50f)-.083f),fabsf(y-hh+.011f)-.005f,.002f)); }
"""+t[j:]
# the ring throwers: round openings flush with the armour
i=t.index("    if(in(q,V(.44f,-.24f,1.0f)"); j=t.index("\n",i); t=t[:i]+"""    if(in(q,V(.44f,-.20f,1.3f),V(.78f,.14f,1.85f))){ V c=rY(q-V(.600f,-.006f,1.615f),.40f); float r=sqrtf(c.x*c.x+c.y*c.y); float hole=ext(r-.076f,fabsf(c.z)-.13f,.004f); A.cut(PAINT,hole,.004f); A.cut(TRIM,hole,.004f); A.add(DARK,ext(max(fabsf(r-.074f)-.012f,-1.f),fabsf(c.z+.045f)-.055f,.004f)); A.add(BRASS,torus(c,V(0,0,.010f),V(0,0,1),.079f,.0125f)); A.add(DARK,cyl(c,V(0,0,-.10f),V(0,0,-.070f),.074f,.004f)); A.add(GLOW,torus(c,V(0,0,-.040f),V(0,0,1),.049f,.0095f)); A.add(BRASS,torus(c,V(0,0,-.052f),V(0,0,1),.027f,.008f)); A.add(STEEL,ell(c,V(0,0,-.050f),V(.014f,.014f,.040f))); }"""+t[j:]
# a low seat, shaped to the back
i=t.index("      // the seat"); j=t.index("      // the column with the handles"); t=t[:i]+"""      // the seat: a low shell
      if(in(q,V(0,-.02f,-.25f),V(.27f,.62f,.55f))){ A.add(STEEL,frus(p,V(0,-.01f,.205f),V(0,.115f,.190f),.125f,.080f,.012f)); float lift=.55f*x*x; V c=p-V(0,.158f+lift+.16f*max(0.f,z-.30f)*max(0.f,z-.30f),.200f); float sd=box(c,V(),V(.205f-.05f*ss(.05f,.25f,c.z),.040f,.225f),.040f); float g1=max(ss(.012f,.003f,fabsf(per(c.z,.078f)))*(x<.140f),ss(.011f,.003f,fabsf(x-.140f)))*(c.y>.0f); A.add(LEATHER,sd+(fine?.012f*g1:0)); V b=rX(p-V(0,.320f,-.055f),.34f); float wd=1.f+5.5f*max(0.f,b.y+.02f)*max(0.f,b.y+.02f); V bb(b.x*wd,b.y,b.z-.95f*b.x*b.x); float bk=box(bb,V(),V(.200f,.175f,.036f),.035f); float g2=max(ss(.012f,.003f,fabsf(per(bb.y,.078f)))*(fabsf(bb.x)<.132f),ss(.011f,.003f,fabsf(fabsf(bb.x)-.132f)))*(bb.z>0); A.add(LEATHER,bk+(fine?.012f*g2:0)); float sh=box(bb,V(0,-.01f,-.042f),V(.215f,.190f,.022f),.021f); if(fine) sh=smax(sh,-ext(max(fabsf(per(bb.y,.052f))-.0095f,max(fabsf(bb.x)-.085f,fabsf(bb.y)-.105f)),fabsf(bb.z+.064f)-.014f,.003f),.003f); A.add(TRIM,sh); A.add(BRASS,cone(p,V(0,.09f,.02f),V(0,.20f,-.085f),.030f,.028f)); if(fine) for(int k=0;k<2;k++) A.add(BRASS,hexbolt(V(fabsf(bb.x),bb.y,bb.z),V(.150f,-.13f+.24f*k,-.063f),V(0,0,-1),.015f,.010f)); }
"""+t[j:]
sub("static V BRZ=RGB(120,86,58),HOOF=RGB(206,192,170)","static V BRZ=RGB(122,88,60),HOOF=RGB(150,136,116)")
sub("if(fabsf(u-.062f)<.026f&&s>.18f&&s<1.16f) k=k*.62f;","if(y_in(p.y)&&fabsf(u-.040f)<.026f&&s>.18f&&s<1.16f) k=k*.55f; k=k*mixf(.86f,1.06f,hi3((int)floorf((s+.42f*(.03f-u))/.47f+.12f),2,1,p.x>0));")
sub("static V sPaint(int m,V p,V c){","static inline bool y_in(float y){return y>.14f;}\nstatic V sPaint(int m,V p,V c){")
sub("if(m==LEATHER) return RGB(112,52,26)","if(m==LEATHER) return RGB(74,38,24)")
sub("float hh=.074f;","float hh=.082f;")
open(p,'w').write(t)
p='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/veh/py/v_shoe.py'; t=open(p).read()
sub("vmats.glow('glow',7.,.22)","vmats.glow('glow',3.2,.12)"); sub("under=(.10,.075,.055),dirt=.9","under=(.13,.085,.050),dirt=1.")
open(p,'w').write(t); print('ok')
