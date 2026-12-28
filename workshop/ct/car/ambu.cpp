// an ambulance with a big box, own design; the sign is a drop of blood with a pulse line
#include "base.h"
static Car C; static const float BX=1.165f;
static void init(){
  C.B.lo={3.44f,.430f, 3.60f,.455f, 3.685f,.54f, 3.710f,.70f, 3.705f,.90f, 3.665f,1.060f, 3.560f,1.165f, 3.36f,1.245f, 3.12f,1.305f, 2.90f,1.340f, 2.40f,1.355f, 1.60f,1.355f, 1.45f,1.33f, 1.42f,1.20f, 1.42f,.60f, 1.46f,.45f, 1.70f,.425f, 2.6f,.425f};
  C.B.up={3.08f,1.25f, 2.99f,1.335f, 2.78f,1.545f, 2.52f,1.795f, 2.32f,1.985f, 2.14f,2.085f, 1.92f,2.125f, 1.65f,2.135f, 1.47f,2.11f, 1.42f,2.00f, 1.42f,1.40f, 1.44f,1.22f, 1.7f,1.16f, 2.6f,1.17f};
  C.B.w=Lut({0,.84f,.42f,.875f,.56f,.930f,.75f,.960f,1.0f,.965f,1.18f,.955f,1.32f,.930f,1.55f,.870f,1.85f,.785f,2.05f,.720f,2.15f,.680f});
  C.B.plan=Lut({1.4f,1.f,2.4f,1.f,2.9f,.985f,3.3f,.955f,3.55f,.915f,3.72f,.87f});
  C.B.cr=.030f; C.B.bf=.085f; C.B.br=0; C.B.ubf=.17f; C.B.ubr=0; C.B.k=.10f; C.B.ku=.10f; C.B.kj=.03f;
  C.W={{2.730f,.380f,.235f,.830f,3},{-1.820f,.380f,.300f,.985f,3}}; C.arch=.060f; C.lip=.010f;
  C.win={{2.665f,1.385f, 2.615f,1.480f, 2.30f,1.785f, 2.19f,1.880f, 2.08f,1.930f, 1.78f,1.945f, 1.78f,1.385f}}; C.wr=0;
  C.fy0=1.375f; C.fy1=1.965f; C.fz=2.14f; C.fm=.065f; C.cab=.06f;
  C.sl={{2.74f,1.34f,2.80f,1.22f,2.81f,1.05f,2.52f,.85f,2.30f,.62f,2.26f,.52f,1.74f,.52f,1.70f,.56f,1.70f,1.965f,1.74f,1.985f,2.16f,1.975f,2.33f,1.925f,2.80f,1.46f}, {3.66f,1.06f,3.05f,1.155f,2.84f,1.20f}};
  C.tl={{0,3.60f,.50f,3.565f,.66f,3.47f,.715f,3.06f}}; C.fl={}; C.bl={};
  C.cy=.70f; C.cz0=1.5f; C.cz1=2.70f; C.rows={{1.98f,false,.86f}}; C.dash=2.72f; C.handles={V(0,1.215f,1.84f)}; C.hstyle=0; C.make(7.5f,2.8f); }
