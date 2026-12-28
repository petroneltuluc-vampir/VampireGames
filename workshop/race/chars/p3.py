s=open('chars.v1.cpp').read()
a=s.index("static V cybPaint("); b=s.index("static void half(")
s=s[:a]+r'''static V cybPaint(int m,V p,V c){ V h=toHead(p); const Look&L=C->L;
  if(m==SKIN){ c=basicPaint(m,p,c); float n=fbm(h*2.6f); c=c*mixf(.62f,1.12f,ss(.3f,.65f,n)); float r=fabsf(vn(h*3.1f+V(5,2,8))-.5f); float r2=fabsf(vn(h*6.f+V(1,7,3))-.5f); c=mix(c,L.lip*.6f,.55f*max(ss(.035f,.0f,r),.6f*ss(.03f,.0f,r2))*ss(-.55f,.25f,h.x+.35f*h.y)); } // dark veins that grow towards the machine
  if(m==METAL){ float l=min(fabsf(sinf(h.y*9+1)),fabsf(sinf(h.x*7+h.y*3))); c=mix(c,c*.25f,ss(.10f,.03f,l)*.8f)*.40f; } if(m==SUIT){ V b=rY(p,BY); float d=hexd(b.x*9,b.y*9); c=mix(c*.4f,c,ss(.02f,.09f,d)); } return c; }
// a ribbed hose with a steel ring where it goes in, and a thin wire
static void hose(Acc&A,V p,int m,V a,V b,V c,float r,float ribs=46){ float t; float d=bez(p,a,b,c,r,r*.92f,&t,12); if(d<.12f) d-=r*.22f*fabsf(sinf(t*ribs)); A.add(m,d*.8f); V ax=nrm(b-a); A.add(METAL,torus(p,a+ax*(r*.5f),ax,r*1.25f,r*.42f)); }
static void wire(Acc&A,V p,int m,V a,V b,V c,float r=.021f){ A.add(m,bez(p,a,b,c,r,r,0,12)); A.add(DARK,ball(p,a,r*2.1f)); A.add(DARK,ball(p,c,r*2.1f)); }
static void port(Acc&A,V p,V c,V n,float r){ n=nrm(n); A.add(METAL,torus(p,c,n,r,r*.3f)); V v=p-c; float h=dot(v,n); float l=len(v-n*h); A.add(DARK,max(l-r,fabsf(h)-.03f)); }
'''+s[b:]
a=s.index("static void voltMap("); 
s=s[:a]+r'''static void noHairFace(Acc&A,V h){ A.d[EYE]=max(A.d[EYE],h.x); A.d[LID]=max(A.d[LID],h.x); A.d[BROW]=max(A.d[BROW],h.x); }
static void voltMap(Acc&A,V p){ START Face F; F.jaw=1.15f;F.eye=.275f;F.lidU=.26f;F.lidL=.5f;F.tilt=.12f;F.brow=1.3f;F.smile=.07f;F.earl=.8f;F.brows=false; head(A,h,F); if(h.x>.02f){A.cut(EYE,.3f,0);} neckbody(A,b,false,1); noHairFace(A,h); half(A,h,false);
  // a bald skull with a steel rail, ports, hoses and wires
  A.add(METAL,max(ell(h,V(0,.30f,-.14f),V(.875f,.935f,.965f)),max(fabsf(h.x+.02f)-.11f,-(h.y-.72f)))); for(int i=0;i<5;i++){ float a=.05f+.24f*i-.45f; V n(0,cosf(a),sinf(a)); A.add(GLOW,ell(h,V(-.02f,.30f,-.14f)+n*.95f,V(.035f,.05f,.05f))); }
  hose(A,h,DARK,V(.40f,1.06f,.20f),V(1.25f,1.75f,.10f),V(1.22f,-.35f,-.30f),.085f,60); hose(A,h,METAL,V(.52f,.98f,-.12f),V(1.60f,1.45f,-.30f),V(1.42f,-.90f,-.42f),.075f,60); hose(A,h,DARK,V(-.42f,1.06f,.10f),V(-1.35f,1.70f,-.1f),V(-1.28f,-.60f,-.35f),.075f,60);
  hose(A,h,DARK,V(.64f,-.42f,.42f),V(1.02f,-.80f,.80f),V(.66f,-2.0f,.20f),.085f,46); hose(A,h,METAL,V(.30f,-.88f,.46f),V(.42f,-1.35f,.90f),V(.30f,-2.1f,.25f),.06f,46); hose(A,h,DARK,V(-.58f,-.62f,.30f),V(-.95f,-1.0f,.70f),V(-.55f,-2.1f,.25f),.07f,46);
  wire(A,h,RED,V(.12f,1.16f,.32f),V(.55f,1.30f,.75f),V(.70f,.52f,.50f)); wire(A,h,GOLD,V(.14f,1.10f,.44f),V(.60f,1.10f,.95f),V(.74f,.36f,.48f)); wire(A,h,GLOW,V(.16f,1.02f,.56f),V(.52f,.92f,1.02f),V(.66f,.24f,.66f),.017f); wire(A,h,RED,V(-.12f,1.12f,.42f),V(-.62f,1.18f,.72f),V(-.80f,.42f,.24f)); wire(A,h,DARK,V(-.12f,1.02f,.58f),V(-.60f,1.00f,.86f),V(-.78f,.28f,.34f),.026f); wire(A,h,GOLD,V(.72f,-.10f,.42f),V(1.05f,-.55f,.55f),V(.55f,-1.5f,.28f));
  port(A,h,V(-.60f,.72f,.40f),V(-.6f,.42f,.5f),.075f); port(A,h,V(-.34f,-1.38f,.30f),V(-.4f,0,1),.08f);
  for(int i=0;i<4;i++){ float t; float d=bez(bq,V(.42f+.05f*i,-.72f,-.35f-.12f*i),V(.75f+.1f*i,-1.3f,-.2f-.1f*i),V(.62f+.16f*i,-2.15f,.05f-.12f*i),.075f,.075f,&t,10); A.add(i%2?METAL:DARK,d-.012f*fabsf(sinf(t*40))); }
  A.add(METAL,ell(h,V(-.93f,.02f,-.12f),V(.07f,.2f,.2f))); collar(A,b,.95f,1.05f); A.add(GLOW,ell(b,V(0,-3.0f,.72f),V(.22f,.22f,.12f))); A.add(METAL,torus(b,V(0,-3.0f,.74f),V(0,0,1),.26f,.05f)); hose(A,bq,DARK,V(.26f,-2.92f,.72f),V(.75f,-2.45f,1.05f),V(1.25f,-2.30f,.30f),.07f,40); wire(A,bq,RED,V(.27f,-3.05f,.74f),V(.80f,-2.95f,1.15f),V(1.30f,-2.52f,.35f),.028f); }
static void nyxMap(Acc&A,V p){ START Face F; F.fem=true;F.jaw=.84f;F.nose=.72f;F.eye=.31f;F.lidU=.50f;F.lidL=.55f;F.tilt=.14f;F.lip=1.45f;F.smile=.10f;F.brow=.6f;F.ears=false; head(A,h,F); neckbody(A,b,true,1); noHairFace(A,h); half(A,h,true);
  // bald as well: a glowing seam over the skull, discs for ears, hoses that run back and down
  float sk=ell(h,V(0,.30f,-.14f),V(.86f,.92f,.95f)); A.add(GLOW,max(fabsf(sk)-.016f,max(fabsf(h.x-.30f-.10f*sinf(h.y*4))-.020f,-(h.y-.62f)))); A.add(METAL,torus(q,V(.90f,.02f,-.1f),V(1,0,0),.22f,.07f)); A.add(GLOW,ell(q,V(.92f,.02f,-.1f),V(.05f,.13f,.13f)));
  hose(A,h,DARK,V(-.36f,1.10f,.12f),V(-1.05f,1.55f,.0f),V(-1.22f,.05f,-.42f),.07f,60); hose(A,h,METAL,V(-.52f,.96f,-.10f),V(-1.42f,1.20f,-.25f),V(-1.36f,-.62f,-.5f),.06f,60); hose(A,h,DARK,V(.50f,1.0f,.05f),V(1.25f,1.55f,-.05f),V(1.25f,-.10f,-.40f),.075f,60); hose(A,h,METAL,V(.62f,.86f,-.14f),V(1.60f,1.05f,-.30f),V(1.42f,-.80f,-.5f),.06f,60); hose(A,h,DARK,V(.08f,1.20f,-.05f),V(.75f,2.05f,-.3f),V(1.50f,.35f,-.7f),.06f,70);
  hose(A,h,DARK,V(.50f,-.46f,.42f),V(.85f,-.85f,.75f),V(.50f,-2.0f,.15f),.07f,46); hose(A,h,DARK,V(-.44f,-.62f,.30f),V(-.78f,-1.0f,.62f),V(-.42f,-2.0f,.18f),.055f,46);
  wire(A,h,GLOW,V(.44f,.98f,.42f),V(.72f,1.05f,.78f),V(.76f,.40f,.40f),.017f); wire(A,h,RED,V(.52f,.90f,.44f),V(.90f,.88f,.72f),V(.86f,.22f,.10f)); wire(A,h,GOLD,V(-.30f,1.02f,.50f),V(-.72f,1.10f,.72f),V(-.86f,.22f,.06f)); wire(A,h,RED,V(-.22f,1.10f,.40f),V(-.80f,1.28f,.55f),V(-.90f,.20f,-.06f)); wire(A,h,GLOW,V(.62f,-.18f,.46f),V(.92f,-.60f,.55f),V(.40f,-1.4f,.20f),.017f); wire(A,h,GOLD,V(-.12f,-1.10f,.20f),V(-.32f,-1.45f,.62f),V(-.30f,-2.0f,.30f),.018f);
  port(A,h,V(-.52f,.80f,.42f),V(-.5f,.5f,.5f),.06f);
  for(int i=0;i<3;i++){ float t; float c=bez(bq,V(.30f+.05f*i,-.85f,-.3f-.1f*i),V(.52f+.08f*i,-1.3f,-.2f),V(.45f+.14f*i,-2.05f,.02f-.1f*i),.05f,.05f,&t,10); A.add(i%2?METAL:DARK,c-.01f*fabsf(sinf(t*40))); } collar(A,b,.95f,.88f); A.add(GLOW,ell(b,V(0,-2.75f,.70f),V(.15f,.15f,.12f))); A.add(METAL,torus(b,V(0,-2.75f,.74f),V(0,0,1),.18f,.04f)); hose(A,bq,DARK,V(.18f,-2.70f,.74f),V(.55f,-2.30f,1.0f),V(.95f,-2.22f,.25f),.05f,40); }
'''
open('chars.cpp','w').write(s)
t=open('chars2.v1.cpp').read(); L=t.split('\n')
for i,l in enumerate(L):
    if '{{"volt"' in l: L[i]=l.replace('RGB(206,200,212),RGB(170,150,170),RGB(150,110,160),RGB(120,70,90),RGB(60,200,235)','RGB(106,102,118),RGB(74,66,86),RGB(80,54,92),RGB(52,28,54),RGB(24,22,30)').replace('RGB(60,68,88)','RGB(34,38,50)').replace('RGB(26,28,40)','RGB(18,19,27)').replace('RGB(160,14,30)','RGB(150,12,26)').replace(',cy,red,',',cy*.55f,red*.8f,')
    if '{{"nyx"' in l: L[i]=l.replace('RGB(232,214,224),RGB(170,120,190),RGB(210,110,170),RGB(130,20,120),RGB(235,238,250)','RGB(114,102,128),RGB(82,58,104),RGB(110,58,110),RGB(84,12,72),RGB(26,20,34)').replace('RGB(64,60,92)','RGB(38,34,56)').replace('RGB(30,28,46)','RGB(20,18,30)').replace(',cy,RGB(255,80,200),',',cy*.55f,RGB(255,80,200)*.7f,')
