// a long old hearse, own design: tall chrome grille, double lamps, curtains and bent chrome bars at the back
#include "base.h"
static Car C;
static float fins(V p,float d){ if(d>.5f) return d; float a=cone(p,V(.735f,.815f,2.42f),V(.790f,.805f,.80f),.115f,.080f); d=smin(d,a*.96f,.10f); float b=cone(p,V(.790f,.860f,-1.2f),V(.755f,.905f,-2.52f),.060f,.085f); return smin(d,b*.96f,.10f); }
static void init(){
  C.B.lo={2.44f,.270f, 2.60f,.305f, 2.665f,.40f, 2.680f,.58f, 2.660f,.74f, 2.590f,.850f, 2.42f,.900f, 2.10f,.930f, 1.60f,.955f, 1.10f,.972f, .50f,.980f, -.60f,.985f, -1.60f,.985f, -2.20f,.975f, -2.56f,.955f, -2.680f,.88f, -2.715f,.74f, -2.705f,.52f, -2.660f,.36f, -2.56f,.285f, -2.36f,.262f, -1.f,.225f, 0,.220f, 1.2f,.225f};
  C.B.up={1.24f,.87f, 1.14f,.950f, .96f,1.090f, .76f,1.265f, .58f,1.405f, .40f,1.490f, .10f,1.545f, -.50f,1.580f, -1.20f,1.592f, -1.80f,1.580f, -2.16f,1.548f, -2.33f,1.485f, -2.44f,1.36f, -2.56f,1.12f, -2.64f,.94f, -2.58f,.84f, -2.f,.80f, 0,.78f, .9f,.80f};
  C.B.w=Lut({0,.74f,.20f,.780f,.32f,.830f,.46f,.868f,.60f,.885f,.75f,.888f,.86f,.872f,.96f,.838f,1.06f,.812f,1.22f,.770f,1.38f,.715f,1.50f,.655f,1.60f,.585f});
  C.B.plan=Lut({-2.72f,.93f,-2.4f,.965f,-1.8f,.992f,-.9f,1.f,.8f,1.f,1.6f,.985f,2.2f,.955f,2.5f,.915f,2.68f,.86f});
  C.B.cr=.060f; C.B.bf=.075f; C.B.br=.055f; C.B.ubf=.20f; C.B.ubr=.09f; C.B.k=.085f; C.B.ku=.12f; C.B.kj=.03f; C.bulge=fins;
  C.W={{1.690f,.335f,.205f,.765f,2},{-1.560f,.335f,.205f,.765f,2}}; C.arch=.045f; C.lip=.005f;
  C.win={{.90f,1.010f, .66f,1.225f, .52f,1.335f, .42f,1.385f, -.28f,1.440f, -.28f,1.010f}, {-.38f,1.010f, -.38f,1.442f, -1.25f,1.462f, -1.25f,1.010f}}; C.wr=0;
  C.fy0=1.000f; C.fy1=1.430f; C.fz=.44f; C.fm=.062f; C.ry0=1.045f; C.ry1=1.440f; C.rz=-2.30f; C.rm=.115f; C.seal=CHROME; C.sealw=.008f; C.cab=.06f;
  C.sl={{.90f,.96f,.945f,.86f,.955f,.70f,.94f,.42f,.90f,.305f,-.29f,.305f,-.33f,.34f,-.33f,1.468f,-.28f,1.478f,.42f,1.425f,.56f,1.372f,.96f,1.02f}, {-1.36f,.98f,-1.36f,1.470f}, {-1.90f,.63f,-2.06f,.63f,-2.06f,.76f,-1.90f,.76f,-1.90f,.63f}};
  C.tl={{0,2.56f,.42f,2.53f,.56f,2.44f,.61f,1.30f,.565f,1.13f}, {.10f,2.48f,.16f,1.20f}}; C.fl={}; C.bl={{0,.430f,.60f,.430f,.665f,.49f,.68f,.94f,.555f,1.50f,0,1.520f}};
  C.cy=.40f; C.cz0=-2.30f; C.cz1=.82f; C.rows={{.02f,true,.50f}}; C.dash=.78f; C.handles={V(0,.880f,-.18f)}; C.hstyle=1; C.make(5.45f,1.60f); }
