#include "../base.h"
static thread_local V EC; static thread_local float ER; 
struct Face{ float jaw=1,chin=1,nose=1,cheek=1,brow=1,eye=.30f,ex=.36f,ey=.10f,ez=.60f,lidU=.42f,lidL=.62f,tilt=.0f,lip=1,smile=.10f,earl=1; bool fem=false,ears=true,mouth=true,brows=true,noseOn=true; };
static thread_local float eyeBest;
static void eyeAt(Acc&A,V q,V hp,V c,float r,const Face&F,V(*toWorld)(V),int side){ // q: mirrored head space
  float d=ball(q,c,r); A.add(EYE,d); if(d<eyeBest){eyeBest=d; V w=c; w.x*=side; EC=toWorld(w); ER=r;}
  // lids: a shell that is open in the middle
  V v=q-c; V u=rZ(v,F.tilt); float sh=fabsf(len(v)-r-.014f)-.020f; float arcU=u.y-(F.lidU*r)+ (u.x/r)*(u.x/r)*.32f*r, arcL=-u.y-(F.lidL*r)+(u.x/r)*(u.x/r)*.30f*r; float open=max(arcU,arcL); float lid=smax(sh,-open,.02f); lid=max(lid,-(v.z+.35f*r)); A.add(u.y>-.12f*r?LID:SKIN,lid,.03f);
  float edge=max(fabsf(arcU)-(F.fem?.032f:.02f),fabsf(len(v)-r-.035f)-(F.fem?.05f:.036f)); edge=max(edge,-(v.z+.1f*r)); A.add(BROW,edge*.8f);
  if(F.fem) for(int i=0;i<4;i++){float x=.35f+.2f*i; V a=c+V(x*r*1.02f,(F.lidU-.32f*x*x)*r+.02f+F.tilt*x*r,sqrtf(max(.02f,1-x*x*.9f))*r*1.0f); A.add(BROW,cone(q,a,a+V(.09f+.045f*i,.085f-.004f*i,.02f),.017f,.003f),.012f);} }
static V HEADP; static float HY=.0f,HX=0,HZ=0,BY=.0f; static V id(V p){return p;}
// head space <-> world
static inline V toHead(V p){ p=rY(p,BY); p=p-HEADP; p=rZ(rX(rY(p,HY),HX),HZ); return p; }
static V fromHead(V p){ p=rZ(p,-HZ); p=rX(p,-HX); p=rY(p,-HY); p=p+HEADP; return rY(p,-BY); }
static void head(Acc&A,V p,const Face&F,V(*tw)(V)=fromHead){ V q=mirx(p); int side=p.x<0?-1:1; float j=F.jaw;
  float d=ell(p,V(0,.30f,-.14f),V(.84f,.90f,.93f)); d=smin(d,ell(p,V(0,-.28f,.14f),V(.60f*j,.70f,.66f)),.35f); d=smin(d,ell(p,V(0,-.84f*F.chin,.44f),V(.24f*j,.17f,.2f)),.28f); d=smin(d,ell(q,V(.44f,-.12f,.50f),V(.22f,.17f*F.cheek,.2f)),.22f); if(!F.fem) d=smin(d,cone(q,V(.56f*j,-.42f,.0f),V(.30f*j,-.74f,.36f),.16f,.13f),.2f);
  d=smax(d,-ell(q,V(F.ex,F.ey,F.ez+.32f),V(.29f,.23f,.22f)),.2f); d=smin(d,cone(q,V(.12f,.36f,.80f),V(.60f,.44f,.52f),.075f*F.brow,.06f*F.brow),.16f);
  if(F.noseOn){ float n=F.nose; d=smin(d,cone(p,V(0,.2f,.80f),V(0,-.20f,.98f+.05f*n),.065f*n,.105f*n),.13f); d=smin(d,ell(q,V(.085f*n,-.235f,.90f),V(.075f*n,.065f*n,.09f)),.05f); d=smax(d,-ell(q,V(.055f*n,-.295f,.955f),V(.032f*n,.03f,.05f)),.03f);} 
  if(F.ears){ float e=ell(rY(rZ(q-V(.90f,.02f,-.12f),-.22f),.45f),V(0,0,0),V(.09f,.27f,.17f)); e=smin(e,cone(q,V(.90f,.12f,-.14f),V(.90f+.34f*F.earl,.12f+.52f*F.earl,-.34f),.12f,.012f),.14f); e=smax(e,-ell(rY(rZ(q-V(.95f,.04f,-.06f),-.22f),.45f),V(0,0,0),V(.05f,.19f,.10f)),.06f); d=smin(d,e,.08f);} 
  // mouth: a smile with fangs
  if(F.mouth){ float sm=F.smile; auto my=[&](float x){return -.50f+sm*x*x*4.2f+(.02f*sinf(p.x*3));}; float x=q.x, y=p.y-my(x); float mz=.86f-x*x*.9f; 
    d=smin(d,ell(V(x,y,p.z),V(0,-.0f,mz-.12f),V(.30f,.15f,.16f)),.12f); float gap=.045f*(1-ss(.17f,.31f,x)); float m=max(fabsf(y)-gap-.006f,x-.31f); d=smax(d,-max(m,-(p.z-.45f)),.02f); A.add(MOUTH,max(max(fabsf(y)-.09f,x-.29f),fabsf(p.z-(mz-.17f))-.06f));
    float t=max(max(fabsf(y-.028f)-.028f,x-.25f),fabsf(p.z-(mz-.045f))-.03f); t=smax(t,-(fabsf(fmodf(x+.045f,.09f)-.045f)*-1+.041f),.006f); A.add(TOOTH,t); A.add(TOOTH,cone(V(x,p.y,p.z),V(.165f,my(.165f)+.03f,mz+.005f),V(.158f,my(.165f)-.165f,mz+.035f),.036f,.004f));
    float U=cone(V(x,y,p.z),V(.05f,.062f,mz+.02f),V(.30f,.012f,.83f-.07f),.030f*F.lip,.012f),Lw=cone(V(x,y,p.z),V(.0f,-.072f,mz+.018f),V(.28f,-.014f,.785f),.038f*F.lip,.012f); A.add(F.fem?LIP:SKIN2,min(U,Lw)); }
  A.add(SKIN,d,.05f); eyeAt(A,q,p,V(F.ex,F.ey,F.ez),F.eye,F,tw,side);
  if(F.brows){ float b=F.fem?bez(q,V(.14f,.40f,.90f),V(.38f,.60f,.84f),V(.70f,.44f,.54f),.03f,.008f):bez(q,V(.10f,.36f,.96f),V(.36f,.56f,.86f),V(.70f,.46f,.54f),.062f,.018f); b+=.003f*sinf(q.x*55-q.y*60); A.add(BROW,b);} }
