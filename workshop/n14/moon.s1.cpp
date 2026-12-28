#include "orna.h"
// ---- the moon people. The man: a skull that ends in a sickle, spikes for ears, a long banded neck, shells with gold edges. The woman: see mareaMap
static bool FEM; static float UP; static Grid GF; static V EY; static float ER; static float WX=1;
static float faceD(V p){ float a=GB.at(p); float in=min(min(1.05f-fabsf(p.x),1.2f-fabsf(p.y-8.1f-UP)),1.1f-fabsf(p.z-.85f)); if(in<=.02f) return a; return mixf(a,GF.at(p),ss(.02f,.16f,in)); }
static Blade CR; static std::vector<Wire> WG,WS,WR; static std::vector<C2> VE,VS; static std::vector<float> SK; static Poly Pga,Pcr,Pcr2,Pear,Pbig,Pout,Plow,Ppec,Pcla,Pgem,Pabd; static bool LO=false; static Petal EAR; static std::vector<Petal> SH; static Seat Sm,St,Sf[3]; static V TP;
static float rxa(float t){ float f=cl(t,0,1)*36; int i=min((int)f,35); return mixf(CR.rx[i],CR.rx[i+1],f-i); }
static float ang(V p,float*zc=0){ float c=mixf(.20f,.34f,ss(6.6f,7.9f,p.y)); if(zc)*zc=c; return atan2f(fabsf(p.x),p.z-c); }
// 1 where one of the light bands of the neck lies
static float edgeA(float y,int i){ static const float Y[]={6.2f,6.6f,7.0f,7.5f,8.0f},E[5][5]={{.62f,.44f,.36f,.40f,.52f},{1.02f,.92f,.84f,.86f,.98f},{1.34f,1.26f,1.12f,1.10f,1.16f},{2.05f,1.95f,1.82f,1.74f,1.70f},{2.36f,2.24f,2.10f,2.02f,1.95f}}; return tab(y,Y,E[i],5); }
static float band(V p,float a,float*ed=0){ float m=-9; float r=.52f; for(int i=0;i<3;i++){ float lo=edgeA(p.y,2*i),hi=i<2?edgeA(p.y,2*i+1):9; float d=min(a-lo,hi-a); m=max(m,d); } if(ed)*ed=m*r; return m*r; }
// the chin: the lower jaw as a V from below the ears, a chin that comes forward, a groove under the lower lip, an underside that rises to the neck
static float chin(V p,float d){ if(p.y>8.5f||p.y<7.1f||p.z<.2f||fabsf(p.x)>.9f) return d; V q=mirx(p); const float W=FEM?.84f:1.f;
  if(FEM) d=smax(d,-ell(q,V(.40f,7.70f,1.50f),V(.15f,.20f,.26f)),.16f); else d=smax(d,-ell(q,V(.43f,7.72f,1.50f),V(.13f,.16f,.22f)),.14f); // the cheek goes in beside the chin
  d=smin(d,bez(q,V(.52f*W,8.14f,.60f),V(.37f*W,7.80f,.98f),V(.10f*W,7.655f,1.36f),.050f,FEM?.070f:.080f,0,10),.12f); // the edge of the jaw
  if(FEM){ d=smin(d,ell(p,V(0,7.685f,1.30f),V(.125f,.130f,.205f)),.15f); d=smin(d,ell(p,V(0,7.668f,1.440f),V(.090f,.090f,.112f)),.11f); }
  else{ d=smin(d,ell(p,V(0,7.675f,1.310f),V(.185f,.150f,.212f)),.17f); d=smin(d,ell(q,V(.056f,7.668f,1.415f),V(.088f,.080f,.090f)),.13f); } // the chin
  d=smax(d,-bez(p,V(-.20f,FEM?7.858f:7.862f,FEM?1.535f:1.525f),V(0,FEM?7.900f:7.905f,FEM?1.645f:1.625f),V(.20f,FEM?7.858f:7.862f,FEM?1.535f:1.525f),FEM?.106f:.102f,FEM?.106f:.102f,0,8),.11f); // the groove under the lip
  return d; }
static float under(V p){ float y=8.12f-.64f*cl(p.z-.60f,0,.80f)+.35f*max(0.f,.60f-p.z); return ss(y-.02f,y-.16f,p.y); }
// the angry face: brows like two blades, low over the nose, up to a spike at the temple; folds between them; hollow cheeks; the corners of the mouth pull down
static float scowl(V p,float d){ if(p.y<7.6f||p.y>10.1f||p.z<-.4f) return d; V q=mirx(p); const float w=FEM?.80f:1.f,up=FEM?-.045f:0.f; auto B=[&](V a,V b,V c,float r0,float r1,float k,int n){ a.y+=up; b.y+=up; c.y+=up; d=smin(d,bez(q,a,b,c,r0,r1,0,n),k); };
  if(p.y>8.45f){ B(V(.06f,8.90f,1.45f),V(.36f,9.12f,1.52f),V(.72f,9.30f,.78f),.060f*w,.034f*w,.16f,10); B(V(.050f,8.745f,1.560f),V(.35f,8.850f,1.745f),V(.80f,9.33f,.70f),.056f*w,.030f*w,.050f,14); B(V(.77f,9.27f,.80f),V(.86f,9.43f,.52f),V(.95f,9.74f,.18f),.036f*w,.004f,.05f,10); // brow and spike
    B(V(.046f,8.72f,1.590f),V(.064f,8.88f,1.590f),V(.105f,9.08f,1.520f),.020f*w,.007f,.035f,7); d=smax(d,-bez(p,V(0,8.70f+up,1.665f),V(0,8.84f+up,1.645f),V(0,9.02f+up,1.570f),.015f,.009f,0,7),.030f); } // folds
  if(p.y<8.95f){ d=smax(d,-bez(q,V(.70f,8.30f+up,.84f),V(.56f,8.13f+up,1.22f),V(.36f,7.97f+up,1.47f),.080f*w,.052f*w,0,8),.10f); B(V(.71f,8.72f,.70f),V(.67f,8.44f,1.07f),V(.36f,8.24f,1.37f),.052f*w,.012f,.065f,8); // cheekbone and the hollow under it
    d=smax(d,-bez(q,V(.180f,8.075f+up*.3f,1.520f),V(.245f,8.000f+up*.3f,1.455f),V(.285f,7.86f+up*.3f,1.330f),.018f,.008f,0,6),.030f); }
  return d; }