t='\n'.join(L); open('chars2.cpp','w').write(t)
s=open('chars.cpp').read()
def R(a,b):
    global s; assert a in s,a; s=s.replace(a,b)
R("V(1.25f,1.75f,.10f),V(1.22f,-.35f,-.30f)","V(1.18f,1.42f,.05f),V(.96f,.16f,-.16f)")
R("V(1.60f,1.45f,-.30f),V(1.42f,-.90f,-.42f)","V(2.05f,.95f,-.45f),V(.62f,-1.75f,-.45f)")
R("V(-1.35f,1.70f,-.1f),V(-1.28f,-.60f,-.35f)","V(-2.0f,1.15f,-.45f),V(-.62f,-1.75f,-.45f)")
R("V(-1.05f,1.55f,.0f),V(-1.22f,.05f,-.42f)","V(-1.08f,1.22f,.0f),V(-.95f,.14f,-.12f)")
R("V(-1.42f,1.20f,-.25f),V(-1.36f,-.62f,-.5f)","V(-1.95f,.85f,-.45f),V(-.50f,-1.7f,-.42f)")
R("V(1.25f,1.55f,-.05f),V(1.25f,-.10f,-.40f)","V(1.12f,1.25f,.02f),V(.95f,.16f,-.12f)")
R("V(1.60f,1.05f,-.30f),V(1.42f,-.80f,-.5f)","V(2.0f,.75f,-.45f),V(.50f,-1.7f,-.42f)")
R("  hose(A,h,DARK,V(.50f,1.0f,.05f)","  hose(A,h,DARK,V(.50f,1.0f,.05f)") if 0 else None
R(" hose(A,h,DARK,V(.08f,1.20f,-.05f),V(.75f,2.05f,-.3f),V(1.50f,.35f,-.7f),.06f,70);","")
R("V(.75f,-2.45f,1.05f),V(1.25f,-2.30f,.30f)","V(.95f,-2.55f,1.05f),V(1.62f,-2.28f,.0f)"); R("V(.80f,-2.95f,1.15f),V(1.30f,-2.52f,.35f)","V(1.0f,-3.0f,1.15f),V(1.66f,-2.40f,.05f)"); R("V(.55f,-2.30f,1.0f),V(.95f,-2.22f,.25f)","V(.75f,-2.40f,1.05f),V(1.22f,-2.22f,-.05f)")
open('chars.cpp','w').write(s)
import re
s=open('chars.cpp').read()
def cutlines(fn,new):
    global s; a=s.index("static void "+fn+"("); b=s.index("  hose(A,h,",a); e=s.index("  port(A,h,",b); s=s[:b]+new+s[e:]