static bool noNeck=false;
static void neckbody(Acc&A,V p,bool fem,int kind){ // the body, in body space. kind 0: suit and tie, 1: armour, 2: gown
  V q=mirx(p); float sw=fem?1.18f:1.62f; float nk=noNeck?9.f:cone(p,V(0,-.8f,-.12f),V(0,-1.75f,-.2f),fem?.27f:.40f,fem?.31f:.50f); A.add(SKIN,nk,.12f);
  float b=cone(q,V(.2f,-2.0f,-.22f),V(sw,-2.32f,-.25f),fem?.36f:.48f,fem?.36f:.50f); b=smin(b,ell(p,V(0,-2.95f,-.12f),V(fem?.98f:1.42f,1.25f,.78f)),.45f); b=smin(b,ell(p,V(0,-4.4f,-.15f),V(fem?.78f:1.22f,1.6f,.66f)),.5f); if(fem)b=smin(b,ell(q,V(.42f,-2.95f,.42f),V(.44f,.42f,.40f)),.25f);
  b=smin(b,cone(q,V(sw,-2.38f,-.25f),V(sw+.42f,-4.6f,-.05f),fem?.33f:.47f,fem?.27f:.40f),.12f); 
  if(kind==0){ float opening=q.x-(.10f+.40f*cl((p.y+3.55f)/1.55f)); float inner=b+.05f; A.add(SHIRT,inner); float jk=b-.035f-.012f*sinf(p.y*3+q.x*2); jk=smax(jk,-max(opening,-(p.z-.05f)),.03f); A.add(SUIT,jk);
    // lapels
    V a=V(.16f,-3.5f,.0f); float lx=q.x-(.10f+.40f*cl((p.y+3.55f)/1.55f)); float lap=max(max(-lx,lx-.34f*ss(-3.65f,-2.6f,p.y)*(p.y>-2.45f?ss(-2.0f,-2.45f,p.y):1)),fabsf(b-.075f)-.035f); lap=max(lap,-(p.z-.0f)); A.add(SUIT,lap*.8f,.01f);
    // collar of the shirt and the tie
    float cw=fabsf(cone(p,V(0,-1.45f,-.16f),V(0,-1.85f,-.2f),.50f,.60f))-.035f; cw=max(cw,max(p.y+1.42f,-(p.y+1.98f+.0f))); cw=smax(cw,-(.0f+ .055f+ .62f*(p.y+1.42f)*-1-q.x)*1.f,.02f); A.add(SHIRT,cw); float tie=bez(p,V(0,-1.95f,.40f),V(0,-2.6f,.80f),V(0,-4.4f,.72f),.09f,.21f); V tq=p; tie=max(ell(p,V(0,-1.92f,.42f),V(.15f,.14f,.12f)),-1e9f); A.add(RED,tie); float tw=.10f+.10f*cl((-2.0f-p.y)/1.4f); A.add(RED,max(max(q.x-tw,p.y+1.98f),fabsf(b-.0f)-.055f)-.012f); }
  if(kind==1){ A.add(DARK,b); float pl=b-.07f; pl=smax(pl,-(fabsf(p.y+3.55f)-.05f),.04f); pl=smax(pl,-(fabsf(q.x-.0f)-.025f),.05f); pl=max(pl,p.y+2.02f+q.x*-.05f); A.add(SUIT,pl); float pad=ell(rZ(q-V(sw+.08f,-2.18f,-.22f),.35f),V(0,0,0),V(.66f,.42f,.62f)); pad=smax(pad,-(ell(rZ(q-V(sw+.02f,-2.5f,-.22f),.35f),V(0,0,0),V(.62f,.42f,.7f))),.05f); A.add(CAPE,pad); A.add(GOLD,max(fabsf(pad)-.03f,fabsf(ell(rZ(q-V(sw+.02f,-2.5f,-.22f),.35f),V(0,0,0),V(.62f,.42f,.7f)))-.05f)); A.add(GOLD,torus(p,V(0,-1.98f,-.18f),nrm(V(0,1,.35f)),fem?.50f:.68f,.055f)); }
  if(kind==2){ float bod=b-.02f; float neckl=p.y+2.35f-.35f*q.x*q.x- (p.z<0?1:0); A.add(SKIN,b+.02f,.1f); A.add(SUIT,smax(bod,neckl,.03f)); A.add(GOLD,max(fabsf(neckl)-.028f,b-.05f)); for(int i=0;i<5;i++) A.add(GOLD,cone(q,V(0,-2.95f-.32f*i,.62f-.02f*i),V(.20f,-3.1f-.32f*i,.60f-.02f*i),.018f,.018f)); } }