static float headF(V p){ V q=mirx(p); float d=chin(p,faceD(p)); // the sickle grows out of the skull
  if(p.y>8.3f) d=smin(d,CR.d(p),.42f*ss(8.6f,9.6f,p.y)+.02f);
  if(p.y>7.6f&&p.y<9.7f){ d=scowl(p,d); d=smin(d,bez(p,V(0,9.02f,1.44f),V(0,8.74f,1.545f),V(0,8.44f,1.62f),.050f,.044f,0,8),.13f); }
  return d; }
static float skinF(V p,float hd){ float d=hd; if(p.y<8.35f){ float a=ang(p); float m=band(p,a); float k=ss(8.30f,8.00f,p.y+.95f*ss(.30f,1.05f,p.z)); d+=k*(.075f-.125f*ss(-.050f,.070f,m)); } return d; }
static Wire NB; static Wire neckLine(float r,float y0=7.86f){ Fld N=[](V p){ float h=faceD(p); return skinF(p,h); }; std::vector<V> K; for(int i=0;i<=8;i++){ float y=mixf(y0,6.46f,i/8.f); float a=edgeA(y,0)+.055f; float zc; ang(V(0,y,0),&zc); K.push_back(V(sinf(a)*.8f,y,zc+cosf(a)*.8f)); } return wire(N,K,r,.012f,60,.4f,.9f); }
static float baseO(V p){ float b=GB.at(p); return smin(b-.06f,ell(p,V(0,4.95f,.20f),V(1.60f,1.62f,1.12f)),.35f); }
static float shellRibs(float x,float y,float hx,float hy,float n,float ph){ float a=atan2f(y-hy,x-hx); float s=fabsf(sinf(a*n+ph)); return ss(.45f,.0f,s)*ss(.15f,.55f,sqrtf((x-hx)*(x-hx)+(y-hy)*(y-hy))); }
static void falxMap(Acc&A,V p){ V q=mirx(p); float hd=headF(p); float d=skinF(p,hd);
  if(fabsf(hd)<.16f&&p.y>7.4f){ float g=0; for(auto&w:WS) g=max(g,ss(.0f,-.020f,w.d(q))); d+=.022f*g; for(auto&w:WR) d=smin(d,w.d(q),.030f); }
  A.add(SKIN,d*.92f);
  // the dark core of the neck with fine rings
  if(p.y<8.3f){ float a=ang(p); float fr=ss(.42f,.30f,a); float n=hd+.018f+.020f*ss(.25f,.95f,fabsf(sinf(p.y*21.f+.9f*a)))*fr+.012f*fabsf(sinf(a*46.f+1.5f*sinf(p.y*3)))*(1-fr); if(p.y>5.9f) A.add(SKIN2,smax(n,p.y+.95f*ss(.30f,1.05f,p.z)-8.42f,.05f)); }
  if(p.y<8.2f) A.add(GOLD,NB.d(q));
  if(p.y>7.5f&&!LO){ // ears: two long spikes that point back
    float c,z; V u; if(EAR.at(q,c,z,u)){ float th=.050f*(1-.45f*cl(u.y/1.5f)); float rb=.012f*sinf(u.x*46.f/(1.05f-.55f*cl(u.y/1.5f)))*ss(.0f,.3f,u.y); A.add(SKIN,smax(fabsf(z)-th,c,.05f)*.8f,.07f); A.add(SKIN2,smax(fabsf(z-th*.7f)-.030f+rb,c+.065f,.03f)*.8f); A.add(GOLD,rnd(c+.030f,z-th*.95f,.022f*(1-.5f*cl(u.y/1.5f)))*.8f); } else A.add(SKIN,c+.2f);
    for(auto&w:WG) A.add(GOLD,w.d(q)); 
    stone(A,St,q,.105f,.165f,.030f,.30f); for(auto&s:Sf) stone(A,s,p,.078f-.016f*(&s-Sf),.100f-.020f*(&s-Sf),.026f-.004f*(&s-Sf));
    { V u=Sm.in(p); if(len(u)<.4f){ float m=moonD(u.x,u.y,.150f,.122f,.072f); A.add(GLOW,smax(m,fabsf(u.z-.012f)-.026f,.012f)); A.add(GOLD,rnd(m-.024f,u.z-.004f,.019f)); } } A.add(MOUTH,1.f); }
  // chest: two shells with gold veins like wings, a shield stone between them
  if(p.y<7.5f){ float o=baseO(p); float x=q.x,y=p.y; A.add(DARK,smax(o+.02f+.010f*sinf(p.y*40+3*q.x),p.y-6.40f,.04f));
    if(p.z>-.5f){ float c=inP(x,y,Ppec); if(c<.25f){ float dv=9,rv=.02f; for(auto&v:VE){ float r,e=v.d(x,y,&r); if(e-r<dv-rv){ dv=e; rv=r; } } float e=max(min(-c,dv),0.f); float dome=.100f+.105f*e/(e+.13f); A.add(SUIT,smax(fabsf(o-dome+.03f)-.05f,c,.03f)*.80f); A.add(GOLD,rnd(c+.004f,o-.118f,.042f)*.85f); A.add(GOLD,smax(rnd(dv,o-.112f,rv),c,.01f)*.85f); }
      float c2=inP(x,y,Pcla); if(c2<.25f){ float e=max(-c2,0.f); A.add(SUIT,smax(fabsf(o-.100f-.085f*e/(e+.10f)+.03f)-.05f,c2,.03f)*.80f); A.add(GOLD,rnd(c2+.004f,o-.118f,.036f)*.85f); }
      float g=inP(p.x,y,Pgem); A.add(GEM,smax(o-.12f-.15f*ss(.02f,-.20f,g),g+.02f,.05f)*.8f); A.add(GOLD,rnd(g-.012f,o-.14f,.050f)*.85f); float g2=inP(p.x,y,Pga); A.add(GOLD,smax(fabsf(o-.150f)-.045f+.035f*ss(-.10f,.0f,g2),g2,.03f)*.8f);
      float ab=inP(x,y,Pabd); if(ab<.25f){ float e=max(-ab,0.f); A.add(SUIT,smax(fabsf(o-.05f-.08f*e/(e+.12f))-.045f,ab,.03f)*.80f); A.add(GOLD,rnd(ab,o-.085f,.034f)*.85f); } } }
  for(size_t i=0;i<SH.size();i++){ float c,z; V u; if(SH[i].at(q,c,z,u)){ float L=SH[i].R; float dv=9,rv=.02f; for(auto&v:VS){ float r,e=v.d(u.x/SK[i],u.y/SK[i],&r); if(e<dv){ dv=e; rv=r; } } dv*=SK[i]; float e=max(min(-c,dv),0.f); float th=.028f+.050f*e/(e+.12f); A.add(SUIT,smax(fabsf(z)-th,c,.03f)*.78f); float k=1.12f-.55f*cl(u.y/L); A.add(GOLD,rnd(c+.012f,z,.040f*k)*.78f); A.add(GOLD,smax(rnd(dv,fabsf(z)-.022f,rv*k),c,.01f)*.78f); } else A.add(SUIT,c+.2f); }
  // round shells over the shoulders
  for(int i=0;i<3;i++){ V u=rZ(q-(V(2.02f,6.02f,.14f)+V(.10f*i,-.34f*i,.02f*i)),-(.26f+.20f*i)); float Ex=1.02f-.03f*i,Ey=.60f,Ez=.98f-.03f*i; if(len(u)>1.6f){ A.add(SUIT,len(u)-1.3f); continue; } float E=ell(u,V(),V(Ex,Ey,Ez)); float s=atan2f(u.z,u.x+.45f); float k=s*3.6f+.5f; k-=floorf(k); float cb=-(u.y+.10f+.14f*u.x*u.x-.10f*sinf(3.1416f*k)); float gr=.030f*ss(.10f,.0f,min(k,1-k))*ss(-.3f,.3f,u.x); A.add(SUIT,smax(fabsf(E)-.036f+gr,cb,.03f)*.78f); A.add(GOLD,rnd(cb+.02f,E,.032f)*.78f); }
  // cloth from the shoulders
  if(p.y<6.9f&&q.x>1.1f){ float b=GB.at(p); float a=atan2f(p.z-.15f,q.x-2.1f); float f=.07f*sinf(a*9.f+1.2f*sinf(p.y*1.3f))*ss(6.4f,5.2f,p.y); A.add(CAPE,smax(smax(b-.13f+f,1.35f-q.x+.25f*(6.2f-p.y),.10f),p.y-6.32f,.08f)*.8f); }
}
static V falxPaint(int m,V p,V c){ V q=mirx(p); float f=fbm(p*1.6f+V(3,1,2)),g=fbm(p*5.f); if(m==SKIN){ V k=mix(RGB(150,146,158),RGB(112,106,124),ss(.36f,.66f,f)); float mare=ss(.52f,.66f,fbm(p*1.15f+V(7,2,5)))*ss(8.9f,9.8f,p.y); k=mix(k,RGB(88,80,104),.55f*mare); float tip=ss(10.4f,11.5f,p.y); k=mix(k,RGB(70,58,84),.6f*tip); V e=q-EY; float dd=sqrtf((e.x-.03f)*(e.x-.03f)/(1.5f*1.5f)+(e.y-.02f)*(e.y-.02f)); k=mix(k,RGB(40,28,62),.88f*ss(.23f,.13f,dd)*ss(.9f,1.1f,p.z)); float lip=ss(1.f,.7f,sqrtf(p.x*p.x/(.20f*.20f)+(p.y-8.07f)*(p.y-8.07f)/(.075f*.075f)))*ss(1.35f,1.45f,p.z); k=mix(k,RGB(92,72,92),.75f*lip); k=mix(k,RGB(96,88,110),.5f*under(p)); k=mix(k,RGB(172,168,180),.42f*ss(1.f,.25f,sqrtf(p.x*p.x/(.17f*.17f)+(p.y-7.70f)*(p.y-7.70f)/(.12f*.12f)))*ss(1.30f,1.42f,p.z)); k=mix(k,RGB(84,74,98),.38f*ss(1.f,.2f,sqrtf(p.x*p.x/(.17f*.17f)+(p.y-7.905f)*(p.y-7.905f)/(.055f*.055f)))*ss(1.30f,1.42f,p.z)); return k*mixf(.86f,1.10f,g); }
  if(m==SKIN2){ V k=RGB(52,46,62); if(p.y<8.4f&&q.x<1.3f){ float a=ang(p); float v=ss(.42f,.60f,a)*ss(7.9f,7.2f,p.y); k=mix(k,RGB(74,40,128),.85f*v); } else k=RGB(84,60,112); return k*mixf(.7f,1.2f,g); }
  if(m==SUIT){ V k=mix(RGB(176,170,186),RGB(136,128,150),ss(.34f,.66f,f)); return k*mixf(.85f,1.08f,g); } if(m==GOLD) return RGB(226,168,96)*mixf(.75f,1.1f,g); if(m==CAPE) return RGB(48,26,78); if(m==DARK) return RGB(34,28,44); if(m==TOOTH) return RGB(236,230,226); return c; }
