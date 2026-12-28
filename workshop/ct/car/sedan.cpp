// an old round saloon, own design: chrome bumpers, round lamps in full wings, big hub caps
#include "base.h"
static Car C;
static float wings(V p,float d){ if(d>.5f) return d; float a=cone(p,V(.585f,.735f,1.70f),V(.655f,.655f,.70f),.185f,.150f); d=smin(d,a*.96f,.13f); float b=ell(p,V(.62f,.600f,-1.20f),V(.215f,.285f,.70f)); d=smin(d,b,.12f); return d; }
static void init(){
  C.B.lo={1.70f,.240f, 1.86f,.285f, 1.955f,.40f, 1.985f,.56f, 1.960f,.72f, 1.875f,.845f, 1.70f,.925f, 1.42f,.970f, 1.05f,.995f, .70f,1.003f, 0,1.005f, -.70f,1.f, -1.20f,.985f, -1.60f,.945f, -1.86f,.870f, -2.00f,.745f, -2.050f,.585f, -2.030f,.425f, -1.94f,.300f, -1.76f,.240f, -1.f,.205f, 0,.200f, 1.f,.205f};
  C.B.up={1.02f,.88f, .93f,.965f, .78f,1.090f, .60f,1.235f, .42f,1.365f, .22f,1.448f, -.05f,1.488f, -.40f,1.496f, -.74f,1.465f, -1.03f,1.390f, -1.26f,1.265f, -1.44f,1.105f, -1.56f,.965f, -1.52f,.87f, -1.2f,.80f, 0,.78f, .8f,.81f};
  C.B.w=Lut({0,.60f,.20f,.655f,.30f,.710f,.42f,.752f,.55f,.772f,.70f,.774f,.82f,.755f,.92f,.722f,1.00f,.690f,1.12f,.658f,1.27f,.605f,1.40f,.535f,1.50f,.460f});
  C.B.plan=Lut({-2.05f,.80f,-1.85f,.885f,-1.5f,.955f,-.9f,.995f,-.2f,1.f,.6f,.995f,1.1f,.965f,1.5f,.915f,1.8f,.845f,2.0f,.76f});
  C.B.cr=.085f; C.B.bf=.20f; C.B.br=.20f; C.B.ubf=.26f; C.B.ubr=.24f; C.B.k=.17f; C.B.ku=.19f; C.B.kj=.06f; C.bulge=wings;
  C.W={{1.205f,.300f,.165f,.680f,2},{-1.215f,.300f,.165f,.680f,2}}; C.arch=.040f; C.lip=.006f;
  C.win={{.585f,1.035f, .52f,1.115f, .36f,1.255f, .23f,1.330f, .10f,1.362f, -.27f,1.372f, -.27f,1.030f}, {-.375f,1.030f, -.375f,1.372f, -.66f,1.345f, -.85f,1.285f, -.99f,1.190f, -1.085f,1.075f, -1.08f,1.035f}}; for(auto&w:C.win) w=soft(w,8); C.wr=-.0f;
  C.fy0=1.030f; C.fy1=1.372f; C.fz=.18f; C.fm=.085f; C.ry0=1.055f; C.ry1=1.335f; C.rz=-1.02f; C.rm=.155f; C.seal=CHROME; C.sealw=.009f; C.cab=.07f;
  C.sl={{.625f,1.0f,.66f,.90f,.675f,.70f,.655f,.42f,.60f,.285f,-.28f,.285f,-.318f,.33f,-.322f,1.385f,-.27f,1.400f,.10f,1.392f,.25f,1.358f,.40f,1.265f,.68f,1.02f}, {-1.02f,1.02f,-1.32f,.94f}};
  C.tl={{0,1.900f,.20f,1.880f,.30f,1.838f,.37f,1.775f,.415f,1.70f,.450f,1.55f,.495f,1.10f,.495f,1.03f,.47f,.98f}, {.0f,-1.53f,.40f,-1.49f,.53f,-1.40f,.55f,-1.62f,.50f,-1.94f}};
  C.fl={}; C.bl={{.0f,.52f,.44f,.52f,.51f,.60f,.515f,.92f}};
  C.cy=.33f; C.cz0=-1.40f; C.cz1=.62f; C.rows={{-.10f,true,.46f},{-.92f,true,.46f}}; C.dash=.55f; C.handles={V(0,.905f,-.18f)}; C.hstyle=1; C.make(4.1f,1.50f); }