static void collar(Acc&A,V p,float hgt=1.f,float wid=1.f,float open=1.15f){ // the tall collar of a cape, red inside, and the cape on the shoulders
  float a=atan2f(fabsf(p.x),p.z+.25f); float y=p.y+2.15f; float top=(.95f+1.15f*ss(open-.1f,open+.35f,a)*mixf(1,.55f,ss(1.5f,2.9f,a)))*hgt; float R=(.70f+.30f*y+.10f*y*y)*wid; float r=sqrtf(p.x*p.x+(p.z+.25f)*(p.z+.25f)*1.15f); float sd=(r-R)*.8f; float lim=max(max(y-top,-y-.25f),(open-a)*r-.0f-.25f*y); float outs=max(fabsf(sd-.03f)-.032f,lim),in=max(fabsf(sd+.03f)-.032f,lim+.02f); A.add(CAPE,outs*.8f); A.add(RED,in*.8f);
  V q=mirx(p); float sh=cone(q,V(.55f,-2.02f,-.42f),V(1.75f*wid,-2.42f,-.38f),.50f,.52f); sh=smin(sh,cone(q,V(1.75f*wid,-2.45f,-.4f),V(2.15f*wid,-5.f,-.45f),.52f,.72f),.3f); sh+=.035f*sinf(q.x*9+q.y*2.2f); sh=smax(sh,-(ell(q,V(.45f,-3.3f,.75f),V(1.15f*wid,2.1f,1.05f))),.15f); A.add(CAPE,sh); A.add(GOLD,ell(q,V(.80f*wid,-2.28f,.28f),V(.13f,.13f,.07f))); A.add(GEM,ell(q,V(.80f*wid,-2.28f,.33f),V(.075f,.075f,.05f))); }
// strands of hair along the head: n locks from the parting to the side
static float lockGroove(V p,float f){return .012f*sinf(p.x*f+3*vn(p*3.f))+.010f*sinf(p.y*f*.8f+p.z*f*.6f);}

