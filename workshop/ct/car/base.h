// parked cars. Metres; x to the side, y up, z to the front. Everything is mirrored at x = 0
#include "kit.h"
#include <functional>
enum{AMBER=BRASS,SEAT=LEATHER,RED=HOT,LENS=GEM,BLUE=HORN,WOOD=BONE,INNER=SKIN,GRILL=SKIN2,PLATE=TOOTH};
static bool BODYONLY=false, LIGHTC=false, PLUG=false, FARC=false; // FARC: without mirrors and rails
static thread_local float WIN; // signed distance to the edge of the windows (inside < 0)
// a number for every place in the plane, taken from a fine grid; outside the grid the way to the grid is added
struct F2{ float x0,y0,h; int nx=0,ny=0; std::vector<float> v; F2(){} F2(float a,float b,float c,float d,float cell,const std::function<float(float,float)>&f){ x0=a;y0=c;h=cell;nx=(int)ceilf((b-a)/h)+1;ny=(int)ceilf((d-c)/h)+1; v.resize((size_t)nx*ny); par(ny,[&](int j){ for(int i=0;i<nx;i++) v[(size_t)j*nx+i]=f(x0+i*h,y0+j*h); }); }
  float operator()(float x,float y)const{ if(!nx) return 1e9f; float u=(x-x0)/h,w=(y-y0)/h,a=cl(u,0,nx-1.001f),b=cl(w,0,ny-1.001f); int i=(int)a,j=(int)b; float s=a-i,t=b-j; const float*q=&v[(size_t)j*nx+i]; float r=(q[0]*(1-s)+q[1]*s)*(1-t)+(q[nx]*(1-s)+q[nx+1]*s)*t; float ex=(u-a)*h,ey=(w-b)*h; if(ex==0&&ey==0) return r; return max(r,0.f)*.7f+sqrtf(ex*ex+ey*ey); } };
// a smooth curve through points (x rising), without overshoot
struct Lut{ float a,b; std::vector<float> v; Lut(){} Lut(std::initializer_list<float> L,int N=600){ std::vector<float> P(L); int n=P.size()/2; a=P[0]; b=P[2*n-2]; std::vector<float> m(n); auto X=[&](int i){return P[2*i];}; auto Y=[&](int i){return P[2*i+1];}; for(int i=0;i<n;i++){ if(i==0||i==n-1){ int j=i?i-1:0; m[i]=(Y(j+1)-Y(j))/(X(j+1)-X(j)); } else { float s0=(Y(i)-Y(i-1))/(X(i)-X(i-1)),s1=(Y(i+1)-Y(i))/(X(i+1)-X(i)); m[i]=s0*s1<=0?0:2*s0*s1/(s0+s1); } } v.resize(N+2); int k=0; for(int i=0;i<=N+1;i++){ float x=min(b,a+(b-a)*i/N); while(k+2<n&&x>X(k+1))k++; float h=X(k+1)-X(k),t=(x-X(k))/h,t2=t*t,t3=t2*t; v[i]=(2*t3-3*t2+1)*Y(k)+(t3-2*t2+t)*h*m[k]+(3*t2-2*t3)*Y(k+1)+(t3-t2)*h*m[k+1]; } }
  float operator()(float x)const{ float t=cl((x-a)/(b-a))*(v.size()-2); int i=(int)t; t-=i; return v[i]+(v[min(i+1,(int)v.size()-1)]-v[i])*t; } };
