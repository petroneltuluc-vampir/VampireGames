#include "lib.h"
#include "fur.h"
#include "render2.h"
#define RGB(r,g,b) V(powf(r/255.f,2.2f),powf(g/255.f,2.2f),powf(b/255.f,2.2f))
static float poly(float y,std::initializer_list<pair<float,float>> P){ float px=0,py=1e9; bool f=true; for(auto&k:P){ if(!f&&y<=py&&y>=k.first){float t=(py-y)/(py-k.first+1e-6f);return mixf(px,k.second,t);} px=k.second;py=k.first;f=false;} return -.3f; }
static thread_local float hornT;
static float horn(V q){ static V P[25]; static bool init=false; if(!init){ V a(.40f,.62f,-.12f),b(1.75f,.34f,-.22f),c(2.62f,1.05f,.10f),d(1.72f,2.30f,.34f); for(int i=0;i<25;i++){float t=i/24.f,u=1-t; P[i]=a*(u*u*u)+b*(3*u*u*t)+c*(3*u*t*t)+d*(t*t*t);} init=true; }
  float bd=1e9,bt=0; V bn; for(int i=1;i<25;i++){V ba=P[i]-P[i-1]; float h=cl(dot(q-P[i-1],ba)/dot(ba,ba)); V v=q-P[i-1]-ba*h; float t=(i-1+h)/24; float r=.325f*powf(1-t,.72f)+.012f; float d=len(v)-r; if(d<bd){bd=d;bt=t;bn=v;}} hornT=bt; float k=1-bt; float a=atan2f(bn.y,bn.z); bd+=.020f*k*k*sinf(bt*95+.8f*sinf(a*2))*ss(.62f,.30f,bt)+.010f*k*sinf(a*11+bt*9)+.008f*sinf(a*23+3)*k; return bd*.8f; }
static float torso(V b){ V q=mirx(b); float d=cone(b,V(0,-.75f,-.30f),V(0,-1.9f,-.30f),.62f,.82f); d=smin(d,cone(q,V(.35f,-1.45f,-.42f),V(1.55f,-2.10f,-.32f),.42f,.42f),.35f); // neck, trapezius
  d=smin(d,ell(b,V(0,-3.1f,-.25f),V(1.62f,1.35f,.82f)),.4f); float pec=ell(rZ(q-V(.80f,-2.70f,.26f),-.22f),V(),V(.90f,.50f,.40f)); pec=smax(pec,-(b.y+3.12f-.16f*q.x),.14f); d=smin(d,pec,.12f); d+=.012f*ss(.4f,.9f,q.x)*ss(-3.1f,-2.5f,b.y)*sinf((b.y+q.x*.25f)*26)*ss(-.1f,.4f,b.z); d=smin(d,ell(rZ(q-V(1.92f,-2.52f,-.22f),-.25f),V(),V(.62f,.80f,.62f)),.10f); // chest, shoulders
  d=smin(d,cone(q,V(2.12f,-3.0f,-.18f),V(2.30f,-4.8f,.0f),.52f,.44f),.12f); d=smax(d,-cone(b,V(0,-2.45f,.80f),V(0,-4.6f,.86f),.045f,.05f),.16f); for(int i=0;i<3;i++) d=smin(d,ell(q,V(.34f,-3.50f-.42f*i,.46f),V(.33f,.215f,.17f)),.05f); return d; }