static const std::vector<Pl> SIDE={{1.22f,.78f,1.22f,2.40f,.48f,2.40f,.48f,.78f,1.22f,.78f},{.36f,.80f,.36f,1.46f,-.62f,1.46f,-.62f,.80f,.36f,.80f},{-.78f,1.02f,-.78f,2.40f,-1.18f,2.40f,-1.18f,1.02f,-.78f,1.02f},{-2.60f,.80f,-2.60f,1.46f,-3.44f,1.46f,-3.44f,.80f,-2.60f,.80f}}; static const std::vector<Pl> BACK={{0,.80f,0,2.42f},{.0f,.80f,.86f,.80f,.86f,2.42f,.0f,2.42f}}; static F2 FS,FB;
static void carMap(Acc&A,V p){ Skin K=common(A,p,C); float x=p.x,y=p.y,z=p.z,d=K.d; float pt=K.paint;
  // the box
  { V c(0,1.690f,-1.075f),h(BX,1.040f,2.545f); float o=box(p,c,h,.055f); if(o<.6f){ float ar=sqrtf((z+1.82f)*(z+1.82f)+(y-.38f)*(y-.38f))-.47f; float out=o; bool sd=BX-x<.06f&&fabsf(z+1.075f)<2.5f; float win=1e9; if(x>.6f&&x>BX-.10f){ float e=FS(z,y); out+=.011f*bump(.002f,.0035f,e); win=min(rbox(z,y,.85f,1.980f,.225f,.250f,.05f),rbox(z,y,-.12f,2.020f,.40f,.205f,.05f)); out+=.004f*bump(.004f,.004f,fabsf(y-2.52f)-.03f); }
      if(z<-3.55f){ float e=FB(x,y); out+=.011f*bump(.002f,.0035f,e); win=rbox(x,y,.43f,1.965f,.255f,.275f,.05f); }
      float b=smax(max(out,-(o+.045f)),-max(ar,.62f-x),.010f); b=smax(b,-max(win,-.06f-o),.004f); A.add(PAINT,b); A.add(GLASS,max(fabsf(o+.012f)-.003f,win-.004f)); A.add(RUBBER,max(fabsf(o+.002f)-.0085f,fabsf(win-.004f)-.013f)); if(win<.05f&&o>-.2f) WIN=win; A.add(DARK,smax(smax(o+.050f,-max(ar-.01f,.55f-x),.01f),-max(win,-.45f-o),.006f));
      if(LIGHTC) A.add(DARK,max(o+.011f,-max(ar-.01f,.55f-x)));
      // white curtains low in the windows: milky lower half
      if(win<.1f) A.add(CLOTH,max(max(win-.03f,fabsf(o+.060f)-.006f),y-1.985f));
      // edges of bright metal, rain strips, rings over the wheels
      A.add(STEEL,on(o,max(fabsf(y-.705f)-.045f,-(ar-.0f)),-.02f,.010f,.006f)); A.add(STEEL,on(o,fabsf(y-2.475f)-.012f,-.01f,.018f,.008f)); if(x>.7f) A.add(STEEL,on(o,max(fabsf(ar-.006f)-.030f,.62f-y),-.03f,.016f,.012f));
      if(x>.6f){ for(V q0:{V(BX,1.135f,1.115f),V(BX,1.135f,.250f),V(BX,1.55f,-.86f),V(BX,1.135f,-2.72f)}) { V q=p-q0; if(fabsf(q.y)<.2f&&fabsf(q.z)<.2f){ A.add(STEEL,box(q,V(.004f,0,0),V(.010f,.058f,.034f),.008f)); A.add(CHROME,box(q,V(.022f,0,0),V(.008f,.040f,.010f),.006f)); } } }
      if(z<-3.4f){ V q=p-V(.085f,1.33f,-3.62f); A.add(CHROME,box(q,V(0,0,-.03f),V(.012f,.10f,.012f),.008f)); for(float yy:{1.02f,1.62f,2.28f}) A.add(STEEL,box(p,V(.885f,yy,-3.628f),V(.040f,.030f,.014f),.008f)); 
        // lamps at the back
        for(int i=0;i<3;i++){ V c2(1.015f,1.06f+.20f*i,-3.625f); float l=box(p,c2,V(.075f,.075f,.022f),.02f); A.add(TRIM,box(p,c2,V(.088f,.088f,.012f),.02f)); A.add(i==0?LENS:i==1?AMBER:RED,l+.0015f*bump(.001f,.004f,per(x,.018f))); } }
      // blinkers along the top
      if(y>2.3f){ if(x>1.0f) for(float zz:{1.10f,-.35f,-1.8f,-3.25f}) { V q=p-V(BX,2.600f,zz); A.add(TRIM,box(q,V(0,0,0),V(.012f,.058f,.115f),.012f)); A.add(zz<1.f&&zz>-3.f?LENS:BLUE,box(q,V(.006f,0,0),V(.024f,.044f,.100f),.016f)); } if(z>1.2f) for(float xx:{.30f,.90f}){ V q=p-V(xx,2.600f,1.47f); A.add(TRIM,box(q,V(0,0,0),V(.125f,.062f,.012f),.012f)); A.add(xx>.5f?BLUE:LENS,box(q,V(0,0,.006f),V(.110f,.048f,.026f),.016f)); } if(z<-3.3f) for(float xx:{.36f,.92f}){ V q=p-V(xx,2.600f,-3.62f); A.add(TRIM,box(q,V(0,0,0),V(.125f,.058f,.012f),.012f)); A.add(xx>.5f?BLUE:RED,box(q,V(0,0,-.006f),V(.110f,.044f,.026f),.016f)); } }
      (void)sd; } else A.add(PAINT,o-.05f); }
  // rear step, rubber blocks, underside
  A.add(STEEL,box(p,V(0,.560f,-3.70f),V(.98f,.022f,.115f),.012f)); if(!FARC) A.add(TRIM,box(p,V(.62f,.560f,-3.80f),V(.085f,.055f,.045f),.02f)); A.add(DARK,box(p,V(.42f,.545f,-1.1f),V(.06f,.09f,2.5f),.01f)); A.add(DARK,cyl(p,V(0,.38f,-1.82f),V(.80f,.38f,-1.82f),.055f)); A.add(PLATE,box(p,V(0,.690f,-3.630f),V(.26f,.056f,.006f),.004f));
  if(d<.45f&&z>1.4f){
    if(z>3.f){ float gr=rbox(x,y,0,.845f,.520f,.115f,.03f); pt=smax(pt,-max(gr,-.085f-d),.007f); A.add(DARK,max(gr-.004f,fabsf(d+.072f)-.012f)); A.add(TRIM,on(d,fabsf(gr)-.012f,-.03f,.008f,.005f)); A.add(TRIM,max(max(gr,fabsf(per(y-.845f,.046f))-.010f),fabsf(d+.024f)-.018f));
      float la=rbox(x,y,.690f,.865f,.110f,.088f,.030f); pt=smax(pt,-max(la,-.07f-d),.006f); A.add(TRIM,on(d,fabsf(la)-.009f,-.045f,.005f,.004f)); A.add(LENS,on(d,la+.004f,-.045f,-.005f+.0018f*bump(.001f,.004f,per(x,.024f)))); float lb=rbox(x,y,.850f,.865f,.034f,.088f,.016f); pt=smax(pt,-max(lb,-.05f-d),.005f); A.add(AMBER,on(d,lb+.003f,-.04f,-.002f+.0015f*bump(.001f,.003f,per(y,.014f)))); }
    float bp=on(d,max(fabsf(y-.575f)-.110f,2.f-z+1.25f),-.02f,.045f,.022f); bp=smax(bp,-max(K.arch-.0f,.46f-x),.01f); A.add(TRIM,bp); A.add(PLATE,on(d,rbox(x,y,0,.575f,.260f,.056f,.010f),.02f,.051f));
    A.add(TRIM,on(d,max(fabsf(z-3.02f)-.030f,x-.70f),-.02f,.004f)); if(!LIGHTC) A.add(TRIM,cone(p,V(.06f,1.365f,2.985f),V(.60f,1.400f,2.82f),.0075f,.0065f)); }
  // the light bar over the cab
  { float b=box(p,V(0,2.190f,1.92f),V(.700f,.075f,.135f),.05f); A.add(TRIM,max(b,min(fabsf(y-2.12f)-.022f,x-.20f))); A.add(BLUE,max(max(b+.003f,.215f-x),2.143f-y)+.002f*bump(.001f,.005f,per(x,.030f))); A.add(TRIM,box(p,V(.45f,2.115f,1.92f),V(.05f,.03f,.06f),.01f)); }
  if(!FARC){ V q=p-V(1.120f,1.52f,2.700f); if(len(q)<.55f){ V r=rY(q,.10f); float m=box(r,V(),V(.095f,.170f,.045f),.030f); m=smax(m,-box(r,V(0,0,-.056f),V(.080f,.150f,.020f),.012f),.004f); A.add(TRIM,m); A.add(CHROME,box(r,V(0,0,-.034f),V(.078f,.148f,.004f),.003f)); A.add(TRIM,cone(p,V(.925f,1.37f,2.72f),V(1.06f,1.41f,2.71f),.014f,.012f)); A.add(TRIM,cone(p,V(.875f,1.60f,2.60f),V(1.06f,1.63f,2.69f),.012f,.012f)); } else A.add(TRIM,len(q)-.22f); }
  A.add(PAINT,pt); }