#include "shade2.h"
static void begin(float by,V hp,float hy,float hx,float hz){BY=by;HEADP=hp;HY=hy;HX=hx;HZ=hz;}
#define START eyeBest=1e9; V b=rY(p,BY),h=toHead(p),q=mirx(h),bq=mirx(b); (void)q;(void)bq;
// ---------- 1 the vampire of Hungry Vampire
// hair as one soft mass with combed strands. len_: how far down it falls, w: width of the opening for the face
static float comb(float u,float v){ float w=u+.35f*sinf(v*1.7f)+.25f*vn(V(u*.6f,v*1.4f,2)); return .034f*fabsf(sinf(w*2.6f))+.011f*sinf(w*9.f); }
static void hairCap(Acc&A,V h,float up=.0f,float thick=.07f){ float d=ell(h,V(0,.34f,-.20f),V(.90f+thick,.93f+thick,.95f+thick)); d=smax(d,(h.z*.80f-(h.y-.62f-up)*.95f-.42f),.05f); d=smax(d,-(h.y+.55f+.3f*(h.z<-.2f?1:0)),.08f); A.add(HAIR,d+comb(h.z*7+h.y*2,h.x*2),.06f); }
static void mane(Acc&A,V h,float down,float w,float full,float topw,float wave,float part=0){ float y=h.y,t=cl((.35f-y)/(down+.35f)); float x=h.x+wave*sinf(y*2.6f+1)*t; float rx=(1.0f+full)*(1+.16f*sinf(t*3.f)-.22f*t*t),rz=(1.03f+full*.8f)*(1-.12f*t); float zc=h.z+.20f; float cy=max(0.f,y-.30f)/(.96f+full); float r=sqrtf(x*x/(rx*rx)+zc*zc/(rz*rz)+cy*cy); float d=(r-1)*.86f; float a=atan2f(x,zc);
  float wd=y>.12f?w*sqrtf(max(0.f,1-powf((y-.12f)/topw,2.f))):w-.05f*t; float px=h.x-part*ss(.3f,1.f,y); float face=max(fabsf(px)-wd,-(h.z+.05f)); if(y>.12f+topw) face=max(face,(y-.12f-topw)); d=smax(d,-face*.9f,.12f); d=smax(d,-(d+.34f),.05f); float cut=-(y+down+.16f*sinf(a*6)+.10f*sinf(a*13+2)); d=smax(d,cut*.7f,.16f); float g=y>.45f?mixf(comb(a*5,y*3),comb((h.z)*6,h.x*2),ss(.45f,.9f,y)):comb(a*5,y*3); A.add(HAIR,d+g,.04f); }
static void vladMap(Acc&A,V p){ START Face F; F.jaw=1.05f;F.ears=true;F.earl=.8f;F.lidU=.30f;F.lidL=.55f;F.tilt=.10f;F.eye=.275f;F.smile=.05f;F.brow=1.25f; head(A,h,F); neckbody(A,b,false,0); collar(A,b); mane(A,h,.55f,.74f,.05f,.66f,.03f,.10f);
  for(int i=0;i<7;i++){ float t=i/6.f; A.add(HAIR,bez(h,V(.36f-.06f*t,1.16f-.02f*t,.50f-.55f*t),V(-.35f-.1f*t,1.62f-.12f*t,.82f-.7f*t),V(-1.0f,.42f-.10f*t,.50f-.55f*t),.17f,.05f)+comb(h.z*7+h.y*2,h.x),.10f); A.add(HAIR,bez(h,V(.36f-.06f*t,1.16f-.02f*t,.50f-.55f*t),V(.85f,1.40f-.1f*t,.62f-.7f*t),V(1.02f,.35f,.38f-.5f*t),.13f,.05f)+comb(h.z*7+h.y*2,h.x),.10f);} 
  A.add(HAIR,bez(h,V(.32f,1.10f,.66f),V(-.35f,1.22f,1.12f),V(-.86f,.40f,.74f),.13f,.02f)+comb(h.y*8,h.x),.06f); A.add(HAIR,bez(h,V(.30f,1.08f,.68f),V(-.05f,1.02f,1.10f),V(-.55f,.66f,.96f),.07f,.01f),.04f);
  // full beard and moustache
  float bd=ell(h,V(0,-.52f,.16f),V(.72f,.62f,.72f)); bd=smin(bd,ell(h,V(0,-1.02f,.42f),V(.40f,.36f,.36f)),.25f); bd=smax(bd,(h.y+.30f-.50f*fabsf(h.x)*fabsf(h.x)*2.2f),.06f); bd=smax(bd,-ell(h,V(0,-.505f,1.0f),V(.27f,.115f,.4f)),.04f); bd+=.022f*sinf(h.x*30+4*vn(h*4.f))*ss(.2f,-.6f,h.y)+.012f*sinf(h.x*57); A.add(HAIR,bd); for(int i=0;i<7;i++){float x=-.36f+.12f*i; A.add(HAIR,bez(h,V(x*.9f,-.95f,.66f-x*x*.8f),V(x*1.1f,-1.25f,.72f-x*x*.8f),V(x*.55f,-1.62f+x*x*1.3f,.60f),.12f,.012f),.06f);} 
  A.add(HAIR,bez(q,V(.02f,-.31f,1.03f),V(.24f,-.30f,.99f),V(.46f,-.56f,.70f),.072f,.04f)+.008f*sinf(h.x*60),.03f); A.add(HAIR,cone(q,V(.62f,-.45f,.32f),V(.80f,.15f,.12f),.10f,.05f),.06f); }