static float strapU(V b,float*along=0){ V d=nrm(V(.62f,-.80f,0)); V o=b-V(-1.15f,-2.0f,0); if(along)*along=o.x*d.x+o.y*d.y; return o.x*-d.y+o.y*d.x; }
static float maze(float x,float y,float R){ float r=sqrtf(x*x+y*y)/R,a=atan2f(x,y); float k=r*4.6f; int i=(int)floorf(k); float f=fabsf(k-i-.5f)*2; float wall=ss(.35f,.6f,f); if(i>=0&&i<4){ float g=a-(i*2.3f+.6f); g=atan2f(sinf(g),cosf(g)); if(fabsf(g)*r<.12f) wall=0; float g2=a-(i*2.3f+2.2f); g2=atan2f(sinf(g2),cosf(g2)); if(fabsf(g2)*r<.05f) wall=1; } return r>1?1:wall; }
static float headShape(V h,V q){ float d=ell(h,V(0,.34f,-.22f),V(.64f,.62f,.76f)); d=smin(d,ell(h,V(0,.36f,.24f),V(.55f,.42f,.42f)),.25f); d=smin(d,ell(q,V(.40f,-.22f,.18f),V(.27f,.50f,.42f)),.22f);
  d=smin(d,cone(h,V(0,.16f,.56f),V(0,-.56f,1.06f),.37f,.30f),.20f); d=smin(d,ell(q,V(.17f,-.70f,1.10f),V(.26f,.23f,.27f)),.14f); d=smin(d,ell(h,V(0,-.60f,1.27f),V(.30f,.17f,.16f)),.10f); // muzzle and nose
  d=smin(d,ell(q,V(.235f,-.555f,1.30f),V(.135f,.105f,.13f)),.05f); // the wings of the nose
  d=smin(d,cone(q,V(.12f,.235f,.86f),V(.62f,.44f,.44f),.13f,.10f),.10f); // brow
  d=smin(d,cone(q,V(.44f,-.06f,.62f),V(.24f,-.46f,.98f),.075f,.05f),.12f); // cheek bone
  d=smax(d,-ell(q,V(.36f,.085f,.86f),V(.16f,.075f,.14f)),.08f);
  float fold=ss(.75f,.25f,fabsf(h.y+.18f))*ss(.55f,.85f,h.z); d+=.013f*fold*sinf((h.y+q.x*.55f)*34); 
  float sn=ss(.50f,.12f,q.x)*ss(.9f,1.2f,h.z)*ss(-.30f,-.45f,h.y)*ss(-.85f,-.7f,h.y); d+=.006f*sn*(vn(h*34)-.5f)*2;
  d=smax(d,-ell(rZ(q-V(.215f,-.60f,1.41f),.55f),V(),V(.105f,.055f,.13f)),.03f); // nostrils
  d=smax(d,-(max(fabsf(q.x)-.012f,max(h.y+.60f,-(h.y+.92f)))),.03f); return d; }
