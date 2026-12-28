#include "common.h"
// ---- the count: black steel with gold scrolls, a collar like a bat's wing, a cape
static bool FEM=false; static float RA[5]={1.48f,1.84f,2.24f,2.70f,3.1416f},RH[5]={8.50f,8.98f,8.92f,8.70f,8.60f}; static float OPB=.62f,RW=1.f; static V PC0(2.26f,6.06f,.16f); static float PS=1.f;
static float collarTop(float a,int*k=0,float*t=0){ int i=0; while(i<3&&a>RA[i+1])i++; float u=cl((a-RA[i])/(RA[i+1]-RA[i])); if(k)*k=i; if(t)*t=u; return mixf(RH[i],RH[i+1],u)-.46f*4*u*(1-u)*(1-.25f*fabsf(2*u-1)); }
static float R0(float y){ float v=y-6.2f; return (1.00f+.12f*v+.135f*v*v)*(1+(RW-1)*ss(6.1f,7.4f,y)); }
static float bq_(V p){return fabsf(p.x);}
static void collarAll(Acc&A,V p){ if(p.y<5.9f||p.y>9.4f) return; float zc=.06f-.16f*(p.y-6.2f); float x=fabsf(p.x),z=p.z-zc; float a=atan2f(x,z),r=sqrtf(x*x+z*z*1.08f); float R=R0(p.y); int k;float t; float top=collarTop(a,&k,&t); float op=mixf(OPB,RA[0],ss(6.2f,8.0f,p.y)); float sd=(r-R-.05f*sinf(3.1416f*t)*ss(6.6f,8.2f,p.y))*.80f; float lim=max(max(p.y-top,6.12f-p.y),(op-a)*r); 
  A.add(CAPE,max(fabsf(sd-.022f)-.021f,lim)*.75f); A.add(RED,max(fabsf(sd+.020f)-.020f,lim+.012f)*.75f);
  for(int i=0;i<5;i++){ float h=RH[i]; float da=(a-RA[i])*r; if(i==0) da=(a-op)*r; float w=mixf(.060f,.026f,ss(6.2f,h,p.y)); float over=max(0.f,p.y-h); float d=sqrtf(da*da+sd*sd+over*over)-w; d=max(d,6.10f-p.y); bool tip=p.y>h-.34f; A.add(DARK,max(d,p.y-(h-.30f))*.75f); (void)tip; }
  // golden claws at the tips
  for(int i=0;i<5;i++){ float h=RH[i],aa=i==0?mixf(OPB,RA[0],ss(6.2f,8.0f,h)):RA[i]; auto P=[&](float y,float out){ float rr=R0(y)+out,zz=.06f-.16f*(y-6.2f); return V(sinf(aa)*rr,y,zz+cosf(aa)*rr/1.04f); }; V q=V(x,p.y,p.z); if(i==4) q=p; float tt; float d=bez(q,P(h-.36f,0),P(h-.05f,.0f),P(h+.22f,.10f),.040f,.004f,&tt,8); A.add(GOLD,d); V c=P(h-.33f,0); A.add(GOLD,torus(q,c,nrm(P(h-.2f,0)-P(h-.4f,0)),.040f,.020f)); }
}
static V pc(int i){return PC0+V(.09f*i,-.27f*i,0)*PS;} static V pu(V b,int i){return rZ(b-pc(i),-(.30f+.17f*i))*(1/PS);}
static float plateE(V u,int i){ return ell(u,V(),V(1.00f-.03f*i,.62f-.01f*i,.98f-.03f*i)); }
static float plateCut(V u,int i,float*s){ float a=atan2f(u.z,u.x+.25f); if(s)*s=a; float k=a/.52f+.5f; k-=floorf(k); return -(u.y+.10f+.10f*u.x*u.x-.10f*sinf(3.1416f*k)); }
static float chestO(V p){ if(FEM){ float o=smin(GB.at(p)-.075f,ell(p,V(0,4.75f,.30f),V(1.32f,1.45f,1.16f)),.35f); o=smin(o,ell(V(fabsf(p.x),p.y,p.z),V(.52f,4.95f,.85f),V(.66f,.70f,.66f)),.35f); return o; } float o=smin(GB.at(p)-.10f,ell(p,V(0,4.95f,.22f),V(1.62f,1.62f,1.13f)),.35f); return o-.055f*ss(.26f,.0f,fabsf(p.x))*ss(.5f,1.f,p.z); }
static float chestC(V p){ float x=fabsf(p.x); if(FEM) return max(p.y-(5.74f+.95f*ss(.0f,1.5f,x)-.22f*ss(.35f,.0f,x)),x-1.50f); return max(p.y-(6.10f+.34f*ss(.25f,1.25f,x)),x-1.78f); }
static float chestT(V p){ return p.z>.35f?Tc.at(p.x/3.05f+.5f,(6.36f-p.y)/2.29f):0; }
static float band(float o,float c,float w,float th){ return smax(fabsf(o)-th,fabsf(c)-w,.012f); }
static void brooch(Acc&A,V u,float r0,float gz){ float r=sqrtf(u.x*u.x+u.y*u.y),an=atan2f(u.y,u.x); A.add(GOLD,smax(ell(u,V(),V(r0,r0,.42f*r0))-.06f*r0*fabsf(sinf(an*8))*ss(.4f*r0,.8f*r0,r),-ell(u,V(0,0,.42f*r0),V(.5f*r0,.5f*r0,.28f*r0)),.02f)); A.add(GEM,ell(u,V(0,0,gz*r0),V(.47f*r0,.47f*r0,.34f*r0))); }
static void countess(Acc&A,V p,V q,float bd){
  // choker: a filigree band with a drop
  { float yy=p.y+.34f*(p.z-.3f); float o=bd-.030f,c=yy-6.76f; if(fabsf(c)<.4f&&q.x<1.1f){ float a=atan2f(p.x,p.z-.2f); float t=Tl.at(fmodf(a*.42f+5,1.f),cl((c+.13f)/.26f,0,.999f)); A.add(GOLD,smax(fabsf(o)-.016f-.020f*t,fabsf(c)-.12f,.01f)); A.add(GOLD,rnd(c-.12f,o,.022f)); A.add(GOLD,rnd(c+.12f,o,.022f)); float k=a*6.5f; float f=(k-floorf(k)-.5f)/6.5f*.72f; A.add(GEM,sqrtf(f*f+c*c*.8f+max(0.f,o-.01f)*max(0.f,o-.01f)*1.f)-.038f); } }
  // necklace: chain in two rows with drops, a big stone in the middle
  for(int r=0;r<2;r++){ const int n=22; V last; for(int i=0;i<=n;i++){ float t=(float)i/n,x=mixf(-1.f,1.f,t)*(.78f+.16f*r),k=1-x*x/((.78f+.16f*r)*(.78f+.16f*r)); V c(x,6.42f-(.42f+.26f*r)*k,.62f); c.z=.55f+.62f*sqrtf(max(0.f,k)); for(int j=0;j<6;j++) c.z-=(GB.at(c)-.045f)*.9f; if(fabsf(p.y-c.y)<.4f&&fabsf(p.x-c.x)<.4f){ if(i) A.add(GOLD,link(p,last,c,.030f,.011f,i)); if(i%2==0&&i>2&&i<n-2&&r==1){ V e=c+V(0,-.085f,.015f); A.add(GOLD,ball(p,c+V(0,-.03f,.01f),.022f)); A.add(GEM,ell(p,e,V(.030f,.050f,.028f))); } } last=c; } }
  { V c(0,5.62f,1.2f); for(int j=0;j<8;j++) c.z-=(GB.at(c)-.07f)*.9f; V u=p-c; u.y*=.80f; brooch(A,u,.21f,.10f); }
  // diadem: a thin band on the brow, a crown of thorns that rises to the middle, a stone
  { float yb=8.80f+.20f*q.x*q.x; float o=bd-.030f,c=p.y-yb; { static V t0; static bool in=false; static std::mutex m; if(!in){ std::lock_guard<std::mutex> g(m); if(!in){ V a(0,8.84f,1.8f); for(int j=0;j<8;j++) a.z-=(GB.at(a)-.030f)*.9f; t0=a; in=true; } } if(q.x<.75f&&fabsf(p.z-t0.z)<.75f&&p.y>8.4f) A.add(GOLD,bez(p,t0+V(0,.05f,0),t0+V(0,.32f,.06f),t0+V(0,.68f,.02f),.036f,.010f)); } if(p.z>.2f&&fabsf(o)<.4f){ A.add(GOLD,max(rnd(c,o,.022f),-(p.z-.45f))); A.add(GOLD,max(rnd(c-.055f,o,.014f),-(p.z-.45f))); for(int i=0;i<6;i++){ float x=.085f+.095f*i; float h=.50f-.066f*i; V a(x,8.82f+.2f*x*x,1.6f); for(int j=0;j<8;j++) a.z-=(GB.at(a)-.030f)*.9f; V b2=a+V(.030f+.01f*i,h*.6f,.03f),e=a+V(-.01f,h,.0f); A.add(GOLD,bez(q,a,b2,e,.027f,.009f)); if(i%2==0) A.add(GEM,ball(q,a+V(0,.055f,.022f),.028f)); } V a(0,8.84f,1.8f); for(int j=0;j<8;j++) a.z-=(GB.at(a)-.030f)*.9f; V u=p-(a+V(0,.02f,.03f)); u.y*=.8f; brooch(A,u,.125f,.12f); V d=a+V(0,-.155f,.025f); A.add(GEM,ell(p,d,V(.030f,.055f,.030f))); A.add(GOLD,ball(p,d+V(0,.065f,0),.018f)); } }
}
static void vladMap(Acc&A,V p){ V q=mirx(p); float bd=GB.at(p); 
  // doublet
  if(FEM) A.add(SUIT,max(bd-.030f,max(p.y-(5.74f+.95f*ss(.0f,1.5f,q.x)-.22f*ss(.35f,.0f,q.x))+.03f,4.2f-p.y))); else A.add(SUIT,max(bd-.035f-.010f*Tb.at(fmodf(p.x*.8f+8,1.f),fmodf(p.y*.8f+8,1.f)),p.y+.18f*(p.z-.2f)-6.90f));
  // breastplate
  { float o=chestO(p),c=chestC(p); A.add(METAL,smax(o-.024f*chestT(p),c,.03f)); A.add(GOLD,rnd(c+.03f,o,.040f)); float c2=c+.15f; A.add(GOLD,rnd(c2,o,.013f)); }
  // gorget
  if(!FEM) for(int i=0;i<2;i++){ float yy=p.y+.20f*(p.z-.2f); float o=bd-(.075f+.035f*(1-i)); float hi=6.56f+.20f*i,lo=6.24f+.20f*i; float c=max(max(yy-hi,lo-yy),q.x-1.35f); A.add(METAL,smax(fabsf(o)-.022f,c,.02f)); A.add(GOLD,rnd(yy-hi+.01f,o,.032f)); if(fabsf(o)<.2f&&fabsf(yy-hi+.12f)<.2f){ float a=atan2f(p.x,p.z-.2f)*9; float f=(a-floorf(a)-.5f)/9*.8f; A.add(GOLD,sqrtf(f*f+(yy-hi+.115f)*(yy-hi+.115f)+o*o)-.030f); } }
  // shoulders
  for(int i=0;i<4;i++){ V u=pu(q,i); float s; float E=plateE(u,i),cb=plateCut(u,i,&s); float orn=0; if(fabsf(E)<.12f) orn=i==0?Tb.at(fmodf(u.x*.62f+8.25f,1.f),fmodf(u.z*.62f+8.30f,1.f)):0; float k=s/.52f+.5f; k-=floorf(k); float rib=ss(.09f,.0f,min(k,1-k)); if(fabsf(E)<.12f) orn=max(orn,Tl.at(fmodf(s*.30f+5,1.f),cl((.34f+cb)/.36f,0,.999f))*(cb<-.05f&&cb>-.34f?1:0)); A.add(METAL,smax(fabsf(E-.022f*rib)-.026f-.020f*orn,cb,.02f)*.85f); A.add(GOLD,rnd(cb+.025f,E,.036f)*.85f); 
    if(i<3) for(int j=-1;j<2;j++){ V n(.55f,.42f,.42f*j); n=nrm(n); } }
  for(int j=0;j<3;j++){ V a=FEM?PC0+V(.08f,.44f,.20f-.26f*j):V(2.36f,6.62f,.42f-.34f*j); A.add(GOLD,torus(q,a+V(.02f,.02f,0),nrm(V(.35f,1,0)),(.085f-.008f*fabsf(j-1.f))*PS,.026f*PS)); A.add(METAL,bez(q,a,a+V(.10f,.32f,0)*PS,a+V(.40f,.62f+.08f*(j==1),-.05f)*PS,.085f*PS,.004f)); }
  // cape over the shoulders and down at the sides
  { float n=vn(p*1.3f); float f=.045f*sinf(9*q.x+5*n+1.6f*p.y)+.022f*sinf(21*q.x+8*n); float o=bd-.15f-f; float c=max(p.y-(FEM?6.6f:6.95f),((FEM?1.42f:1.18f)+.36f*(6.3f-p.y)+.06f*sinf(p.y*4))-q.x-(p.z<.0f?3:0)); A.add(CAPE,smax(fabsf(o)-.03f,c,.03f)*.8f); A.add(RED,max(fabsf(o+.05f)-.02f,c+.02f)*.8f); if(p.z>0) A.add(GOLD,rnd(c+.02f,o,.028f)*.8f); }
  collarAll(A,p);
  // clasps, chain, stone
  if(FEM){ countess(A,p,q,bd); return; }
  { V c(1.10f,6.27f,.98f); V u=rY(q-c,-.55f); float r=sqrtf(u.x*u.x+u.y*u.y),an=atan2f(u.y,u.x); A.add(GOLD,smax(ell(u,V(),V(.25f,.25f,.11f))-.016f*fabsf(sinf(an*8))*ss(.1f,.2f,r),-(ell(u,V(0,0,.11f),V(.125f,.125f,.07f))),.02f)); A.add(GEM,ell(u,V(0,0,.05f),V(.115f,.115f,.085f))); }
  if(p.y>5.2f&&p.y<6.5f&&p.z>.6f){ const int n=13; V last; for(int i=0;i<=n;i++){ float t=(float)i/n,x=mixf(-.98f,.98f,t),k=1-4*(t-.5f)*(t-.5f); V c(x,6.20f-.50f*k,1.00f+.52f*sqrtf(max(0.f,k))*1.f); if(i) A.add(GOLD,link(p,last,c,.052f,.017f,i)); last=c; } }
  { V c(0,5.52f,1.53f); V u=p-c; float r=sqrtf(u.x*u.x+u.y*u.y*.72f),an=atan2f(u.y,u.x); float o=ell(u,V(),V(.27f,.32f,.09f)); A.add(GOLD,smax(o-.018f*fabsf(sinf(an*7))*ss(.12f,.2f,r),-ell(u,V(0,0,.10f),V(.15f,.185f,.08f)),.02f)); A.add(GEM,ell(u,V(0,0,.03f),V(.145f,.18f,.115f))); 
    // wings beside the stone
    float x=fabsf(u.x)-.22f; float w=max(u.y-(.16f+.10f*sinf(cl(x/.55f)*3.f)),-(u.y+.10f-.16f*fabsf(sinf(x*11))*ss(0,.1f,x)-.20f*cl(x/.6f))); w=max(max(w,-x-.05f),x-.55f); A.add(GOLD,smax(w,fabsf(u.z+.03f+.10f*x)-.035f,.03f)); A.add(GOLD,torus(p,V(0,5.88f,1.52f),V(1,0,0),.055f,.018f)); }
}
static V vladPaint(int m,V p,V c){ V q=mirx(p); V gold=RGB(222,168,84),st=RGB(84,88,104); if(m==METAL){ float t=0; if(q.x<1.7f&&p.z>.35f&&p.y<6.5f&&fabsf(chestO(p))<.06f) t=chestT(p); float g=fbm(p*5.f); V k=st*mixf(.55f,1.25f,g); for(int i=0;i<4;i++){ V u=pu(q,i); float s; float E=plateE(u,i),cb=plateCut(u,i,&s); if(fabsf(E)<.09f&&cb<.02f){ float o=i==0?Tb.at(fmodf(u.x*.62f+8.25f,1.f),fmodf(u.z*.62f+8.30f,1.f)):0; if(cb<-.05f&&cb>-.34f) o=max(o,Tl.at(fmodf(s*.30f+5,1.f),cl((.34f+cb)/.36f,0,.999f))); t=max(t,o); break; } } return mix(k,gold,ss(.35f,.55f,t)); }
  if(m==GOLD) return gold*mixf(.7f,1.1f,fbm(p*6.f)); if(m==SUIT){ float t=Tb.at(fmodf(p.x*.8f+8,1.f),fmodf(p.y*.8f+8,1.f)); return mix(RGB(40,8,16),RGB(120,18,30),t); } return c; }
int main(int argc,char**argv){ float cell=atof(argv[1]); FEM=argc>2&&!strcmp(argv[2],"nocta"); if(FEM){ float a[5]={1.62f,1.92f,2.28f,2.72f,3.1416f},h[5]={8.45f,9.12f,9.16f,8.95f,8.85f}; for(int i=0;i<5;i++){RA[i]=a[i];RH[i]=h[i];} OPB=1.12f; RW=1.24f; PC0=V(1.92f,5.84f,.22f); PS=.76f; } if(!FEM) RW=1.07f; GB.load(FEM?"nocta.grid":"vlad.grid"); Tc.load("chest.tex"); Tl.load("lame.tex"); Tb.load("brocade.tex"); sculpt(vladMap,vladPaint,V(-3.3f,4.2f,-2.2f),V(3.3f,FEM?9.85f:9.6f,2.1f),cell,{SUIT,METAL,GOLD,CAPE,RED,DARK,GEM},FEM?"out/nocta":"out/vlad",NAMES); }