static void carMap(Acc&A,V p){ Skin K=common(A,p,C); float x=p.x,y=p.y,z=p.z,d=K.d; float pt=K.paint;
  if(d<.40f){
    // bumpers with rubber noses
    float bz=min(2.02f-z,2.02f+z); float bp=smax(max(fabsf(d-.050f)-.020f,fabsf(y-.455f)-.062f),max(max(bz,0.f)>0?(z>0?2.06f-z:2.06f+z):-1.f,-(K.arch-.03f)),.014f); A.add(CHROME,bp); A.add(RUBBER,on(d,max(fabsf(y-.455f)-.012f,2.06f-fabsf(z)),.04f,.079f,.006f));
    if(z>1.9f){ // the face: tall grille like a gate, double round lamps
      static const Pl CO={0,.880f,.125f,.880f,.225f,.785f,.135f,.540f,0,.540f,-.135f,.540f,-.225f,.785f,-.125f,.880f}; float gr=pd(x,y,CO,.012f); pt=smax(pt,-max(gr,-.08f-d),.007f); A.add(DARK,max(gr-.004f,fabsf(d+.066f)-.012f)); A.add(CHROME,on(d,fabsf(gr)-.017f,-.03f,.026f,.010f)); A.add(CHROME,max(max(gr,fabsf(per(y-.70f,.034f))-.0062f),fabsf(d+.014f)-.018f)); A.add(CHROME,max(max(gr,x-.010f),fabsf(d+.002f)-.016f)); A.add(CHROME,max(max(gr,fabsf(y-.785f)-.009f),fabsf(d+.002f)-.016f));
      for(int i=0;i<2;i++){ float r=sqrtf(powf(x-(.405f+.205f*i),2)+powf(y-.712f,2)); pt=smax(pt,-max(r-.088f,-.07f-d),.005f); A.add(CHROME,ext(fabsf(r-.090f)-.0095f,fabsf(d+.008f)-.022f,.006f)); A.add(LENS,on(d,r-.082f,-.045f,-.002f+.010f*(1-r*r/.0067f)+.0012f*bump(.001f,.004f,per(x,.017f)),.003f)); }
      A.add(CHROME,on(d,fabsf(rbox(x,y,.508f,.712f,.205f,.104f,.10f))-.005f,-.01f,.008f,.004f)); A.add(AMBER,on(d,rbox(x,y,.510f,.572f,.110f,.017f,.012f),-.02f,.010f,.006f)); }
    if(z<-2.f){ float la=rbox(x,y,.760f,.720f,.044f,.175f,.030f); pt=smax(pt,-max(la,-.05f-d),.005f); A.add(CHROME,on(d,fabsf(la)-.009f,-.03f,.012f,.006f)); A.add(RED,on(d,max(la+.004f,.655f-y),-.04f,.006f+.0018f*bump(.001f,.004f,per(y,.018f)))); A.add(LENS,on(d,max(la+.004f,y-.648f),-.04f,.006f)); A.add(PLATE,on(d,rbox(x,y,0,.640f,.260f,.056f,.010f),-.02f,.010f)); A.add(CHROME,on(d,fabsf(rbox(x,y,0,.640f,.275f,.071f,.012f))-.006f,-.01f,.012f,.004f)); A.add(CHROME,on(d,rbox(x,y,0,.900f,.13f,.017f,.015f),-.01f,.034f,.012f)); }
    // the closed panel behind the windows: a bent chrome bar on it, like on a pram
    if(x>.3f){ Pl b={-1.50f,1.090f,-1.60f,1.060f,-1.76f,1.090f,-1.92f,1.250f,-2.06f,1.390f,-2.20f,1.400f}; static const Pl S=[](Pl q){ Pl o; int n=q.size()/2; for(int i=0;i+1<n;i++) for(int k=0;k<12;k++){ float t=k/12.f; auto G=[&](int j,int c){ j=max(0,min(n-1,j)); return q[2*j+c]; }; for(int c=0;c<2;c++){ float a=G(i-1,c),b1=G(i,c),c1=G(i+1,c),d1=G(i+2,c); o.push_back(.5f*(2*b1+(c1-a)*t+(2*a-5*b1+4*c1-d1)*t*t+(3*b1-a-3*c1+d1)*t*t*t)); } } o.push_back(q[2*n-2]); o.push_back(q[2*n-1]); return o; }(b); if(z<-1.35f&&z>-2.35f&&y>.9f){ float l=ld(z,y,S); A.add(CHROME,sqrtf(l*l+powf(d-.012f,2))-.013f); for(int i=0;i<2;i++){ float cx=i?-2.20f:-1.50f,cy=i?1.400f:1.090f; A.add(CHROME,ell(V(d-.006f,y-cy,z-cx),V(),V(.026f,.036f,.036f))); } float m=sqrtf(powf(z+1.84f,2)+powf(y-1.17f,2)); A.add(CHROME,ell(V(d-.010f,m,0),V(),V(.022f,.050f,.050f))); } }
    float s1=max(max(fabsf(y-.625f)-.012f,-(K.arch-.03f)),max(z-2.12f,-2.36f-z)); if(x>.5f){ A.add(CHROME,on(d,s1,-.01f,.013f,.008f)); A.add(CHROME,on(d,max(max(fabsf(y-.290f)-.022f,-(K.arch-.03f)),fabsf(z)-1.9f),-.02f,.010f,.006f)); }
    A.add(CHROME,smax(max(fabsf(x)-.008f,max(1.28f-z,z-2.50f)),on(d,-1.f,-.01f,.012f,.006f),.004f)); A.add(TRIM,on(d,max(fabsf(z-1.185f)-.022f,x-.60f),-.02f,.004f)); if(!LIGHTC) A.add(STEEL,cone(p,V(.05f,1.000f,1.150f),V(.50f,1.035f,1.00f),.0062f,.0052f)); 
    // roof rails for wreaths
    if(!FARC){ float rr=sqrtf(powf(x-.515f,2)+powf(y-1.660f,2)); A.add(CHROME,ext(rr-.0125f,max(z-(-.20f),-2.05f-z),.004f)); for(float zz:{-.22f,-.82f,-1.42f,-2.03f}) A.add(CHROME,cyl(p,V(.515f,1.52f,zz),V(.515f,1.655f,zz),.0105f,.004f)); } }
  else if(d<.6f) A.add(CHROME,max(fabsf(x-.515f),fabsf(y-1.6f))-.08f>0?.2f:.1f);
  // curtains behind the back windows
  if(d<.3f){ float cu=max(max(z+.36f,-2.34f-z),1.00f-y); float fold=.016f*sinf(z*62.f+2.f*sinf(y*3.f)); float gather=ss(1.12f,1.20f,y)*ss(1.30f,1.20f,y)*0; float sw=x-(K.hw-.050f)-fold+gather; A.add(CLOTH,max(max(fabsf(sw)-.006f,cu),d+.030f)); }
  if(!FARC){ V q=p-V(.965f,1.060f,.900f); if(len(q)<.30f){ float m=box(q,V(),V(.070f,.052f,.040f),.034f); m=smax(m,-box(q,V(0,0,-.05f),V(.058f,.040f,.02f),.012f),.004f); A.add(CHROME,m); A.add(CHROME,cone(p,V(.835f,.985f,.93f),V(.930f,1.030f,.905f),.013f,.010f)); } else A.add(CHROME,len(q)-.14f); }
  if(!FARC){ float s=max(fabsf(p.x),fabsf(p.z-2.60f)); if(s<.3f&&y>.7f){ A.add(CHROME,cone(p,V(0,.90f,2.585f),V(0,.985f,2.560f),.014f,.004f)); V q=p-V(0,.985f,2.560f); if(len(q)<.12f) A.add(CHROME,max(batd(q.x*170,-(q.y)*170+0)/170,fabsf(q.z)-.006f)); } }
  A.add(PAINT,pt); }
static V carPaint(int m,V p,V c){ switch(m){ case PAINT: return V(.030f,.031f,.036f); case TRIM: return V(.030f,.030f,.032f); case DARK: return V(.012f,.012f,.013f); case RUBBER: return V(.020f,.020f,.021f); case STEEL: return V(.36f,.37f,.38f); case CHROME: return V(.80f,.81f,.83f); case SEAT: return V(.10f,.030f,.030f); case GLASS: return V(.02f,.025f,.025f); case PLATE: return V(.70f,.70f,.66f);
  case CLOTH: return V(.17f,.050f,.135f); case AMBER: return V(.78f,.30f,.05f); case RED: return V(.46f,.018f,.016f); case LENS: return V(.62f,.64f,.62f); } return V(.2f,.2f,.2f); }
int main(int c,char**v){ init(); return carMain(c,v,carMap,carPaint,V(-1.10f,-.02f,-2.82f),V(1.10f,1.72f,2.80f),C); }