static float jaw(V h,V q){ float d=ell(h,V(0,-1.02f,.80f),V(.33f,.17f,.42f)); return smin(d,ell(q,V(.30f,-.78f,.35f),V(.20f,.26f,.46f)),.2f); }
static float padOrn(int i,V u,float&cutb){ cutb=-(u.y+.06f+.10f*(u.x*u.x)); float orn=ss(.055f,.040f,fabsf(cutb+.075f)-.0f); if(i==0){ float x=u.x+.05f,z=u.z-.40f,rr=sqrtf(x*x+z*z),an=atan2f(x,z); orn=max(orn,ss(.020f,.008f,fabsf(rr-.27f)-.020f)); orn=max(orn,ss(.02f,.008f,fabsf(rr-.12f)-.018f)); orn=max(orn,ss(.02f,.008f,fabsf(rr-.40f-.035f*sinf(an*12))-.014f)); } else { float a=atan2f(u.z,u.x),k=a*5; float zz=fabsf(k-floorf(k)-.5f)*2; orn=max(orn,ss(.02f,.006f,fabsf(cutb+.21f+.07f*zz)-.013f)); } return orn; }
static V padC(int i){return V(1.62f+.20f*i,-1.98f-.36f*i,-.18f);} static V padU(V b,int i){return rZ(b-padC(i),-.42f-.20f*i);}
static float medOrn(V b){ float mx=b.x-.06f,my=b.y+3.10f; float w=poly(my,{{.50f,.10f},{.42f,.36f},{.10f,.47f},{-.15f,.42f},{-.62f,.0f}}); float o=fabsf(mx)-w,mr=sqrtf(mx*mx+(my-.02f)*(my-.02f)); float v=ss(.060f,.045f,-o); v=max(v,mr<.33f?maze(mx,my-.02f,.33f):0); float ch=fabsf(my+.40f+.0f)-.012f; if(fabsf(mx)<w-.09f&&my<-.33f) v=max(v,ss(.02f,.0f,fabsf(fabsf(mx)*.9f+my+.44f)-.014f)); (void)ch; return v; }
static float plateOrn(V h,V q){ float w=poly(h.y,{{1.02f,.10f},{.90f,.215f},{.70f,.255f},{.52f,.21f},{.22f,.115f},{-.10f,.095f},{-.22f,.0f}}); float o=q.x-w,v=ss(.045f,.032f,-o); v=max(v,ss(.020f,.008f,fabsf(sqrtf(h.x*h.x+(h.y-.70f)*(h.y-.70f))-.115f)-.014f)); if(h.y<.52f){ float k=h.y*9; float zz=fabsf(k-floorf(k)-.5f)*2; v=max(v,ss(.020f,.008f,fabsf(q.x-.045f*zz)-.012f)); } else if(h.y>.84f) v=max(v,ss(.02f,.008f,fabsf(q.x-(1.0f-h.y)*.6f)-.012f)); return v; }
static void minoMap(Acc&A,V p){ eyeBest=1e9; V h=toHead(p),q=mirx(h),b=rY(p,BY); float hs=headShape(h,q),jw=jaw(h,q);
  float mo=max(fabsf(h.y+.905f+.10f*(1.2f-h.z)-.05f*sinf(q.x*9))-.016f,-(h.z-.45f)); hs=smax(hs,-mo,.025f); jw=smax(jw,-mo,.02f); A.add(SKIN,min(hs,jw)); A.add(MOUTH,max(mo-.03f,min(hs,jw)+.05f));
  for(int s=0;s<2;s++) A.add(TOOTH,bez(q,V(.235f,-.86f,1.17f),V(.262f,-1.03f,1.23f),V(.235f,-1.20f,1.17f),.050f,.004f)); // fangs
  { V c(.375f,.085f,.735f); float d=ball(q,c,.125f); A.add(EYE,d); V w=c; w.x*=h.x<0?-1:1; if(d<eyeBest){eyeBest=d;EC=fromHead(w);ER=.125f;} V v=rZ(q-c,.38f); float sh=fabsf(len(v)-.150f)-.030f; float op=max(v.y-.018f,-v.y-.062f); A.add(SKIN,max(smax(sh,-op,.02f),-(v.z+.06f)),.03f); }
  { V e=rZ(q-V(.92f,.18f,-.22f),-.28f); float d=ell(e,V(),V(.46f,.17f,.10f)); d=smin(d,cone(q,V(.55f,.24f,-.2f),V(.80f,.21f,-.22f),.13f,.12f),.1f); d=smax(d,-ell(e,V(.06f,.0f,.10f),V(.34f,.10f,.09f)),.04f); A.add(SKIN,d,.06f); A.add(GOLD,torus(q,V(1.20f,-.02f,-.18f),nrm(V(.5f,0,1)),.11f,.022f)); A.add(GOLD,torus(q,V(1.10f,.0f,-.18f),nrm(V(.5f,0,1)),.10f,.022f)); }
  A.add(HORN,horn(q)); { float t=hornT; float r=.325f*powf(1-t,.72f)+.04f; float hd=A.d[HORN]; if(fabsf(t-.40f)<.06f) A.add(GOLD,max(hd-.035f,fabsf(t-.40f)*3.2f-.075f)); (void)r; }
  // the gold plate on the brow
  { float w=poly(h.y,{{1.02f,.10f},{.90f,.215f},{.70f,.255f},{.52f,.21f},{.22f,.115f},{-.10f,.095f},{-.22f,.0f}}); float o=q.x-w; float pl=max(hs-.075f,max(o,-(h.z-.1f))); A.add(GOLD,pl*.8f-.020f*plateOrn(h,q)); if(h.z>.3f) A.add(GEM,ell(h,V(0,.70f,.74f),V(.055f,.055f,.05f))); }
  // hair: mane, crest between the horns, beard
  float mn=ell(h,V(0,.62f,-.30f),V(.50f,.55f,.62f)); mn=smin(mn,ell(q,V(.72f,-.55f,-.36f),V(.46f,1.05f,.52f)),.25f); mn=smin(mn,ell(q,V(.70f,-1.50f,.02f),V(.52f,.66f,.48f)),.25f); mn=smin(mn,ell(h,V(0,.0f,-.75f),V(.85f,1.1f,.45f)),.3f);
  float bd=ell(h,V(0,-1.34f,.48f),V(.58f,.50f,.46f)); bd=smin(bd,cone(h,V(0,-1.35f,.55f),V(0,-2.15f,.66f),.44f,.14f),.15f); bd=smin(bd,ell(q,V(.44f,-.95f,.30f),V(.22f,.45f,.32f)),.2f); mn=smin(mn,bd,.15f); mn+=.05f*(fbm(h*V(5,1.6f,5))-.5f); A.add(HAIR,mn);
  // the body
  float t=torso(b); A.add(SKIN,t); V bq=mirx(b);
  // a pelt on one shoulder
  { float f=ell(rZ(b-V(-1.62f,-1.92f,-.18f),.30f),V(),V(1.02f,.52f,.86f)); f=smin(f,ell(b,V(-2.15f,-2.42f,-.10f),V(.52f,.62f,.66f)),.25f); f+=.07f*(fbm(b*3.f)-.5f); A.add(FUR,f); }
  // plates on the other: three, one over the other
  for(int i=0;i<3;i++){ V u=padU(b,i); float R=1-.05f*i,cb; float orn=padOrn(i,u,cb); float o=ell(u,V(),V(.98f*R,.62f*R,.88f*R))-.022f*orn; float dent=.012f*(vn(b*4.f)-.5f); float s=smax(fabsf(o+dent)-.035f,cb,.03f); A.add(METAL,s*.72f); if(i&&fabsf(cb+.075f)<.12f){ float a=atan2f(u.z,u.x),k=a*3.2f; float da=(k-floorf(k)-.5f)/3.2f*.85f; A.add(GOLD,sqrtf(da*da+(cb+.075f)*(cb+.075f)+max(0.f,o-.0f)*max(0.f,o))-.042f); } }
  // belt across the chest, with a labyrinth
  { float al; float u=strapU(b,&al); float s=max(t-.085f,fabsf(u)-.235f); s=max(s,-(b.z+.3f)); float ed=fabsf(fabsf(u)-.175f); s+=.014f*ss(.014f,.006f,ed)*ss(-.3f,.3f,sinf(al*42)); s-=.018f*ss(.03f,.015f,fabsf(fabsf(u)-.215f)); A.add(DARK,s*.85f); for(int i=0;i<9;i++){ float a=.25f+.36f*i; if(i>2&&i<6)continue; V d=nrm(V(.62f,-.80f,0)); V c=V(-1.15f,-2.0f,0)+d*a; if(fabsf(al-a)<.12f&&fabsf(u)<.12f) A.add(METAL,smax(t-.125f,sqrtf((al-a)*(al-a)+u*u)-.055f,.02f)); (void)c; }
    float mx=b.x-.06f,my=b.y+3.10f; float w=poly(my,{{.50f,.10f},{.42f,.36f},{.10f,.47f},{-.15f,.42f},{-.62f,.0f}}); float o=fabsf(mx)-w; float md=ell(b,V(.06f,-3.10f,.40f),V(.78f,1.0f,.48f)); A.add(GOLD,smax(max(md,-(b.z-.45f)),o,.03f)*.75f-.022f*medOrn(b)); }
}
static V body0(V p){ // colours of the hide
  V h=toHead(p),b=rY(p,BY); V face=RGB(46,34,32),bod=RGB(84,56,44); float f=ss(-2.1f,-1.0f,h.y)*ss(2.4f,1.3f,len(h)); V c=mix(bod,face,f); c=mix(c,RGB(48,32,30),.8f*ss(.45f,.7f,fbm(b*1.7f+V(3,2,1)))*(1-f)); c=mix(c,RGB(112,78,58),.55f*f*ss(.5f,.9f,h.z)*ss(.2f,-.3f,h.y)*ss(.5f,.75f,fbm(h*3))); return c; }
