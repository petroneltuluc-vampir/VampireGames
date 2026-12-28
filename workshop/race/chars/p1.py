s=open('chars.cpp').read()
def R(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:70]; s=s.replace(a,b)
R("A.add(LID,lid,.01f);","A.add(u.y>-.12f*r?LID:SKIN,lid,.03f);")
R("fabsf(len(v)-r-.022f)-.026f","fabsf(len(v)-r-.014f)-.020f")
R("b+=.008f*sinf(q.x*70+q.y*40);","b+=.003f*sinf(q.x*55-q.y*60);")
R("float nk=cone(p,V(0,-.8f,-.12f)","float nk=noNeck?9.f:cone(p,V(0,-.8f,-.12f)")
R("static void neckbody(","static bool noNeck=false;\nstatic void neckbody(")
a=s.index("static void hairCap("); b=s.index("static void vladMap(")
s=s[:a]+r'''// hair as one soft mass with combed strands. len_: how far down it falls, w: width of the opening for the face
static float comb(float u,float v){ float w=u+.35f*sinf(v*1.7f)+.25f*vn(V(u*.6f,v*1.4f,2)); return .030f*fabsf(sinf(w*3.1f))+.013f*sinf(w*17)+.006f*sinf(w*41+v*2); }
static void hairCap(Acc&A,V h,float up=.0f,float thick=.07f){ float d=ell(h,V(0,.34f,-.20f),V(.90f+thick,.93f+thick,.95f+thick)); d=smax(d,(h.z*.80f-(h.y-.62f-up)*.95f-.42f),.05f); d=smax(d,-(h.y+.55f+.3f*(h.z<-.2f?1:0)),.08f); A.add(HAIR,d+comb(h.z*7+h.y*2,h.x*2),.06f); }
static void mane(Acc&A,V h,float down,float w,float full,float topw,float wave,float part=0){ float y=h.y,t=cl((.35f-y)/(down+.35f)); float x=h.x+wave*sinf(y*2.6f+1)*t; float rx=(1.0f+full)*(1+.16f*sinf(t*3.f)-.22f*t*t),rz=(1.03f+full*.8f)*(1-.12f*t); float zc=h.z+.20f; float cy=max(0.f,y-.30f)/(.96f+full); float r=sqrtf(x*x/(rx*rx)+zc*zc/(rz*rz)+cy*cy); float d=(r-1)*.86f; float a=atan2f(x,zc);
  float wd=y>.12f?w*sqrtf(max(0.f,1-powf((y-.12f)/topw,2.f))):w-.05f*t; float px=h.x-part*ss(.3f,1.f,y); float face=max(fabsf(px)-wd,-(h.z+.05f)); if(y>.12f+topw) face=max(face,(y-.12f-topw)); d=smax(d,-face*.9f,.12f); d=smax(d,-(d+.42f)-.0f,.05f); float cut=-(y+down+.16f*sinf(a*6)+.10f*sinf(a*13+2)); d=smax(d,cut*.7f,.16f); float g=y>.45f?mixf(comb(a*5,y*3),comb((h.z)*6,h.x*2),ss(.45f,.9f,y)):comb(a*5,y*3); A.add(HAIR,d+g,.04f); }
'''+s[b:]
a=s.index("hairCap(A,h);\n"); b=s.index("  // full beard and moustache")
s=s[:a]+r'''mane(A,h,.55f,.74f,.05f,.66f,.03f,.10f);
  for(int i=0;i<7;i++){ float t=i/6.f; A.add(HAIR,bez(h,V(.36f-.06f*t,1.16f-.02f*t,.50f-.55f*t),V(-.35f-.1f*t,1.62f-.12f*t,.82f-.7f*t),V(-1.0f,.42f-.10f*t,.50f-.55f*t),.17f,.05f)+comb(h.z*7+h.y*2,h.x),.10f); A.add(HAIR,bez(h,V(.36f-.06f*t,1.16f-.02f*t,.50f-.55f*t),V(.85f,1.40f-.1f*t,.62f-.7f*t),V(1.02f,.35f,.38f-.5f*t),.13f,.05f)+comb(h.z*7+h.y*2,h.x),.10f);} 
  A.add(HAIR,bez(h,V(.32f,1.10f,.66f),V(-.35f,1.22f,1.12f),V(-.86f,.40f,.74f),.13f,.02f)+comb(h.y*8,h.x),.06f); A.add(HAIR,bez(h,V(.30f,1.08f,.68f),V(-.05f,1.02f,1.10f),V(-.55f,.66f,.96f),.07f,.01f),.04f);
'''+s[b:]
a=s.index("static void longHair("); b=s.index("static void noctMap(")
s=s[:a]+"static void longHair(Acc&A,V h,V q,float L1=1.f,float parting=0){ (void)q; mane(A,h,2.35f*L1,.76f,.07f,.74f,.09f,parting); }\n"+s[b:]
R("+lockGroove(h,24),.05f); A.add(HAIR,bez(h,V(.18f,1.20f,.62f),V(.62f","+comb(h.y*8,h.x),.06f); A.add(HAIR,bez(h,V(.18f,1.20f,.62f),V(.62f")
s=s.replace("+lockGroove(h,24)","+comb(h.y*7,h.x)").replace("+lockGroove(h,20)","+comb(h.x*7,h.y*2)")
R("(.62f-.03f*i)+V(0,.0f,-.28f)","(.92f-.04f*i)+V(0,.0f,-.22f)"); R("tip,.20f,.02f)*.45f","tip,.30f,.03f)*.45f"); 
s=s.replace("half(A,h,false);","half(A,h,false);",1)
open('chars.cpp','w').write(s)
t=open('chars2.cpp').read()
import re
t=t.replace('.15f); A.add(SKIN,cone(b,V(.80f,-.6f,-.15f),V(.32f','.15f); A.add(SKIN,cone(b,V(.80f,-.6f,-.15f),V(.32f')
t=t.replace('strcmp(only,"all")&&!strstr(only,r.c.name))continue;','strcmp(only,"all")&&!strstr(only,r.c.name))continue; noNeck=r.two>0; r.c.zoom*=1.30f; r.c.oy+=.40f;')
t=t.replace("A.add(HAIR,ball(h,c,.20f+.03f*sinf(i*3.f)),.05f);}","A.add(HAIR,ball(h,c,.25f+.03f*sinf(i*3.f)),.05f);}")
t=t.replace("q-V(-.02f,.06f,-.08f),.80f)","q-V(.10f,.06f,-.06f),.90f)")
open('chars2.cpp','w').write(t)
r=open('render.h').read()
r=r.replace("V kcol(2.5f,2.35f,2.15f)","V kcol(1.85f,1.74f,1.6f)").replace("col=L.hair;rough=.36f;spec=.55f;","col=L.hair;rough=.46f;spec=.30f;").replace("col=V(.72f,.76f,.84f);metal=1;rough=.18f;","col=V(.42f,.46f,.54f);metal=1;rough=.24f;").replace("x*=.80f;","x*=.86f;")
open('render.h','w').write(r)