static float drop(float z,float y){ float r=sqrtf(z*z+(y+.045f)*(y+.045f))-.165f; Pl t={0,.300f,.135f,.050f,-.135f,.050f}; return min(r,pd(z,y,t,.012f)); }
static V carPaint(int m,V p,V c){ switch(m){ case PAINT: { V w=PLAIN?V(1,1,1):V(.66f,.65f,.60f); V red(.50f,.030f,.022f),ora(.80f,.22f,.03f); if(p.z<1.52f){ if(p.y>1.50f&&p.y<1.64f) return red; if(p.y>1.665f&&p.y<1.695f) return ora; } else { if(p.y>1.085f+.0f&&p.y<1.165f&&p.x>.5f) return red; if(p.y>1.175f&&p.y<1.195f&&p.x>.5f) return ora; }
      if(p.x>1.1f&&p.z<-1.3f&&p.z>-3.4f){ float zz=p.z+2.62f,yy=p.y-2.03f; float q=drop(zz,yy); if(q<0){ Pl u={-.13f,-.05f,-.06f,-.05f,-.035f,.045f,.005f,-.145f,.035f,-.010f,.055f,-.05f,.13f,-.05f}; return ld(zz,yy,u)<.0105f?w:red; } if(fabsf(q-.022f)<.006f) return red; } return w; }
  case TRIM: return V(.030f,.031f,.033f); case DARK: return V(.014f,.014f,.015f); case RUBBER: return V(.020f,.020f,.021f); case STEEL: return V(.42f,.43f,.44f); case CHROME: return V(.76f,.77f,.79f); case SEAT: return V(.040f,.050f,.075f); case GLASS: return V(.02f,.025f,.025f); case PLATE: return V(.70f,.70f,.66f); case CLOTH: return V(.42f,.44f,.44f);
  case BLUE: return V(.030f,.10f,.62f); case AMBER: return V(.78f,.28f,.04f); case RED: return V(.46f,.018f,.016f); case LENS: return V(.62f,.64f,.62f); } return V(.2f,.2f,.2f); }
int main(int c,char**v){ init(); FS=F2(-3.7f,1.6f,.5f,2.8f,.003f,[](float a,float b){return lines(a,b,SIDE);}); FB=F2(0,1.3f,.5f,2.8f,.003f,[](float a,float b){return lines(a,b,BACK);}); return carMain(c,v,carMap,carPaint,V(-1.25f,-.02f,-3.86f),V(1.25f,2.80f,3.78f),C); }