static V minoPaint(int m,V p,V c){ V h=toHead(p),q=mirx(h),b=rY(p,BY); switch(m){
  case SKIN:{ V k=body0(p); float ns=ss(.92f,1.12f,h.z)*ss(-.36f,-.48f,h.y+.0f*q.x)*ss(.46f,.36f,q.x); if(len(h)<2.f) k=mix(k,RGB(26,20,24),ns); float nn=len(V((q.x-.215f)*1.2f,h.y+.60f,h.z-1.36f)); if(len(h)<2.f) k=mix(k,RGB(70,12,14),ss(.13f,.05f,nn)); return k; }
  case HAIR:{ return RGB(46,28,22)*.8f; } case FUR: return RGB(88,72,62)*.6f; case BROW: return V(.01f,.008f,.01f); case LID: return RGB(40,26,26);
  case HORN:{ horn(q); float t=hornT; V k=mix(RGB(96,84,70),RGB(206,192,162),ss(.05f,.35f,t)); k=mix(k,RGB(40,32,32),ss(.62f,.98f,t)); float g=vn(V(t*60,atan2f(q.y-.6f,q.z)*3,1)); k=k*mixf(.62f,1.12f,g); return k; }
  case METAL:{ float orn=0,best=1e9; for(int i=0;i<3;i++){ V u=padU(b,i); float R=1-.05f*i,cb,o; float v=padOrn(i,u,cb); o=fabsf(ell(u,V(),V(.98f*R,.62f*R,.88f*R))); if(cb<.03f&&o<best){best=o;orn=v;} } float g=fbm(b*V(9,9,9)),s=fbm(b*V(3,22,22)+V(2,0,0)); V k=mix(V(.030f,.032f,.042f),V(.115f,.12f,.145f),ss(.25f,.75f,g*.5f+s*.5f)); k=mix(k,V(.36f,.36f,.40f),orn*.75f); return mix(k,V(.10f,.045f,.02f),.6f*ss(.55f,.72f,fbm(b*3.3f+V(7,1,2)))*(1-orn)); }
  case GOLD:{ float v=1; if(len(h)<1.4f&&h.z>.3f&&h.y>-.25f&&q.x<.3f) v=plateOrn(h,q); else if(fabsf(b.x-.06f)<.5f&&fabsf(b.y+3.15f)<.62f&&b.z>.4f) v=medOrn(b); float g=fbm(p*7.f); return mix(c*V(.30f,.20f,.14f),c,cl(v*.85f+.15f)*mixf(.55f,1.1f,g)); } case DARK:{ return RGB(52,38,34)*mixf(.6f,1.2f,fbm(b*7.f)); } } return c; }