static void carMap(Acc&A,V p){ Skin K=common(A,p,C); float x=p.x,y=p.y,z=p.z,d=K.d; float pt=K.paint; V m=V(x,y,z);
  if(d<.40f){
    // chrome bumpers with two horns
    float ez=max(1.36f-z,1.42f+z); float reg=max(fabsf(y-.405f)-.052f,min(max(1.45f-z,.0f),max(1.55f+z,.0f))>0?.0f:-1.f); float bz=min(1.40f-z,1.50f+z); (void)ez;(void)reg; A.add(CHROME,smax(max(fabsf(d-.052f)-.016f+.10f*(y-.405f)*(y-.405f)*4,fabsf(y-.405f)-.052f),max(bz,-(K.arch-.02f)),.012f));
    if(z>1.2f){ if(!FARC) A.add(CHROME,ell(p,V(.335f,.420f,1.965f+.03f),V(.034f,.092f,.040f))); A.add(CHROME,cyl(p,V(.335f,.405f,1.80f),V(.335f,.405f,1.99f),.018f)); }
    else if(z<-1.2f){ if(!FARC) A.add(CHROME,ell(p,V(.335f,.420f,-2.060f),V(.034f,.092f,.040f))); A.add(CHROME,cyl(p,V(.335f,.405f,-1.90f),V(.335f,.405f,-2.06f),.018f)); }
    if(z>1.1f){ // the face: a wide mouth with bars, a crest over it
      Pl dummy; float gr=smax(eld(x,y-.640f,.400f,.118f),-(y-.545f),.03f); pt=smax(pt,-max(gr,-.075f-d),.010f); A.add(DARK,max(gr-.004f,fabsf(d+.064f)-.012f)); A.add(CHROME,ext(sqrtf(gr*gr+powf(d-.002f,2))-.0135f,-1.f,.001f)); A.add(CHROME,max(max(gr,fabsf(per(y-.640f,.036f))-.0062f),fabsf(d+.014f)-.014f)); A.add(CHROME,max(max(gr,x-.012f),fabsf(d+.006f)-.018f));
      A.add(CHROME,on(d,rbox(x,y,.500f,.555f,.050f,.024f,.022f),-.01f,.013f)); A.add(AMBER,on(d,rbox(x,y,.500f,.555f,.041f,.016f,.015f),.0f,.021f,.008f)); }
    if(z>-.5f&&y>.7f){ float zz=z; A.add(CHROME,smax(max(fabsf(x)-.0085f,max(.98f-zz,zz-1.88f)),on(d,-1.f,-.01f,.013f,.006f),.004f)); A.add(CHROME,cone(p,V(0,.930f,1.78f),V(0,.972f,1.50f),.016f,.007f)); }
    if(z<-1.f){ A.add(CHROME,on(d,rbox(x,y,.0f,.655f,.285f,.074f,.014f),-.02f,.006f)); A.add(PLATE,on(d,rbox(x,y,0,.650f,.260f,.056f,.010f),.0f,.011f)); A.add(CHROME,on(d,rbox(x,y,.0f,.765f,.105f,.016f,.014f),-.01f,.030f,.012f)); if(!LIGHTC) A.add(STEEL,ext(fabsf(sqrtf(powf(x-.42f,2)+powf(y-.225f,2))-.022f)-.004f,fabsf(z+1.86f)-.12f,.003f));
      V q=p-V(.655f,.690f,-1.905f); float r=ell(q,V(),V(.052f,.088f,.060f)); A.add(CHROME,ell(q,V(-.004f,0,.014f),V(.062f,.100f,.058f))); A.add(RED,r+.0016f*bump(.001f,.004f,per(q.y,.014f))); }
    if(z>1.f){ A.add(PLATE,on(d,rbox(x,y,0,.405f,.260f,.056f,.010f),.066f,.076f)); }
    // strips
    float s1=max(max(fabsf(y-.700f+.03f*ss(.4f,1.6f,z))-.0085f,-(K.arch-.05f)),max(z-1.52f,-1.72f-z)); if(x>.5f) A.add(CHROME,on(d,s1,-.01f,.011f,.007f)); if(x>.5f) A.add(CHROME,on(d,max(max(fabsf(y-.268f)-.016f,-(K.arch-.03f)),fabsf(z)-1.2f),-.02f,.010f,.006f));
    if(!LIGHTC) A.add(STEEL,cone(p,V(.05f,1.005f,.925f),V(.38f,1.080f,.745f),.0062f,.0052f)); }
  // head lamps in the wings
  { V q=p-V(.600f,.742f,1.905f); if(len(q)<.35f){ V n=nrm(V(.06f,.05f,1)); float h=dot(q,n); float r=len(q-n*h); A.add(CHROME,ext(fabsf(r-.108f)-.014f,fabsf(h-.004f)-.026f,.012f)); A.add(LENS,ell(V(r,h-.0f,0),V(),V(.102f,.038f,.102f))+.0014f*bump(.001f,.004f,per(q.x,.018f))); pt=smax(pt,-max(r-.106f,-.012f-h),.006f); } else A.add(CHROME,len(q)-.16f); }
  if(!FARC){ V q=p-V(.815f,1.055f,.560f); if(len(q)<.30f){ A.add(CHROME,ell(q,V(),V(.062f,.062f,.030f))); A.add(CHROME,cone(p,V(.690f,1.000f,.60f),V(.795f,1.030f,.565f),.0085f,.0075f)); } else A.add(CHROME,len(q)-.16f); }
  A.add(PAINT,pt); }
static V carPaint(int m,V p,V c){ switch(m){ case PAINT: return V(.10f,.22f,.26f); case TRIM: return V(.055f,.040f,.030f); case DARK: return V(.012f,.012f,.013f); case RUBBER: return V(.020f,.020f,.021f); case STEEL: return V(.36f,.37f,.38f); case CHROME: return V(.80f,.81f,.83f); case SEAT: return V(.14f,.050f,.035f); case GLASS: return V(.02f,.025f,.025f); case PLATE: return V(.05f,.05f,.055f);
  case AMBER: return V(.78f,.30f,.05f); case RED: return V(.46f,.018f,.016f); case LENS: return V(.62f,.64f,.62f); } return V(.2f,.2f,.2f); }
int main(int c,char**v){ init(); return carMain(c,v,carMap,carPaint,V(-1.05f,-.02f,-2.16f),V(1.05f,1.55f,2.08f),C); }