// ---- the woman: the skull carries a crescent moon with a pearl between its tips, a collar of shells, a vine of gold round the neck
static Blade CM,CI; static float CY0=9.9f,CZ0=.12f,CT=-.22f; static std::vector<Wire> VI; static std::vector<Petal> CO; static std::vector<C2> VC; static Poly Plot; static Seat Sd,Sb[3],Se,Sn; static V PE; static std::vector<V> LE; static float PSC=.80f; static std::vector<Wire> DR;
static V cl3(V p){ return V(p.z-CZ0-CT*(p.y-CY0),p.y,fabsf(p.x)); }
static float headM(V p){ V q=mirx(p); float d=chin(p,faceD(p)); if(p.y>8.9f) d=smin(d,CM.d(cl3(p)),.34f*ss(9.0f,9.6f,p.y)+.02f); if(p.y>7.6f&&p.y<9.6f){ d=scowl(p,d); d=smin(d,bez(p,V(0,8.96f,1.46f),V(0,8.70f,1.560f),V(0,8.48f,1.63f),.042f,.036f,0,8),.12f); } return d; }
static float baseF(V p){ float b=GB.at(p); float o=smin(b-.05f,ell(p,V(0,4.95f,.24f),V(1.28f,1.60f,1.12f)),.32f); return smin(o,ell(mirx(p),V(.50f,5.00f,.86f),V(.64f,.68f,.62f)),.35f); }
static void mareaMap(Acc&A,V p){ V q=mirx(p); float hd=headM(p); float d=skinF(p,hd);
  if(fabsf(hd)<.14f&&p.y>7.4f){ float g=0; for(auto&w:WS) g=max(g,ss(.0f,-.018f,w.d(q))); d+=.018f*g; for(auto&w:WR) d=smin(d,w.d(q),.026f); }
  A.add(SKIN,d*.92f);
  if(p.y<8.3f){ float a=ang(p); float fr=ss(.42f,.30f,a); float n=hd+.016f+.014f*ss(.25f,.95f,fabsf(sinf(p.y*23.f+.9f*a)))*fr+.010f*fabsf(sinf(a*46.f+1.5f*sinf(p.y*3)))*(1-fr); if(p.y>5.9f) A.add(SKIN2,smax(n,p.y+.95f*ss(.30f,1.05f,p.z)-8.42f,.05f)); }
  if(p.y<8.2f) A.add(GOLD,NB.d(q));
  if(p.y>7.5f&&!LO){ float c,z; V u; if(EAR.at(q,c,z,u)){ float th=.044f*(1-.45f*cl(u.y/1.3f)); float rb=.010f*sinf(u.x*50.f/(1.05f-.55f*cl(u.y/1.3f)))*ss(.0f,.3f,u.y); A.add(SKIN,smax(fabsf(z)-th,c,.05f)*.8f,.07f); A.add(SKIN2,smax(fabsf(z-th*.7f)-.026f+rb,c+.055f,.03f)*.8f); A.add(GOLD,rnd(c+.026f,z-th*.95f,.019f*(1-.5f*cl(u.y/1.3f)))*.8f); } else A.add(SKIN,c+.2f);
    for(auto&w:WG) A.add(GOLD,w.d(q)); for(auto&w:VI) A.add(GOLD,w.d(p)); stone(A,Sd,p,.085f,.140f,.024f,.35f); for(auto&s:Sb) stone(A,s,q,.040f,.052f,.016f);
    // the moon: an opal inlay with a gold edge in front, the pearl
    if(p.y>9.4f){ V m=cl3(p); float e=CI.d(V(0,m.y,m.z)); A.add(GEM,smax(smax(hd-.012f,e,.012f),-m.x,.02f)); A.add(GOLD,smax(rnd(e-.012f,hd-.006f,.022f),-m.x+.02f,.02f)); A.add(EYE,ball(p,PE,.150f)); }
    // drops at the ears
    for(size_t i=1;i<LE.size();i++) A.add(GOLD,link(q,LE[i-1],LE[i],.030f,.010f,i)); { V u=q-LE.back()-V(0,-.13f,0); float w=1-.45f*cl(u.y/.13f,-1,1); A.add(GEM,ell(V(u.x/w,u.y,u.z/w),V(),V(.060f,.125f,.060f))*.55f); A.add(GOLD,ball(q,LE.back()+V(0,-.005f,0),.032f)); } }
  else for(auto&w:VI) A.add(GOLD,w.d(p));
  if(p.y<7.5f){ float o=baseF(p); float x=q.x/WX,y=p.y; A.add(DARK,smax(o+.02f+.008f*sinf(p.y*44+3*q.x),p.y-6.42f,.04f));
    if(p.z>-.5f){ float c=inP(x,y,Ppec)*WX; if(c<.25f){ float dv=9,rv=.02f; for(auto&v:VE){ float r,e=v.d(x,y,&r); if(e-r<dv-rv){ dv=e; rv=r; } } dv*=WX; float e=max(min(-c,dv),0.f); float dome=.080f+.080f*e/(e+.13f); A.add(SUIT,smax(fabsf(o-dome+.03f)-.045f,c,.03f)*.80f); A.add(GOLD,rnd(c+.004f,o-.092f,.034f)*.85f); A.add(GOLD,smax(rnd(dv,o-.088f,rv*.85f),c,.01f)*.85f); }
      float c2=inP(x,y,Pcla)*WX; if(c2<.25f){ float e=max(-c2,0.f); A.add(SUIT,smax(fabsf(o-.080f-.065f*e/(e+.10f)+.03f)-.045f,c2,.03f)*.80f); A.add(GOLD,rnd(c2+.004f,o-.092f,.030f)*.85f); }
      // the round moon stone in a gold crescent
      { float X=p.x,Y=y-5.66f; float r=sqrtf(X*X+Y*Y); A.add(GEM,smax(o-.10f-.13f*sqrtf(max(1-r*r/(.235f*.235f),0.f)),r-.235f,.04f)*.8f); float m=moonD(X,Y+.03f,.375f,.285f,.085f); A.add(GOLD,smax(fabsf(o-.13f)-.050f+.03f*ss(-.06f,.0f,m),m,.03f)*.8f); A.add(GOLD,rnd(r-.245f,o-.125f,.026f)*.85f); V t0(0,5.06f,0); float g=inP(p.x,y,Pgem); A.add(GEM,smax(o-.09f-.08f*ss(.02f,-.10f,g),g+.015f,.04f)*.8f); A.add(GOLD,rnd(g-.010f,o-.10f,.028f)*.85f); }
      float ab=inP(x,y,Pabd)*WX; if(ab<.25f){ float e=max(-ab,0.f); A.add(SUIT,smax(fabsf(o-.05f-.06f*e/(e+.12f))-.04f,ab,.03f)*.80f); A.add(GOLD,rnd(ab,o-.075f,.028f)*.85f); } } }
  // the collar: petals of shell behind the neck
  if(p.y>5.7f) for(size_t i=0;i<CO.size();i++){ float c,z; V u; if(CO[i].at(q,c,z,u)){ float dv=9,rv=.02f; for(auto&v:VC){ float r,e=v.d(fabsf(u.x),u.y,&r); if(e<dv){ dv=e; rv=r; } } float e=max(min(-c,dv),0.f); float th=.022f+.034f*e/(e+.10f); A.add(SHIRT,smax(fabsf(z)-th,c,.03f)*.78f); float k=1.10f-.5f*cl(u.y/CO[i].R); A.add(GOLD,rnd(c+.010f,z,.032f*k)*.78f); A.add(GOLD,smax(rnd(dv,fabsf(z)-.026f,rv*k*1.15f),c,.01f)*.78f); } else A.add(SHIRT,c+.2f); }
  for(int i=0;i<3;i++){ V u=rZ(q-(V(1.62f,5.92f,.26f)+V(.10f*i,-.34f*i,.02f*i)*PSC),-(.28f+.20f*i))*(1/PSC); float Ex=1.02f-.03f*i,Ey=.60f,Ez=.98f-.03f*i; if(len(u)>1.6f){ A.add(SUIT,(len(u)-1.3f)*PSC); continue; } float E=ell(u,V(),V(Ex,Ey,Ez)); float s=atan2f(u.z,u.x+.45f); float k=s*3.6f+.5f; k-=floorf(k); float cb=-(u.y+.10f+.14f*u.x*u.x-.10f*sinf(3.1416f*k)); float gr=.030f*ss(.10f,.0f,min(k,1-k))*ss(-.3f,.3f,u.x); A.add(SUIT,smax(fabsf(E)-.036f+gr,cb,.03f)*.78f*PSC); A.add(GOLD,rnd(cb+.02f,E,.032f)*.78f*PSC); }
  if(p.y<6.6f&&q.x>.9f){ float b=GB.at(p); float a=atan2f(p.z-.25f,q.x-1.65f); float f=.06f*sinf(a*9.f+1.2f*sinf(p.y*1.5f))*ss(6.2f,5.0f,p.y); A.add(CAPE,smax(smax(b-.11f+f,1.05f-q.x+.25f*(6.0f-p.y),.10f),p.y-6.10f,.08f)*.8f); }
}
static V mareaPaint(int m,V p,V c){ V q=mirx(p); float f=fbm(p*1.6f+V(3,1,2)),g=fbm(p*5.f); if(m==SKIN){ V k=mix(RGB(198,192,212),RGB(160,150,182),ss(.36f,.66f,f)); float mare=ss(.52f,.66f,fbm(p*1.15f+V(7,2,5)))*ss(9.2f,10.0f,p.y); k=mix(k,RGB(120,106,156),.45f*mare); V e=q-EY; float dd=sqrtf((e.x-.05f)*(e.x-.05f)/(1.55f*1.55f)+(e.y-.03f)*(e.y-.03f)); k=mix(k,RGB(74,40,116),.80f*ss(.205f,.105f,dd)*ss(.9f,1.1f,p.z)); float lip=ss(1.f,.80f,sqrtf(p.x*p.x/(.225f*.225f)+(p.y-8.055f)*(p.y-8.055f)/(.098f*.098f)))*ss(1.38f,1.46f,p.z); k=mix(k,RGB(112,42,98),.88f*lip); float ck=ss(.30f,.0f,sqrtf((q.x-.52f)*(q.x-.52f)+(p.y-8.40f)*(p.y-8.40f)*2))*ss(.9f,1.1f,p.z); k=mix(k,RGB(172,122,176),.35f*ck); k=mix(k,RGB(140,128,168),.45f*under(p)); k=mix(k,RGB(214,206,224),.40f*ss(1.f,.25f,sqrtf(p.x*p.x/(.15f*.15f)+(p.y-7.70f)*(p.y-7.70f)/(.11f*.11f)))*ss(1.30f,1.42f,p.z)); k=mix(k,RGB(138,120,162),.34f*ss(1.f,.2f,sqrtf(p.x*p.x/(.16f*.16f)+(p.y-7.900f)*(p.y-7.900f)/(.050f*.050f)))*ss(1.30f,1.42f,p.z)); return k*mixf(.90f,1.08f,g); }
  if(m==SKIN2){ V k=RGB(112,90,142); if(p.y<8.4f&&q.x<1.3f){ float a=ang(p); float v=ss(.42f,.60f,a)*ss(7.9f,7.2f,p.y); k=mix(k,RGB(98,54,158),.85f*v); } else k=RGB(112,72,150); return k*mixf(.7f,1.2f,g); }
  if(m==SHIRT){ float h=ss(6.3f,8.1f,p.y); V k=mix(RGB(98,62,158),RGB(204,196,222),h*.9f+.1f*g); return k*mixf(.85f,1.08f,g); } if(m==EYE){ float n=fbm((p-PE)*9.f+V(2,5,1)); return mix(RGB(236,232,250),RGB(150,146,196),ss(.42f,.62f,n)); }
  if(m==SUIT){ V k=mix(RGB(204,196,216),RGB(164,152,190),ss(.34f,.66f,f)); return k*mixf(.88f,1.08f,g); } if(m==GOLD) return RGB(236,180,116)*mixf(.75f,1.1f,g); if(m==CAPE) return RGB(60,30,96); if(m==DARK) return RGB(38,28,54); if(m==TOOTH) return RGB(240,234,232); return c; }