static V minoAlb(int m,V p){ return minoPaint(m,p,V(.2f,.2f,.2f)); }
static bool minoFur(V p,V n,int m,Hair&o){ V h=toHead(p),q=mirx(h),b=rY(p,BY); V down(0,-1,0); int s=h.x<0?-1:1;
  if(m==HAIR){ bool top=h.y>.55f; bool beard=h.z>.12f&&h.y<-.7f&&fabsf(h.x)<.75f; V d=top?V(h.x*1.1f,.45f,.75f):beard?V(-h.x*.25f,-1,.10f):V(s*.55f,-1,.18f); o={beard?.52f:top?.44f:.66f,.0105f,top?5.5f:6.5f,top?.8f:.70f,top?.9f:1.1f,.15f,d,RGB(58,34,26),RGB(158,102,64)}; if(!top&&!beard) o.tip=RGB(128,80,54); return true; }
  if(m==FUR){ V d=nrm(b-V(-.75f,-1.35f,-.2f))*1.f+down*.7f; o={.34f,.0105f,6.f,.55f,1.f,.12f,d,RGB(96,78,66),RGB(206,186,160)}; return true; }
  if(m==SKIN){ V alb=body0(p); if(len(V(h.x,h.y+.2f,h.z-.3f))<1.75f&&h.y>-1.4f){ float nose=ss(.88f,1.02f,h.z)*ss(-.30f,-.42f,h.y); if(nose>.45f) return false; bool ear=q.x>.66f&&h.y>-.15f; V d=ear?V(s,-.25f,0):V(h.x*.9f,.55f*ss(.0f,.3f,h.y)-.25f*ss(.0f,-.4f,h.y),-1); o={ear?.17f:.085f*(1-.4f*nose),.0070f,ear?4.f:3.2f,.22f,.2f,.05f,d,alb*.9f,alb*2.3f+V(.012f,.008f,.006f)}; return true; }
    V d=V(b.x*.25f,-1,0); float ch=ss(.55f,.0f,fabsf(b.x))*ss(-3.7f,-2.6f,b.y); o={.075f+.16f*ch,.0070f,1.5f+3*ch,.16f+.2f*ch,.5f,.07f,d,alb*.85f,alb*1.7f}; return true; }
  return false; }
int main(int argc,char**argv){ int W=atoi(argv[1]),SS=atoi(argv[2]); noNeck=false; V cy=RGB(60,220,255),org=RGB(255,150,60),red=RGB(255,60,70);
  Ch c={"ramor",{RGB(46,34,32),RGB(40,28,28),RGB(60,4,30),RGB(50,2,14),RGB(70,42,30),RGB(255,70,10),RGB(48,38,40),V(),RGB(160,14,24),RGB(28,20,24),RGB(214,150,58),RGB(200,190,160),V(),RGB(255,30,20),org*.85f,cy*.35f,0,.05f},minoMap,minoPaint,V(-.02f,-.05f,1),1.f,.0f};
  c.zoom=.90f; c.oy=-.55f; begin(.10f,V(0,.10f,.15f),-.20f,.16f,.02f); render2(c,W,W*5/4,SS,argc>3?argv[3]:"mino.pam",minoFur,minoAlb); }