static V basicPaint(int m,V p,V c){ V h=toHead(p); const Look&L=C->L; if(m==SKIN){ float r=len(V((fabsf(h.x)-.36f)*1.0f,(h.y-.06f)*1.15f,0)); c=mix(c,L.blush,.55f*ss(.46f,.22f,r)*(h.z>.2f?1:0)); c=mix(c,L.blush,.28f*ss(.2f,.05f,len(h-V(0,-.22f,1.0f)))); c=mix(c,L.blush,.30f*ss(.26f,.08f,len(mirx(h)-V(.50f,-.20f,.62f)))); c=c*(.985f+.03f*vn(p*9.f)); } if(m==SUIT){ c=c*(.93f+.10f*vn(V(p.x*60,p.y*60,1))); } if(m==CAPE) c=c*(.9f+.2f*vn(p*5.f)); return c; }
static V vladPaint(int m,V p,V c){ c=basicPaint(m,p,c); if(m==RED&&fabsf(rY(p,BY).x)<.3f&&rY(p,BY).z>.2f){ V b=rY(p,BY); float s=sinf((b.x+b.y*.6f)*26); c=mix(c,c*.45f,ss(.2f,.5f,s)); } return c; }
// the countess
static void longHair(Acc&A,V h,V q,float L1=1.f,float parting=0){ (void)q; mane(A,h,2.35f*L1,.76f,.07f,.74f,.09f,parting); }
static void noctMap(Acc&A,V p){ START Face F; F.fem=true;F.jaw=.84f;F.chin=.95f;F.nose=.72f;F.eye=.315f;F.lidU=.52f;F.lidL=.55f;F.tilt=.16f;F.lip=1.5f;F.smile=.12f;F.brow=.6f;F.earl=.8f; head(A,h,F); neckbody(A,b,true,2); collar(A,b,1.05f,.88f); longHair(A,h,q,1.f,.18f); A.add(HAIR,bez(h,V(.18f,1.20f,.62f),V(-.45f,1.15f,1.12f),V(-.92f,.25f,.60f),.15f,.05f)+comb(h.y*8,h.x),.06f); A.add(HAIR,bez(h,V(.18f,1.20f,.62f),V(.62f,1.12f,1.0f),V(.94f,.20f,.52f),.13f,.05f)+comb(h.y*7,h.x),.05f); A.add(GOLD,torus(b,V(0,-1.62f,-.16f),nrm(V(0,1,.25f)),.325f,.045f)); A.add(GEM,ell(b,V(0,-1.72f,.19f),V(.10f,.13f,.07f))); A.add(GOLD,ell(b,V(0,-1.72f,.165f),V(.13f,.16f,.06f))); A.add(GEM,ell(q,V(.98f,-.42f,-.05f),V(.055f,.11f,.055f))); }
// ---------- 2 insects
static V bugPaint(int m,V p,V c){ V h=toHead(p); const Look&L=C->L; if(m==EYE){ return c; } if(m==GEM){ V q=nrm(p-EC); float id; float u=atan2f(q.x,q.z)*9,v=asinf(cl(q.y,-1,1))*9; float d=hexd(u,v,&id); V a=mix(L.iris*.25f,L.iris*1.3f,cl(.55f+q.y*.8f)); c=mix(V(.02f,.0f,.02f),a*(.8f+.4f*id),ss(.03f,.12f,d)); return c; } if(m==SKIN||m==SKIN2){ float s=vn(h*7.f); c=mix(c,c*V(.55f,.75f,.9f),ss(.5f,.8f,s)*.6f); float f=.5f+.5f*sinf(h.y*3+h.x*2); c=mix(c,L.blush,.35f*f);} if(m==CAPE){ V b=rY(p,BY); c=mix(c,L.blush,.35f*(.5f+.5f*sinf(b.y*4+fabsf(b.x)*5))); } return c; }
static void bugHead(Acc&A,V p,V h,V q,bool fem){ float d=ell(h,V(0,.30f,-.10f),V(.86f,.74f,.80f)); d=smin(d,ell(h,V(0,-.35f,.30f),V(fem?.42f:.50f,.62f,.50f)),.4f); d=smin(d,cone(h,V(0,.95f,.35f),V(0,-.15f,.78f),.12f,.14f),.15f); d=smax(d,-(fabsf(ell(h,V(0,.45f,-.35f),V(.95f,.85f,.75f)))-.015f),.04f); A.add(SKIN,d); A.add(SKIN2,ell(q,V(.16f,-.32f,.76f),V(.20f,.24f,.14f)),.08f); 
  V ec(.60f,.26f,.42f),er=fem?V(.40f,.50f,.40f):V(.42f,.46f,.40f); V w=ec; float side=h.x<0?-1:1; w.x*=side; EC=fromHead(w); float e=ell(rZ(q-ec,-.42f),V(0,0,0),er); A.add(GEM,e); A.add(SKIN2,max(fabsf(e-.01f)-.04f,(q.z-ec.z+.10f)),.03f); for(int i=0;i<3;i++) A.add(GEM,ball(h,V((i-1)*.15f,.78f+(i==1)*.10f,.68f),.062f));
  // jaws that open sideways, with fangs
  A.add(SKIN2,bez(q,V(.34f,-.62f,.52f),V(.58f,-1.02f,.86f),V(.14f,-1.14f,1.0f),.15f,.05f),.06f); for(int i=0;i<3;i++) A.add(TOOTH,cone(q,V(.44f-.12f*i,-.93f-.06f*i,.80f+.06f*i),V(.30f-.11f*i,-.80f-.05f*i,.90f+.05f*i),.04f,.004f)); A.add(TOOTH,bez(q,V(.10f,-.74f,.76f),V(.13f,-.95f,.92f),V(.09f,-1.16f,.90f),.055f,.004f)); A.add(MOUTH,ell(h,V(0,-.78f,.64f),V(.22f,.16f,.16f))); }