# nothing on the skull: tubes only from the back of the jaw, the cheek and behind the ear into the neck and the chest
cutlines('voltMap','''  hose(A,h,DARK,V(.66f,-.40f,.40f),V(1.10f,-.95f,.72f),V(.40f,-1.62f,.16f),.095f,40); hose(A,h,METAL,V(.80f,-.24f,.02f),V(1.42f,-.95f,.20f),V(.46f,-1.72f,-.10f),.085f,44); hose(A,h,DARK,V(-.64f,-.50f,.22f),V(-1.10f,-1.0f,.55f),V(-.36f,-1.58f,.14f),.08f,40);
  wire(A,h,RED,V(.48f,-.66f,.44f),V(.66f,-1.05f,.78f),V(.26f,-1.40f,.28f),.028f); wire(A,h,GOLD,V(.72f,.00f,.44f),V(1.12f,-.45f,.62f),V(.62f,-.52f,.34f),.024f); wire(A,h,RED,V(-.52f,-.70f,.30f),V(-.72f,-1.10f,.62f),V(-.26f,-1.36f,.26f),.026f);
''')
cutlines('nyxMap','''  hose(A,h,DARK,V(.54f,-.40f,.40f),V(.98f,-.90f,.66f),V(.28f,-1.58f,.10f),.075f,40); hose(A,h,METAL,V(.76f,-.20f,.0f),V(1.30f,-.90f,.12f),V(.32f,-1.68f,-.10f),.07f,44); hose(A,h,DARK,V(-.56f,-.44f,.16f),V(-1.02f,-.98f,.42f),V(-.26f,-1.56f,.08f),.065f,40);
  wire(A,h,GLOW,V(.36f,-.66f,.42f),V(.52f,-1.0f,.72f),V(.18f,-1.36f,.18f),.020f); wire(A,h,RED,V(-.40f,-.66f,.30f),V(-.62f,-1.05f,.56f),V(-.18f,-1.34f,.16f),.023f);
''')
def R(a,b):
    global s; assert a in s,a; s=s.replace(a,b)
s=re.sub(r"  A\.add\(METAL,max\(ell\(h,V\(0,\.30f,-\.14f\),V\(\.875f.*\n","",s,1) # the rail with the lights on the skull
s=re.sub(r"  port\(A,h,V\(-\.60f,\.72f.*?;","  ",s,1); s=re.sub(r"  port\(A,h,V\(-\.52f,\.80f.*?;","",s,1)
open('chars.cpp','w').write(s)