static void mareaSetup(){ NB=neckLine(.018f,7.60f); Fld H=headM; WX=.80f; auto W=[&](std::vector<Wire>&T,std::vector<V> K,float r,float off,float e0=.35f,float e1=.35f){ T.push_back(wire(H,K,r,off,44,e0,e1)); };
  { std::vector<V> P; const float R=.60f,Cy=10.66f; for(int i=0;i<=6;i++){ float a=2.42f*i/6; P.push_back(V(0,Cy-R*cosf(a),R*sinf(a))); } CM=Blade(P,{.26f,.24f,.20f,.150f,.095f,.045f,.007f},{.33f,.325f,.29f,.225f,.15f,.075f,.009f}); CI=Blade(P,{3,3,3,3,3,3,3},{.205f,.20f,.165f,.115f,.060f,.020f,.004f}); PE=V(0,10.84f,CZ0+CT*(10.84f-CY0)); }
  Pear=symP({V(0,-.12f),V(.15f,.02f),V(.205f,.25f),V(.17f,.55f),V(.09f,.92f),V(0,1.30f)},8); EAR=Petal(V(.61f,8.46f,.38f),V(.62f,.52f,-.92f),V(.86f,-.08f,.52f),&Pear,.10f,-.55f);
  W(WG,{V(.03f,9.36f,1.6f),V(.115f,9.52f,1.5f),V(.150f,9.72f,1.3f),V(.115f,9.90f,.9f),V(.03f,10.02f,.6f)},.026f,.010f,.7f,.6f); W(WG,{V(.08f,9.12f,1.6f),V(.26f,9.26f,1.6f),V(.46f,9.30f,1.4f),V(.64f,9.20f,1.0f),V(.74f,9.04f,.62f)},.028f,.010f,.6f,.6f); W(WG,{V(.07f,9.33f,1.6f),V(.28f,9.46f,1.5f),V(.52f,9.52f,1.0f),V(.66f,9.36f,.5f),V(.73f,9.04f,.45f)},.022f,.010f,.5f,.6f); W(WG,{V(.73f,9.06f,.55f),V(.76f,8.84f,.60f),V(.70f,8.62f,.64f),V(.66f,8.38f,.55f)},.028f,.008f,.7f,.4f); W(WG,{V(.70f,8.62f,.70f),V(.66f,8.44f,.98f),V(.54f,8.30f,1.24f)},.016f,.008f,.9f,.2f); W(WG,{V(.52f,9.52f,1.0f),V(.50f,9.72f,.62f),V(.40f,9.90f,.30f)},.020f,.010f,.6f,.3f);
  W(WR,{V(.36f,9.62f,1.2f),V(.36f,9.82f,.8f),V(.26f,9.96f,.4f)},.010f,-.004f); W(WR,{V(.66f,9.26f,-.2f),V(.60f,9.06f,-.35f),V(.50f,8.66f,-.35f),V(.40f,8.30f,-.15f)},.012f,-.004f); W(WS,{V(.70f,9.00f,.10f),V(.66f,8.84f,-.15f),V(.60f,8.56f,-.25f)},.016f,0);
  Sd=Seat(H,V(0,9.24f,2.f),V(0,1,0),.004f); Sb[0]=Seat(H,V(.46f,9.30f,1.6f),V(0,1,0),.012f); Sb[1]=Seat(H,V(.70f,9.12f,1.0f),V(0,1,0),.012f); Sb[2]=Seat(H,V(.52f,9.52f,1.2f),V(0,1,0),.012f); LE={V(.735f,8.36f,.52f),V(.752f,8.29f,.53f),V(.762f,8.22f,.54f),V(.768f,8.15f,.545f)};
  // a vine of gold round the neck, with leaves
  { std::vector<V> K; Fld N=[](V p){ float h=headM(p); return smin(skinF(p,h),h+.018f,.05f); }; const int n=15; for(int i=0;i<=n;i++){ float t=(float)i/n; float a=-.9f+t*7.6f; float y=6.52f+.72f*t; float zc=mixf(.20f,.34f,ss(6.6f,7.9f,y)); K.push_back(V(sinf(a)*.85f,y+.05f*sinf(t*17),zc+cosf(a)*.85f)); } Wire w=wire(N,K,.026f,.014f,170,.5f,.4f); VI.push_back(w); for(int i=9;i<167;i+=9){ V o=w.P[i],T=nrm(w.P[i+1]-w.P[i-1]),Nn=gradF(N,o),B=nrm(cross(Nn,T)); float s=(i/9)%2?1.f:-1.f; Wire l; for(int j=0;j<=8;j++){ float u=j/8.f; V k=o+T*(.16f*u)+B*(s*.13f*u*(1.6f-.6f*u)); l.P.push_back(onto(N,k,.016f)); l.R.push_back(.004f+.030f*sinf(3.1416f*min(1.f,.12f+u*.95f))); } l.box(); VI.push_back(l); } }
  Ppec=joinP({{V(.40f,5.08f),V(.44f,5.40f),V(.40f,5.86f)},{V(.40f,5.86f),V(.62f,6.08f),V(1.02f,6.22f),V(1.46f,6.32f),V(1.84f,6.46f)},{V(1.84f,6.46f),V(1.82f,6.02f),V(1.72f,5.60f),V(1.40f,5.16f),V(.92f,4.96f),V(.40f,5.08f)}},6);
  VE={C2({V(.45f,5.44f),V(.76f,5.60f),V(1.20f,5.90f),V(1.84f,6.46f)},.034f,.8f,.6f),C2({V(.42f,5.18f),V(.86f,5.28f),V(1.36f,5.56f),V(1.80f,5.98f)},.028f,.8f,.6f)};
  Pcla=joinP({{V(.15f,6.14f),V(.24f,6.40f),V(.40f,6.68f),V(.62f,6.90f)},{V(.62f,6.90f),V(.98f,6.86f),V(1.34f,6.70f),V(1.62f,6.50f)},{V(1.62f,6.50f),V(1.28f,6.36f),V(.88f,6.26f),V(.48f,6.16f),V(.15f,6.14f)}},6); Pgem=symP({V(0,4.72f),V(.08f,4.92f),V(.115f,5.08f),V(0,5.24f)},6); Pabd=smoothP({V(.14f,4.76f),V(.40f,4.80f),V(.95f,4.82f),V(1.50f,5.04f),V(1.56f,4.2f),V(.14f,4.1f)},5);
  Plot=symP({V(0,-.30f),V(.36f,-.05f),V(.55f,.42f),V(.50f,.92f),V(.26f,1.34f),V(0,1.66f)},8); VC={C2({V(.0f,-.30f),V(.0f,.6f),V(.0f,1.66f)},.022f,.9f,.4f),C2({V(.04f,-.25f),V(.22f,.20f),V(.25f,.80f),V(.0f,1.66f)},.018f,.9f,.4f)};
  CO={Petal(V(.0f,6.45f,-.50f),V(0,1,-.10f),V(0,.10f,1),&Plot,-.03f,.30f),Petal(V(.62f,6.42f,-.42f),V(.42f,1,-.14f),V(-.22f,.12f,1),&Plot,-.04f,.32f),Petal(V(1.10f,6.34f,-.26f),V(.92f,.96f,-.16f),V(-.42f,.15f,1),&Plot,-.05f,.34f)}; }