static void krixMap(Acc&A,V p){ START bugHead(A,p,h,q,false); for(int i=0;i<4;i++) A.add(SKIN2,torus(b,V(0,-1.0f-.22f*i,-.14f),nrm(V(0,1,.15f)),.24f+.05f*i,.13f),.03f); neckbody(A,b,false,1);
  // feelers with joints
  float t; float a=bez(q,V(.26f,.98f,.35f),V(.42f,1.75f,.75f),V(1.35f,1.85f,.35f),.075f,.022f,&t,14); a-=.016f*fabsf(sinf(t*44)); A.add(SKIN2,a);
  for(int i=0;i<4;i++) A.add(HORN,cone(h,V(0,1.02f-.14f*i,-.05f-.24f*i),V(0,1.42f-.18f*i,-.28f-.34f*i),.12f,.008f),.08f);
  // wing cases as a cape, and spiky shoulders
  float w=ell(rZ(bq-V(1.25f,-2.5f,-.85f),.62f),V(0,0,0),V(.85f,2.1f,.34f)); A.add(CAPE,w); A.add(GOLD,max(fabsf(w)-.03f,fabsf(bq.x*.8f+b.y*.45f-.32f)-.03f)); for(int i=0;i<3;i++) A.add(HORN,cone(bq,V(1.42f+.32f*i,-1.98f-.16f*i,-.15f),V(1.72f+.42f*i,-1.45f-.18f*i,-.22f),.13f,.01f)); collar(A,b,.55f,1.0f,1.35f); 
  // a claw raised
  }
static void vespMap(Acc&A,V p){ START bugHead(A,p,h,q,true); for(int i=0;i<4;i++) A.add(SKIN2,torus(b,V(0,-1.0f-.2f*i,-.14f),nrm(V(0,1,.15f)),.16f+.03f*i,.11f),.03f); neckbody(A,b,true,1); 
  // feelers like feathers
  float t; float a=bez(q,V(.24f,.92f,.38f),V(.45f,1.75f,.70f),V(1.45f,2.0f,.25f),.05f,.018f,&t,14); A.add(FUR,a); for(int i=1;i<13;i++){ float u=i/13.f; V A0(.24f,.92f,.38f),B0(.45f,1.75f,.70f),C0(1.45f,2.0f,.25f); V c=A0*((1-u)*(1-u))+B0*(2*u*(1-u))+C0*(u*u); float l=.34f*sinf(u*2.9f)+.06f; A.add(FUR,cone(q,c,c+V(.10f,-l,.05f),.026f,.006f)); A.add(FUR,cone(q,c,c+V(-.12f*l,l*.95f,.05f),.026f,.006f)); }
  // a collar of thick fur
  for(int i=0;i<15;i++){ float an=-2.9f+5.8f*i/14.f; V c(sinf(an)*.78f,-1.72f+.12f*cosf(an*3),-.22f+cosf(an)*.62f); A.add(FUR,ball(b,c,.30f),.12f); V o(sinf(an)*1.2f,-1.98f,-.22f+cosf(an)*.95f); A.add(FUR,ball(b,o,.27f),.12f);} float fz=A.d[FUR]; if(fz<.2f) A.d[FUR]=fz+.05f*(vn(p*V(22,9,22))-.5f)+.03f*(vn(p*34.f)-.5f);
  float w=ell(rZ(bq-V(1.75f,-2.0f,-1.0f),.95f),V(0,0,0),V(1.15f,2.3f,.12f)); A.add(CAPE,w); }