typedef std::vector<float> Pl;
// a closed soft line through points; the way between two points sets the pace, so close points make tight corners without loops
static Pl soft(const Pl&a,int sub=24){ Pl o; int n=a.size()/2; for(int i=0;i<n;i++){ V p[4]; for(int k=0;k<4;k++){ int j=(i+n-1+k)%n; p[k]=V(a[2*j],a[2*j+1],0); } float t0=0,t1=t0+sqrtf(len(p[1]-p[0]))+1e-5f,t2=t1+sqrtf(len(p[2]-p[1]))+1e-5f,t3=t2+sqrtf(len(p[3]-p[2]))+1e-5f; for(int k=0;k<sub;k++){ float t=t1+(t2-t1)*k/sub; auto L=[&](V A,V B,float a,float b){return A*((b-t)/(b-a))+B*((t-a)/(b-a));}; V A1=L(p[0],p[1],t0,t1),A2=L(p[1],p[2],t1,t2),A3=L(p[2],p[3],t2,t3),B1=L(A1,A2,t0,t2),B2=L(A2,A3,t1,t3),C=L(B1,B2,t1,t2); o.push_back(C.x); o.push_back(C.y); } } return o; }
static float pd(float x,float y,const Pl&P,float r=0){ return sdPoly(x,y,P.data(),P.size()/2)-r; }
static float ld(float x,float y,const Pl&L){ float d=1e9; for(size_t i=0;i+3<L.size();i+=2) d=min(d,seg2(x,y,L[i],L[i+1],L[i+2],L[i+3])); return d; }
static float lines(float x,float y,const std::vector<Pl>&L){ float d=1e9; for(auto&l:L) d=min(d,ld(x,y,l)); return d; }
static float rbox(float x,float y,float cx,float cy,float hx,float hy,float r){ float a=fabsf(x-cx)-hx+r,b=fabsf(y-cy)-hy+r; return min(max(a,b),0.f)+sqrtf(max(a,0.f)*max(a,0.f)+max(b,0.f)*max(b,0.f))-r; }
struct Spec{ Pl lo,up; Lut w,plan; float cr,bf,br,ubf,ubr,k,ku,kj; };
struct Wheel{ float z,R,w,x; int type; };
struct Row{ float z; bool bench; float y; };
struct Car{ Spec B; std::vector<Wheel> W; float arch; std::vector<Pl> win; float wr; float fy0,fy1,fz,fm; float ry0,ry1,rz,rm; std::vector<Pl> sl,tl,fl,bl; float cy,cz0,cz1; std::vector<Row> rows; float dash; std::vector<V> handles; int hstyle; float gw=.0030f; float lip=.010f; int seal=RUBBER; float sealw=.008f; float cab=.075f; float (*bulge)(V,float)=0;
  F2 Flo,Fup,Fwin,Fsl,Ftl,Ffl,Fbl; float L=3,H=2; void make(float len_,float hi_){ L=len_*.5f; H=hi_; const float c=.005f; Pl a=soft(B.lo),b=B.up.empty()?Pl():soft(B.up); Flo=F2(-L-.1f,L+.1f,-.05f,H+.1f,c,[&](float x,float y){return pd(x,y,a);}); if(b.size()) Fup=F2(-L-.1f,L+.1f,-.05f,H+.1f,c,[&](float x,float y){return pd(x,y,b);}); if(win.size()) Fwin=F2(-L,L,.4f,H,c,[&](float x,float y){ float d=1e9; for(auto&w:win) d=min(d,pd(x,y,w,wr)); return d; }); auto LN=[&](const std::vector<Pl>&l,float x0,float x1,float y0,float y1){ return l.empty()?F2():F2(x0,x1,y0,y1,.003f,[&](float x,float y){return lines(x,y,l);}); }; Fsl=LN(sl,-L,L,0,H); Ftl=LN(tl,0,1.4f,-L,L); Ffl=LN(fl,0,1.4f,0,H); Fbl=LN(bl,0,1.4f,0,H); } };