static void falxSetup(){
  Fld H=headF; Pear=symP({V(0,-.12f),V(.17f,.02f),V(.235f,.28f),V(.19f,.62f),V(.10f,1.05f),V(0,1.52f)},8);
  CR=Blade({V(0,9.05f,.42f),V(0,9.72f,-.12f),V(0,10.20f,-.72f),V(0,10.66f,-1.06f),V(0,11.06f,-.90f),V(0,11.24f,-.48f)},{.52f,.44f,.25f,.130f,.062f,.008f},{.62f,.60f,.44f,.27f,.135f,.010f},120); EAR=Petal(V(.60f,8.52f,.36f),V(.60f,.30f,-.95f),V(.86f,.05f,.52f),&Pear,.085f,-.55f);
  // seams, raised lines and gold on the head
  auto W=[&](std::vector<Wire>&T,std::vector<V> K,float r,float off,float e0=.35f,float e1=.35f){ T.push_back(wire(H,K,r,off,44,e0,e1)); };
  W(WG,{V(.06f,9.02f,1.6f),V(.20f,9.24f,1.6f),V(.20f,9.52f,1.6f),V(.25f,9.86f,1.2f),V(.29f,10.08f,.5f),V(.23f,10.26f,-.05f),V(.11f,10.38f,-.30f),V(.015f,10.45f,-.40f)},.040f,.012f,.5f,.6f); W(WG,{V(0,10.43f,-.36f),V(0,10.62f,-.52f),V(0,10.82f,-.55f),V(0,11.00f,-.46f)},.026f,.010f,.8f,.2f);
  W(WG,{V(.78f,9.02f,.62f),V(.72f,9.36f,.74f),V(.52f,9.62f,.86f),V(.30f,9.72f,1.15f),V(.19f,9.56f,1.45f)},.030f,.010f,.5f,.4f);
  W(WG,{V(.74f,9.14f,.62f),V(.76f,9.42f,.20f),V(.60f,9.80f,-.24f),V(.40f,10.06f,-.76f),V(.24f,10.36f,-1.14f),V(.15f,10.66f,-1.28f),V(.10f,10.88f,-1.24f)},.036f,.012f,.6f,.2f);
  W(WG,{V(.70f,8.66f,.70f),V(.66f,8.46f,.98f),V(.52f,8.28f,1.22f),V(.38f,8.18f,1.32f)},.020f,.008f,.9f,.25f); W(WG,{V(.74f,9.12f,.62f),V(.78f,8.86f,.60f),V(.70f,8.62f,.66f),V(.64f,8.36f,.52f),V(.56f,8.12f,.44f)},.030f,.008f,.6f,.3f); W(WG,{V(.56f,9.60f,.84f),V(.64f,9.62f,.44f),V(.70f,9.50f,.10f)},.022f,.010f,.4f,.4f);
  W(WR,{V(.10f,9.60f,1.6f),V(.20f,9.92f,1.0f),V(.20f,10.12f,.4f),V(.12f,10.44f,-.20f)},.012f,-.004f); W(WR,{V(.66f,9.30f,-.30f),V(.62f,9.10f,-.45f),V(.52f,8.70f,-.45f),V(.46f,8.30f,-.25f)},.014f,-.004f);
  W(WS,{V(.44f,9.66f,1.1f),V(.46f,9.86f,.7f),V(.42f,10.02f,.2f),V(.34f,10.20f,-.3f)},.020f,0); W(WS,{V(.70f,9.06f,.10f),V(.66f,8.90f,-.20f),V(.62f,8.60f,-.35f)},.018f,0); W(WS,{V(.40f,10.08f,-.55f),V(.26f,10.34f,-.84f),V(.17f,10.62f,-1.00f),V(.10f,10.92f,-.90f),V(.05f,11.10f,-.72f)},.020f,0,.2f,.2f); W(WS,{V(.62f,9.78f,-.10f),V(.44f,10.02f,-.66f),V(.27f,10.32f,-1.02f),V(.17f,10.62f,-1.16f)},.018f,0,.2f,.2f);
  NB=neckLine(.026f,7.62f);
  Sm=Seat(H,V(0,9.26f,2.f),V(0,1,0),.004f); { float ys[3]={9.55f,9.79f,9.98f}; for(int i=0;i<3;i++) Sf[i]=Seat(H,V(0,ys[i],2.2f-.3f*i),V(0,1,0),.0f); } St=Seat(H,V(.62f,9.40f,1.f),V(-.30f,1,-.2f),.004f);
  Ppec=joinP({{V(.30f,5.00f),V(.27f,5.42f),V(.25f,5.84f)},{V(.25f,5.84f),V(.52f,6.10f),V(.98f,6.26f),V(1.46f,6.40f),V(1.88f,6.62f)},{V(1.88f,6.62f),V(1.84f,6.10f),V(1.72f,5.62f),V(1.36f,5.16f),V(.84f,4.92f),V(.30f,5.00f)}},6);
  VE={C2({V(.27f,5.40f),V(.66f,5.56f),V(1.16f,5.92f),V(1.88f,6.62f)},.036f,.8f,.6f),C2({V(.30f,5.12f),V(.80f,5.22f),V(1.34f,5.56f),V(1.80f,6.06f)},.030f,.8f,.6f),C2({V(.25f,5.78f),V(.62f,5.90f),V(1.02f,6.08f),V(1.46f,6.40f)},.028f,.8f,.5f)};
  Pcla=joinP({{V(.13f,6.12f),V(.22f,6.40f),V(.38f,6.70f),V(.60f,6.98f)},{V(.60f,6.98f),V(.98f,7.00f),V(1.36f,6.88f),V(1.66f,6.66f)},{V(1.66f,6.66f),V(1.30f,6.46f),V(.86f,6.34f),V(.44f,6.18f),V(.13f,6.12f)}},6);
  Pgem=symP({V(0,5.02f),V(.13f,5.28f),V(.225f,5.58f),V(.17f,5.86f),V(0,6.06f)},8); Pga=joinP({{V(-.26f,6.22f),V(-.13f,6.05f),V(0,5.90f)},{V(0,5.90f),V(.13f,6.05f),V(.26f,6.22f)},{V(.26f,6.22f),V(.14f,6.20f),V(.08f,6.32f),V(0,6.52f)},{V(0,6.52f),V(-.08f,6.32f),V(-.14f,6.20f),V(-.26f,6.22f)}},5); Pabd=smoothP({V(.14f,4.80f),V(.40f,4.76f),V(.95f,4.72f),V(1.50f,5.00f),V(1.56f,4.2f),V(.14f,4.1f)},5);
  Pcr=joinP({{V(-.46f,-.10f),V(-.20f,-.42f),V(.20f,-.46f),V(.56f,-.22f),V(.74f,.28f),V(.62f,.86f),V(.28f,1.32f),V(-.30f,1.66f)},{V(-.30f,1.66f),V(-.02f,1.26f),V(.08f,.86f),V(-.04f,.46f),V(-.46f,-.10f)}},6);
  VS={C2({V(.0f,-.40f),V(.34f,.20f),V(.36f,.80f),V(-.30f,1.66f)},.026f,.9f,.4f),C2({V(-.24f,-.36f),V(.14f,.24f),V(.22f,.80f),V(-.30f,1.66f)},.018f,.9f,.4f)};
  SK={1.f,.78f}; Pcr2=scaleP(Pcr,.78f); SH={Petal(V(1.34f,6.62f,-.24f),V(.20f,1.f,-.16f),V(.34f,.06f,.92f),&Pcr,.07f,-.38f),Petal(V(1.98f,6.52f,-.10f),V(.56f,1.f,-.14f),V(.22f,.05f,.95f),&Pcr2,.06f,-.40f)};
}
#ifndef VIEW
int main(int argc,char**argv){ float cell=atof(argv[1]); std::string n=argv[2]; LO=argc>3; FEM=n=="marea"; UP=FEM?.50f:.55f; GB.load((n+".grid").c_str()); GF.load((n+".face.grid").c_str()); EY=FEM?V(.360f,8.699f,1.227f):V(.348f,8.749f,1.241f); ER=FEM?.198f:.183f; if(FEM){ mareaSetup(); sculpt(mareaMap,mareaPaint,V(-3.2f,4.3f,-2.2f),V(3.2f,11.6f,2.6f),cell,{SKIN,SKIN2,EYE,SUIT,SHIRT,CAPE,DARK,GOLD,GEM},"out/"+n,NAMES); return 0; } falxSetup();
  sculpt(falxMap,falxPaint,V(-3.5f,4.3f,-2.4f),V(3.5f,12.0f,2.6f),cell,{SKIN,SKIN2,SUIT,CAPE,DARK,GOLD,GEM,GLOW},"out/"+n,NAMES); }
#endif