static V vespPaint(int m,V p,V c){ if(m==CAPE){ V b=mirx(rY(p,BY)); const Look&L=C->L; V e=b-V(2.0f,-1.7f,0); float r=len(V(e.x,e.y,0)); c=mix(L.cape,L.fur,.5f*ss(.4f,.7f,vn(V(b.x*2.2f,b.y*2.2f,3)))); c=mix(c,V(.02f,.01f,.03f),ss(.62f,.58f,r)); c=mix(c,L.iris,ss(.44f,.40f,r)); c=mix(c,V(.02f,.01f,.03f),ss(.24f,.20f,r)); float v=fabsf(sinf(atan2f(b.y+2.6f,b.x-.4f)*13)); c=mix(c,L.cape*.3f,ss(.18f,.05f,v)*.8f); return c;} return bugPaint(m,p,c);} 
// ---------- 3 cyborgs: half of the face is a machine
static V cybPaint(int m,V p,V c){ V h=toHead(p); const Look&L=C->L;
  if(m==SKIN){ c=basicPaint(m,p,c); float n=fbm(h*2.6f); c=c*mixf(.62f,1.12f,ss(.3f,.65f,n)); float r=fabsf(vn(h*3.1f+V(5,2,8))-.5f); float r2=fabsf(vn(h*6.f+V(1,7,3))-.5f); c=mix(c,L.lip*.6f,.55f*max(ss(.035f,.0f,r),.6f*ss(.03f,.0f,r2))*ss(-.55f,.25f,h.x+.35f*h.y)); } // dark veins that grow towards the machine
  if(m==METAL){ float l=min(fabsf(sinf(h.y*9+1)),fabsf(sinf(h.x*7+h.y*3))); c=mix(c,c*.25f,ss(.10f,.03f,l)*.8f)*.40f; } if(m==SUIT){ V b=rY(p,BY); float d=hexd(b.x*9,b.y*9); c=mix(c*.4f,c,ss(.02f,.09f,d)); } return c; }
// a ribbed hose with a steel ring where it goes in, and a thin wire
static void hose(Acc&A,V p,int m,V a,V b,V c,float r,float ribs=46){ float t; float d=bez(p,a,b,c,r,r*.92f,&t,12); if(d<.12f) d-=r*.22f*fabsf(sinf(t*ribs)); A.add(m,d*.8f); V ax=nrm(b-a); A.add(METAL,torus(p,a+ax*(r*.5f),ax,r*1.25f,r*.42f)); }
static void wire(Acc&A,V p,int m,V a,V b,V c,float r=.021f){ A.add(m,bez(p,a,b,c,r,r,0,12)); A.add(DARK,ball(p,a,r*2.1f)); A.add(DARK,ball(p,c,r*2.1f)); }
static void port(Acc&A,V p,V c,V n,float r){ n=nrm(n); A.add(METAL,torus(p,c,n,r,r*.3f)); V v=p-c; float h=dot(v,n); float l=len(v-n*h); A.add(DARK,max(l-r,fabsf(h)-.03f)); }
static void half(Acc&A,V h,bool fem){ float seam=h.x-.02f+.05f*sinf(h.y*6); // his left half (right in the picture) is steel
  float s=A.d[SKIN]; float mt=smax(s-.03f,-seam+.03f,.03f); A.d[SKIN]=smax(s,seam-.0f,.02f); mt=smax(mt,-ell(h,V(.36f,.10f,.98f),V(.26f,.24f,.36f)),.04f); A.add(METAL,mt); A.add(DARK,max(s+.035f,-seam)); float ck=fabsf(h.y+.30f-.2f*h.x)-.012f; A.cut(METAL,max(ck,-(h.x-.3f)),.02f); A.cut(METAL,max(fabsf(h.x-.50f-.12f*h.y)-.012f,-(h.y-.42f)),.02f);
  for(int i=0;i<4;i++) A.add(DARK,ell(h,V(.62f-.02f*i,-.42f-.09f*i,.45f+.03f*i),V(.07f,.022f,.10f))); (void)fem;
  // the lens instead of the eye
  V c(.36f,.10f,.66f); A.add(METAL,torus(h,c+V(.02f,0,.18f),nrm(V(.12f,0,1)),.215f,.05f)); A.add(DARK,max(ball(h,c+V(.02f,0,.0f),.24f),-1.f)); A.add(GLOW,ball(h,c+V(.035f,0,.15f),.115f)); A.add(METAL,torus(h,c+V(.03f,0,.20f),nrm(V(.12f,0,1)),.135f,.018f)); for(int i=0;i<5;i++){float a=i*1.2566f; A.add(GOLD,ball(h,c+V(.02f+.215f*cosf(a),.215f*sinf(a),.235f),.026f));} }