static thread_local float WY,bodyLo,bodyUp; // half width of the car at this height and place
static float shell(const Car&C,V p){ const Spec&B=C.B; float x=p.x,x2=x*x; float y=p.y+B.cr*x2*ss(.55f,.9f,p.y/C.H+.25f); float f=ss(.15f,1.3f,p.z),r=ss(.15f,1.3f,-p.z); float z=p.z+(B.bf*f-B.br*r)*x2,zu=p.z+(B.ubf*ss(-.6f,.5f,p.z)-B.ubr*ss(.2f,-.8f,p.z))*x2; WY=B.w(p.y)*B.plan(p.z); float s=(x-WY)*.96f; bodyLo=smax(C.Flo(z,y),s,B.k); if(!C.Fup.nx){ bodyUp=1e9; return bodyLo; } bodyUp=smax(C.Fup(zu,y),s,B.ku); return smin(bodyLo,bodyUp,B.kj); }
// ---- a wheel; q: from its middle, +x outwards
static void wheel(Acc&A,V q,const Wheel&W){ float r=sqrtf(q.y*q.y+q.z*q.z); float R=W.R,h=W.w*.5f; float bd=max(r-R,fabsf(q.x)-h); if(bd>.08f){ A.add(RUBBER,bd-.012f); return; } float a=atan2f(q.y,q.z); float Rr=W.type==3?R*.60f:W.type==2?R*.62f:R*.66f;
  float t=ext(r-R,fabsf(q.x)-h,.030f*min(1.f,R/.3f)); float gr=max(max(bump(.0035f,.003f,q.x-h*.34f),bump(.0035f,.003f,q.x+h*.34f)),max(bump(.0035f,.003f,q.x),bump(.0035f,.004f,per(a,2*PI/46)*R)*ss(h*.45f,h*.55f,fabsf(q.x)))); t+=.006f*gr*ss(R-.022f,R-.010f,r); t+=.0025f*(bump(.0015f,.002f,r-R*.90f)+bump(.0015f,.002f,r-R*.78f))*(q.x>0); t=smax(t,Rr-r,.008f); A.add(RUBBER,t);
  float o=h-.012f; // outer face of the rim
  A.add(STEEL,ext(fabsf(r-Rr+.004f)-.010f,fabsf(q.x-(o-.020f))-.020f,.005f));
  if(W.type==0){ // seven spokes
    float n=7,s=2*PI/n,b=per(a,s); float dish=o-.030f-.025f*ss(Rr*.9f,Rr*.2f,r)+.018f*ss(Rr*.3f,0,r); float wd=mixf(.036f,.020f,ss(Rr*.25f,Rr*.95f,r)); float sp2=max(fabsf(b)*r*.98f-wd,max(fabsf(q.x-dish)-.013f,r-Rr)); A.add(STEEL,sp2+.004f*bump(.002f,.003f,b*r)*ss(Rr*.45f,Rr*.6f,r)); A.add(STEEL,ext(r-Rr*.27f,fabsf(q.x-dish)-.018f,.01f)); for(int i=0;i<4;i++){ float e=i*PI/2+.4f; A.add(CHROME,ext(sqrtf(powf(q.z-cosf(e)*Rr*.17f,2)+powf(q.y-sinf(e)*Rr*.17f,2))-.009f,fabsf(q.x-dish-.018f)-.006f,.003f)); } A.add(DARK,ext(r-Rr*.10f,fabsf(q.x-dish-.018f)-.004f,.003f)); A.add(DARK,max(r-Rr,fabsf(q.x-(o-.095f))-.01f)); A.add(STEEL,max(r-Rr*.74f,fabsf(q.x-(o-.075f))-.008f)); }
  else if(W.type==1){ // pressed steel with holes and a small cap
    float dish=o-.045f+.030f*ss(Rr*.75f,Rr*.45f,r)-.02f*ss(Rr*.42f,Rr*.30f,r); float n=8,s=2*PI/n,b=per(a,s); float hole=eld((r-Rr*.74f),b*r,.018f*R/.3f,.030f*R/.3f); A.add(STEEL,smax(max(fabsf(q.x-dish)-.006f,r-Rr),-hole*.7f,.006f)); A.add(CHROME,ell(V(q.x-dish-.0f,q.y,q.z),V(),V(.040f,Rr*.36f,Rr*.36f))); for(int i=0;i<5;i++){ float e=i*2*PI/5; A.add(STEEL,ext(sqrtf(powf(q.z-cosf(e)*Rr*.50f,2)+powf(q.y-sinf(e)*Rr*.50f,2))-.010f,fabsf(q.x-dish-.008f)-.010f,.003f)); } A.add(DARK,max(r-Rr,fabsf(q.x-(o-.10f))-.01f)); }
  else if(W.type==2){ // big chrome cap, as on old cars
    float y=o-.030f; float c=ell(V(q.x-y,q.y,q.z),V(),V(.050f,Rr*.80f,Rr*.80f)); c+=.004f*(bump(.003f,.003f,r-Rr*.60f)+bump(.003f,.003f,r-Rr*.32f)); A.add(CHROME,c); A.add(PAINT,max(fabsf(q.x-(o-.040f))-.006f,r-Rr)); }
  else { // lorry: deep rim with ten nuts
    float dish=o-.085f; float n=10,s=2*PI/n,b=per(a,s); float hole=eld((r-Rr*.76f),b*r,.026f,.034f); A.add(STEEL,smax(max(fabsf(q.x-dish)-.008f,r-Rr),-hole*.7f,.006f)); A.add(STEEL,frus(q,V(dish,0,0),V(dish+.075f,0,0),Rr*.42f,Rr*.30f,.012f)); float b5=per(a+.31f,s); A.add(CHROME,ext(sqrtf(powf(r-Rr*.54f,2)+powf(b5*r,2))-.013f,fabsf(q.x-dish-.014f)-.014f,.004f)); A.add(DARK,max(r-Rr,fabsf(q.x-(o-.15f))-.01f)); } }
