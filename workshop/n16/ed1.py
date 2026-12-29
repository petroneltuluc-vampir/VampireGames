p='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/veh/cc/needle.cpp'; t=open(p).read()
def sub(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]); t=t.replace(a,b)
# the horns lie flatter: two swept tail fins
sub("V(.232f,.390f,-1.05f),V(.290f,.488f,-1.38f),V(.392f,.578f,-1.72f),V(.478f,.640f,-2.04f)});","V(.240f,.370f,-1.05f),V(.300f,.432f,-1.38f),V(.400f,.472f,-1.74f),V(.500f,.480f,-2.12f)});")
sub("V(.498f,.014f,.42f),V(.560f,.022f,.10f),V(.600f,.018f,-.10f),V(.560f,.030f,-.40f)});","V(.498f,.014f,.42f),V(.560f,.022f,.12f),V(.600f,.022f,.0f)});")
# strands like twisted sinews
sub("static float strand(V p,const Tube&T,const float*Y,float*so=0,float grow=0){ float b=T.bb(p); if(b>.30f) return b-.08f; float s; float d=T.d(p,&s); s/=T.L; if(so)*so=s; return d-max(tab(s,XF,Y,8)+grow,FAT*.8f); }",
"static float strand(V p,const Tube&T,const float*Y,float*so=0,float grow=0,float rope=0){ float b=T.bb(p); if(b>.30f) return b-.08f; float s; V tn,at; float d=T.d(p,&s,&tn,&at); float l=s; s/=T.L; if(so)*so=s; float r=max(tab(s,XF,Y,8)+grow,FAT*.8f); if(rope>0&&FAT==0&&d-r<.06f){ V o=p-at,u=nrm(cross(tn,V(0,1,0))),v=cross(u,tn); float a=atan2f(dot(o,v),dot(o,u)); r+=rope*r*(.5f+.5f*cosf(3*a+l*3.4f)+.35f*cosf(7*a-l*2.1f+1.f)-.6f); } return d-r; }")
sub("d=smin(d,strand(q,F1,RF1),.040f); d=smin(d,strand(q,F2,RF2),.045f);","d=smin(d,strand(q,F1,RF1,0,.008f,.24f),.034f); d=smin(d,strand(q,F2,RF2,0,.004f,.24f),.040f);")
sub("float d=strand(q,F2B,RFB); d=smin(d,strand(q,F3,RF3),.05f);","float d=strand(q,F2B,RFB,0,.002f,.22f); d=smin(d,strand(q,F3,RF3,0,.002f,.22f),.05f);")
# grooves that flow over the lobes
sub("float d=smin(b,lobe,.14f);","float d=smin(b,lobe,.14f); if(fine&&z<-.30f&&d<.10f){ V o=q-V(.285f,.150f,-.86f); float a=atan2f(o.y,o.x)+(z+.86f)*1.15f; float f=mod1(a*1.75f/PI*2.f+.15f*sinf(z*5.f)); d+=.016f*ss(.16f,.0f,min(f,1-f))*ss(-.30f,-.52f,z)*ss(-1.50f,-1.28f,z); }")
# the opening of the lobe: long and narrow, with three ribs
sub("return ell(o,V(),V(.062f,.070f,.235f)); }","return ell(o,V(),V(.046f,.075f,.270f)); }")
sub("A.add(GLOW,ell(rY(q-V(.375f,.205f,-.82f),-.16f),V(),V(.052f,.050f,.175f))); }","V o=rY(q-V(.365f,.198f,-.82f),-.16f); A.add(GLOW,ell(o,V(),V(.045f,.040f,.200f))); float rb=1e9; for(int i=-2;i<3;i++) rb=min(rb,torus(o,V(0,0,.082f*i),V(0,0,1),.078f,.011f)); A.add(DARK,rb); }")
# the seat: slimmer, round shoulders
sub("float bk=box(V(o.x*(1.f+.55f*max(0.f,o.y)),o.y,o.z),V(),V(.188f,.215f,.042f),.040f);","float wd=1.f+.5f*max(0.f,o.y)+5.f*max(0.f,o.y-.10f)*max(0.f,o.y-.10f); float bk=box(V(o.x*wd,o.y,o.z-.5f*o.x*o.x),V(0,-.02f,0),V(.172f,.195f,.040f),.040f);")
sub("A.add(BONE,box(V(o.x*(1.f+.50f*max(0.f,o.y)),o.y,o.z),V(0,-.01f,-.050f),V(.200f,.225f,.026f),.024f));","A.add(BONE,box(V(o.x*(wd-.04f),o.y,o.z-.5f*o.x*o.x),V(0,-.02f,-.046f),V(.186f,.212f,.026f),.024f));")
# the web: stretched sinews between the edges, smooth in the middle, a net only near the thorns
sub("if(fine){ Cell c=vor(V(x*6.2f+.35f*sinf(z*5.f),1.7f,z*6.2f+.35f*sinf(x*6.f)),.9f),c2=vor(V(x*15.f,5.f,z*15.f),.9f); th+=.0065f*ss(.13f,.02f,c.e)+.0026f*ss(.16f,.03f,c2.e); }","if(fine) th+=.0075f*sinew(x,z);")
sub("static float gill(V q,float*t=0)","""// threads that run from the front edge to the back edge and branch: 0..1
static float sinew(float x,float z){ float u=x*1.0f+.22f*(z+.6f),wv=.30f*vn(V(x*2.1f,1.f,z*2.6f))+.10f*vn(V(x*6.f,3.f,z*6.f)); float a=1-ss(.0f,.13f,fabsf(vn(V((u+wv)*7.5f,2.f,z*1.35f))-.5f)),b=1-ss(.0f,.10f,fabsf(vn(V((u-wv*.8f)*16.f+z*3.f,8.f,z*3.6f))-.5f)); float e=min(min(seg2(x,z,.60f,.02f,1.43f,-.47f),seg2(x,z,.64f,-1.21f,1.58f,-1.72f)),min(seg2(x,z,1.60f,-.40f,1.45f,-1.0f),seg2(x,z,1.45f,-1.0f,1.57f,-1.70f))); return cl(a*mixf(.55f,1.f,ss(.40f,.05f,e))+b*ss(.30f,.04f,e)*.75f); }
static float gill(V q,float*t=0)""")
sub("Cell c0=vor(V(q.x*6.2f+.35f*sinf(p.z*5.f),1.7f,p.z*6.2f+.35f*sinf(q.x*6.f)),.9f); float v=ss(.13f,.03f,c0.e); k=mix(k,PALE*.92f,v*.55f);","float v=sinew(q.x,p.z); k=mix(k,PALE*.95f,v*.70f);")
sub("static V PALE=RGB(190,206,194),GREY=RGB(126,122,150),VIO=RGB(44,26,62),WEBC=RGB(122,116,146);","static V PALE=RGB(158,178,168),GREY=RGB(92,88,120),VIO=RGB(40,22,58),WEBC=RGB(84,80,108);")
# more shade between the strands
sub("V k=mix(PALE,GREY,cl(.75f*ss(.38f,.72f,n)+.35f*ss(.02f,-.16f,p.y)*(q.x<.5f)));","V k=mix(PALE,GREY,cl(.55f*ss(.40f,.72f,n)+.55f*ss(.52f,.74f,n2)+.45f*ss(.02f,-.16f,p.y)*(q.x<.5f)));")
sub("float t=ss(1.42f,2.22f,p.z+.95f*(n2-.5f));","float t=ss(1.05f,2.00f,p.z+1.25f*(n2-.5f));")
open(p,'w').write(t); print('ok')