static void eyeOnly(Acc&A,V h,Face F){ (void)h;(void)A;(void)F; }
static void noHairFace(Acc&A,V h){ A.d[EYE]=max(A.d[EYE],h.x); A.d[LID]=max(A.d[LID],h.x); A.d[BROW]=max(A.d[BROW],h.x); }
static void voltMap(Acc&A,V p){ START Face F; F.jaw=1.15f;F.eye=.275f;F.lidU=.26f;F.lidL=.5f;F.tilt=.12f;F.brow=1.3f;F.smile=.07f;F.earl=.8f;F.brows=false; head(A,h,F); if(h.x>.02f){A.cut(EYE,.3f,0);} neckbody(A,b,false,1); noHairFace(A,h); half(A,h,false);
  // a bald skull with a steel rail, ports, hoses and wires
  hose(A,h,DARK,V(.66f,-.40f,.40f),V(1.10f,-.95f,.72f),V(.40f,-1.62f,.16f),.095f,40); hose(A,h,METAL,V(.80f,-.24f,.02f),V(1.42f,-.95f,.20f),V(.46f,-1.72f,-.10f),.085f,44); hose(A,h,DARK,V(-.64f,-.50f,.22f),V(-1.10f,-1.0f,.55f),V(-.36f,-1.58f,.14f),.08f,40);
  wire(A,h,RED,V(.48f,-.66f,.44f),V(.66f,-1.05f,.78f),V(.26f,-1.40f,.28f),.028f); wire(A,h,GOLD,V(.72f,.00f,.44f),V(1.12f,-.45f,.62f),V(.62f,-.52f,.34f),.024f); wire(A,h,RED,V(-.52f,-.70f,.30f),V(-.72f,-1.10f,.62f),V(-.26f,-1.36f,.26f),.026f);
   port(A,h,V(-.34f,-1.38f,.30f),V(-.4f,0,1),.08f);
  for(int i=0;i<4;i++){ float t; float d=bez(bq,V(.42f+.05f*i,-.72f,-.35f-.12f*i),V(.75f+.1f*i,-1.3f,-.2f-.1f*i),V(.62f+.16f*i,-2.15f,.05f-.12f*i),.075f,.075f,&t,10); A.add(i%2?METAL:DARK,d-.012f*fabsf(sinf(t*40))); }
  A.add(METAL,ell(h,V(-.93f,.02f,-.12f),V(.07f,.2f,.2f))); collar(A,b,.95f,1.05f); A.add(GLOW,ell(b,V(0,-3.0f,.72f),V(.22f,.22f,.12f))); A.add(METAL,torus(b,V(0,-3.0f,.74f),V(0,0,1),.26f,.05f)); hose(A,bq,DARK,V(.26f,-2.92f,.72f),V(.95f,-2.55f,1.05f),V(1.62f,-2.28f,.0f),.07f,40); wire(A,bq,RED,V(.27f,-3.05f,.74f),V(1.0f,-3.0f,1.15f),V(1.66f,-2.40f,.05f),.028f); }
static void nyxMap(Acc&A,V p){ START Face F; F.fem=true;F.jaw=.84f;F.nose=.72f;F.eye=.31f;F.lidU=.50f;F.lidL=.55f;F.tilt=.14f;F.lip=1.45f;F.smile=.10f;F.brow=.6f;F.ears=false; head(A,h,F); neckbody(A,b,true,1); noHairFace(A,h); half(A,h,true);
  // bald as well: a glowing seam over the skull, discs for ears, hoses that run back and down
  float sk=ell(h,V(0,.30f,-.14f),V(.86f,.92f,.95f)); A.add(GLOW,max(fabsf(sk)-.016f,max(fabsf(h.x-.30f-.10f*sinf(h.y*4))-.020f,-(h.y-.62f)))); A.add(METAL,torus(q,V(.90f,.02f,-.1f),V(1,0,0),.22f,.07f)); A.add(GLOW,ell(q,V(.92f,.02f,-.1f),V(.05f,.13f,.13f)));
  hose(A,h,DARK,V(.54f,-.40f,.40f),V(.98f,-.90f,.66f),V(.28f,-1.58f,.10f),.075f,40); hose(A,h,METAL,V(.76f,-.20f,.0f),V(1.30f,-.90f,.12f),V(.32f,-1.68f,-.10f),.07f,44); hose(A,h,DARK,V(-.56f,-.44f,.16f),V(-1.02f,-.98f,.42f),V(-.26f,-1.56f,.08f),.065f,40);
  wire(A,h,GLOW,V(.36f,-.66f,.42f),V(.52f,-1.0f,.72f),V(.18f,-1.36f,.18f),.020f); wire(A,h,RED,V(-.40f,-.66f,.30f),V(-.62f,-1.05f,.56f),V(-.18f,-1.34f,.16f),.023f);

  for(int i=0;i<3;i++){ float t; float c=bez(bq,V(.30f+.05f*i,-.85f,-.3f-.1f*i),V(.52f+.08f*i,-1.3f,-.2f),V(.45f+.14f*i,-2.05f,.02f-.1f*i),.05f,.05f,&t,10); A.add(i%2?METAL:DARK,c-.01f*fabsf(sinf(t*40))); } collar(A,b,.95f,.88f); A.add(GLOW,ell(b,V(0,-2.75f,.70f),V(.15f,.15f,.12f))); A.add(METAL,torus(b,V(0,-2.75f,.74f),V(0,0,1),.18f,.04f)); hose(A,bq,DARK,V(.18f,-2.70f,.74f),V(.75f,-2.40f,1.05f),V(1.22f,-2.22f,-.05f),.05f,40); }