// ---- the parts that every car has. d: skin; win: region of all windows; arch: wheel houses; paint: the painted sheet (added by the car itself)
struct Skin{ float d,win,arch,paint,hw; };
static Skin common(Acc&A,V p,const Car&C){ Skin K; float d=shell(C,p); if(C.bulge) d=C.bulge(p,d); K.d=d; float x=p.x,y=p.y,z=p.z; float hw=C.B.w(y)*C.B.plan(z); K.hw=hw; float win=1e9f,ar=1e9f;
  for(auto&w:C.W){ float r=sqrtf((z-w.z)*(z-w.z)+(y-w.R)*(y-w.R))-(w.R+C.arch); ar=min(ar,r); } K.arch=ar;
  if(d<.6f){ float sw=C.Fwin(z,y); sw=max(sw,max(.30f-x,C.fy0-.25f-y)); auto pane=[&](float y0,float y1,float m){ return rbox(x,y,0,(y0+y1)*.5f,hw-m,(y1-y0)*.5f,.05f); }; float fw=C.fy1>0?max(pane(C.fy0,C.fy1,C.fm),C.fz-z):1e9f,rw=C.ry1>0?max(pane(C.ry0,C.ry1,C.rm),z-C.rz):1e9f; win=min(sw,min(fw,rw)); }
  K.win=win; WIN=win;
  float g=0; if(fabsf(d)<.04f){ float e=1e9; if(x>.35f*WY) e=min(e,C.Fsl(z,y)); if(y>.5f) e=min(e,C.Ftl(x,z)); if(z>.5f) e=min(e,C.Ffl(x,y)); if(z<-.5f) e=min(e,C.Fbl(x,y)); g=bump(.0018f,C.gw,e); }
  float s=d-C.lip*bump(.012f,.022f,ar-.016f)*ss(.55f,.72f,x/WY); s+=.012f*g; float pt=max(s,-(d+.034f)); pt=smax(pt,-max(ar,.46f-x),.010f); pt=smax(pt,-win,.004f); K.paint=pt;
  A.add(GLASS,max(fabsf(d+.012f)-.003f,win-.004f)); A.add(C.seal,max(fabsf(d+.005f)-.0065f,fabsf(win-.002f)-C.sealw));
  // the inside
  float cab=max(max(d+C.cab,C.cy-y),max(C.cz0-z,z-C.cz1)); float core=smax(min(d,max(bodyLo,d))+.032f,-max(ar,.40f-x),.01f); core=smax(core,-cab,.02f); core=smax(core,-max(win,-.14f-d),.006f); A.add(DARK,core); if(LIGHTC) A.add(DARK,max(d+.011f,-max(ar,.40f-x)));
  if(d<.05f){ for(auto&r:C.rows){ float X=r.bench?0:.36f; float hx=r.bench?hw-.22f:.235f; V q=p-V(X,r.y,r.z); float b0=bbd(q,V(-hx,-.1f,-.45f),V(hx,.92f,.32f)); if(b0>.12f){ A.add(SEAT,b0); continue; } float st=box(q,V(0,.02f,.02f),V(hx,.075f,.26f),.06f); V b=rX(q-V(0,.06f,-.24f),-.20f); st=smin(st,box(b,V(0,.30f,0),V(hx,.31f,.065f),.06f),.03f); if(!r.bench) st=min(st,box(b,V(0,.70f,0),V(.13f,.085f,.045f),.04f)); else st=min(st,box(V(fabsf(q.x)-.34f,b.y,b.z),V(0,.69f,0),V(.12f,.08f,.045f),.04f)); st+=.004f*bump(.003f,.004f,per(q.x,.115f)); A.add(SEAT,max(st,d+.06f)); }
    if(C.dash>-9) A.add(TRIM,max(box(p,V(0,C.fy0-.10f,C.dash),V(hw-.13f,.12f,.20f),.05f),d+.03f)); }
  if(!BODYONLY) for(auto&w:C.W) wheel(A,V(x-w.x,y-w.R,z-w.z),w);
  if(PLUG) for(auto&w:C.W) if(fabsf(z-w.z)<w.R+.3f) A.add(DARK,max(sqrtf((z-w.z)*(z-w.z)+(y-w.R)*(y-w.R))-(w.R+C.arch+.01f),max(x-(w.x-w.w*.5f-.02f),w.R*.85f-y)));
  if(!LIGHTC) for(auto&h:C.handles){ V q=V(d,y-h.y,z-h.z); if(fabsf(q.y)>.2f||fabsf(q.z)>.3f||x<.4f||d>.4f) continue; if(C.hstyle==0){ K.paint=smax(K.paint,-ell(q,V(0,-.004f,0),V(.030f,.026f,.052f)),.008f); A.add(TRIM,box(q,V(.010f,.006f,0),V(.010f,.012f,.090f),.008f)); } else A.add(CHROME,min(box(q,V(.034f,0,.02f),V(.008f,.010f,.075f),.008f),min(cyl(q,V(0,0,.08f),V(.034f,0,.08f),.011f,.004f),ell(q,V(.0f,0,.08f),V(.012f,.022f,.030f))))); }
  return K; }
// a flat plate on the skin: region r (inside < 0) between the heights a and b over the skin
static inline float on(float d,float r,float a,float b,float k=.004f){ return smax(max(a-d,d-b),r,k); }
static bool PLAIN=false; // the paint itself stays white, the game colours it
#include "tool.h"
