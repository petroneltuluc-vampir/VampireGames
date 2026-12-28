// a working pickup, own design: square and high, steel bumpers, an old tarpaulin over the load
#include "base.h"
static Car C; static Pl TAIL;
static float flares(V p,float d){ if(d>.4f) return d; for(auto&w:C.W){ float r=sqrtf((p.z-w.z)*(p.z-w.z)+(p.y-w.R)*(p.y-w.R)); float q=smax(max(fabsf(r-w.R-.115f)-.062f,.435f-p.y),max(p.x-.955f,.60f-p.x),.03f); d=smin(d,q,.05f); } return d; }
static void init(){
  C.B.lo={2.38f,.475f, 2.56f,.490f, 2.635f,.54f, 2.655f,.64f, 2.655f,.86f, 2.640f,.985f, 2.585f,1.055f, 2.42f,1.092f, 2.05f,1.128f, 1.60f,1.158f, 1.25f,1.175f, .80f,1.182f, .20f,1.184f, -.26f,1.184f, -.330f,1.165f, -.348f,1.10f, -.348f,.80f, -.345f,.52f, -.32f,.445f, -.20f,.425f, .50f,.420f, 1.40f,.430f};
  C.B.up={1.36f,1.09f, 1.27f,1.165f, 1.10f,1.300f, .88f,1.470f, .70f,1.610f, .58f,1.685f, .42f,1.728f, .16f,1.745f, -.08f,1.738f, -.21f,1.700f, -.275f,1.61f, -.305f,1.42f, -.325f,1.20f, -.325f,1.08f, 0,1.02f, .8f,1.02f};
  C.B.w=Lut({0,.78f,.42f,.835f,.55f,.880f,.72f,.905f,.90f,.912f,1.05f,.905f,1.13f,.888f,1.18f,.862f,1.35f,.805f,1.55f,.735f,1.68f,.685f,1.76f,.655f});
  C.B.plan=Lut({-2.7f,1.f,.9f,1.f,1.6f,.992f,2.2f,.972f,2.5f,.945f,2.66f,.905f});
  C.B.cr=.030f; C.B.bf=.045f; C.B.br=.0f; C.B.ubf=.13f; C.B.ubr=.04f; C.B.k=.060f; C.B.ku=.085f; C.B.kj=.03f; C.bulge=flares;
  C.W={{1.690f,.375f,.245f,.790f,1},{-1.555f,.375f,.245f,.790f,1}}; C.arch=.060f; C.lip=.0f;
  C.win={{1.03f,1.225f, .66f,1.535f, .52f,1.592f, -.085f,1.600f, -.085f,1.225f}}; C.wr=-.0f;
  C.fy0=1.215f; C.fy1=1.612f; C.fz=.50f; C.fm=.060f; C.ry0=1.24f; C.ry1=1.60f; C.rz=-.20f; C.rm=.13f; C.cab=.06f;
  C.sl={{1.02f,1.172f,1.065f,1.08f,1.075f,.92f,1.075f,.62f,1.05f,.535f,-.08f,.535f,-.128f,.58f,-.128f,1.618f,-.08f,1.638f,.52f,1.628f,.70f,1.565f,1.10f,1.235f}, {-.32f,.98f,1.05f,.98f}, {1.09f,.98f,2.62f,.955f}};
  C.tl={{0,2.545f,.60f,2.530f,.735f,2.45f,.775f,1.33f,.72f,1.285f}, {.25f,2.50f,.29f,1.36f}}; C.fl={}; C.bl={};
  C.cy=.62f; C.cz0=-.20f; C.cz1=.95f; C.rows={{.16f,true,.74f}}; C.dash=.92f; C.handles={V(0,1.075f,.015f)}; C.hstyle=0; C.make(5.5f,1.76f); }
static float sack(V p,V c,V r,float a){ V q=rY(p-c,a); float n=.012f*(vn(p*7.f)-.5f); return smax(ell(q,V(),r),-r.y*.8f-q.y,.05f)+n; }
static void carMap(Acc&A,V p){ Skin K=common(A,p,C); float x=p.x,y=p.y,z=p.z,d=K.d; float pt=K.paint;
  // the bed: walls, floor, tail board
  { V c(0,.86f,-1.52f),h(.915f,.300f,1.155f); float o=box(p,c,h,.035f); if(o<.5f){ float out=o; for(auto&w:C.W) if(w.z<0){ float r=sqrtf((z-w.z)*(z-w.z)+(y-w.R)*(y-w.R)); float q=smax(max(fabsf(r-w.R-.115f)-.062f,.435f-y),max(x-.955f,.60f-x),.03f); out=smin(out,q,.05f); }
      float g=1e9; g=min(g,fabsf(y-1.045f)+(z<-2.6f)); if(x>.7f) out+=.010f*bump(.003f,.012f,y-.985f); if(z<-2.60f){ float e=rbox(x,y,0,.860f,.800f,.262f,.02f); out+=.012f*bump(.002f,.004f,e); out+=.014f*ss(.0f,-.02f,rbox(x,y,0,.860f,.66f,.15f,.03f)); }
      float in=box(p,V(0,1.16f,-1.52f),V(.845f,.440f,1.085f),.03f); float b=smax(out,-in,.012f); b=smax(b,-max(K.arch,.46f-x),.010f); b=max(b,-(out+.05f)*(y<.70f&&fabsf(z+1.5f)<1.f&&x<.8f)); A.add(PAINT,b); float ribs=.012f*ss(.35f,.55f,fabsf(per(x,.16f))/.08f); A.add(DARK,box(p,V(0,.715f-ribs,-1.52f),V(.85f,.022f,1.09f),.01f));
      float wh=sqrtf((z+1.555f)*(z+1.555f)+(y-.375f)*(y-.375f))-.50f; A.add(PAINT,max(max(wh,-(wh+.03f)),max(max(.60f-x,x-.86f),.70f-y)));
      // the load under a tarpaulin, tied down
      float t1=smin(sack(p,V(.16f,.92f,-1.10f),V(.60f,.34f,.55f),.2f),sack(p,V(.0f,.88f,-1.95f),V(.68f,.30f,.60f),-.1f),.18f); t1+=.010f*sinf(z*21.f+3.f*vn(p*4.f)+x*5.f)*ss(.6f,1.05f,y); t1=max(t1,-(t1+.04f)); A.add(CLOTH,max(t1,x-.835f)); for(float zz:{-.95f,-1.52f,-2.10f}){ float e=t1; A.add(SEAT,sqrtf(powf(max(fabsf(e)-.004f,0.f),2)+powf(z-zz+.05f*sinf(x*3.f),2))-.010f+max(0.f,x-.84f)); }
      A.add(TRIM,box(p,V(.880f,1.166f,-1.52f),V(.040f,.012f,1.15f),.008f)); } else A.add(PAINT,o-.10f); }
  if(d<.40f){
    if(z>1.8f){ // the face: big grille with a cross bar, square lamps one over the other
      float gr=rbox(x,y,0,.845f,.560f,.130f,.018f); pt=smax(pt,-max(gr,-.085f-d),.007f); A.add(DARK,max(gr-.004f,fabsf(d+.072f)-.012f)); A.add(CHROME,on(d,fabsf(gr)-.013f,-.03f,.012f,.006f)); A.add(TRIM,max(max(gr,fabsf(per(y-.845f,.034f))-.0065f),fabsf(d+.026f)-.016f)); A.add(CHROME,max(max(gr,min(fabsf(y-.845f),fabsf(fabsf(x)-.19f)+.004f)-.013f),fabsf(d+.006f)-.012f));
      float la=rbox(x,y,.690f,.898f,.098f,.066f,.014f),lb=rbox(x,y,.690f,.752f,.098f,.036f,.012f); float l2=min(la,lb); pt=smax(pt,-max(l2,-.07f-d),.006f); A.add(CHROME,on(d,fabsf(l2)-.009f,-.045f,.008f,.004f)); A.add(LENS,on(d,la+.004f,-.045f,-.006f+.0018f*bump(.001f,.004f,per(x,.024f)))); A.add(AMBER,on(d,lb+.004f,-.045f,-.004f+.0018f*bump(.001f,.004f,per(x,.016f)))); }
    A.add(TRIM,on(d,max(fabsf(z-1.315f)-.028f,x-.68f),-.02f,.004f));
    if(!LIGHTC) A.add(TRIM,cone(p,V(.06f,1.205f,1.285f),V(.56f,1.240f,1.12f),.0070f,.0060f)); }
  // steel bumpers, plates, steps, underside
  { float bx=box(V(x,y,z+.045f*x*x),V(0,.560f,2.735f),V(.900f,.085f,.055f),.022f); bx=smax(bx,-box(V(x,y,z+.045f*x*x),V(0,.560f,2.795f),V(.84f,.022f,.030f),.008f),.006f); A.add(CHROME,bx); A.add(DARK,box(p,V(.42f,.560f,2.64f),V(.05f,.04f,.08f),.008f)); A.add(PLATE,box(p,V(0,.560f,2.798f),V(.26f,.056f,.006f),.004f)); A.add(TRIM,box(p,V(0,.440f,2.63f),V(.80f,.050f,.06f),.02f)); }
  { float bx=box(p,V(0,.560f,-2.770f),V(.880f,.070f,.070f),.020f); A.add(CHROME,bx); A.add(TRIM,box(p,V(0,.634f,-2.770f),V(.80f,.006f,.055f),.004f)); A.add(PLATE,box(p,V(0,.565f,-2.842f),V(.26f,.056f,.004f),.003f)); if(!LIGHTC) A.add(STEEL,ball(p,V(0,.52f,-2.87f),.026f)); A.add(TRIM,box(p,V(.3f,.545f,-2.69f),V(.05f,.05f,.06f),.01f)); }
  { float la=box(p,V(.868f,.900f,-2.668f),V(.042f,.150f,.018f),.010f); float rib=.0016f*bump(.001f,.004f,per(y,.017f)); float q=y; A.add(RED,max(la,max(.865f-q,-1.f))+rib); A.add(AMBER,max(la,max(q-.860f,.812f-q))+rib); A.add(LENS,max(la,q-.806f)+rib); A.add(TRIM,box(p,V(0,1.065f,-2.690f),V(.095f,.030f,.012f),.008f)); }
  if(!FARC) A.add(TRIM,box(p,V(.930f,.400f,.30f),V(.045f,.022f,.72f),.012f)); A.add(DARK,box(p,V(.52f,.520f,-1.2f),V(.05f,.065f,1.45f),.01f)); A.add(DARK,box(p,V(0,.50f,-.2f),V(.45f,.05f,.6f),.02f)); A.add(DARK,cyl(p,V(0,.375f,-1.555f),V(.68f,.375f,-1.555f),.045f)); A.add(DARK,ball(p,V(0,.375f,-1.555f),.12f));
  if(!FARC){ V q=p-V(1.005f,1.295f,.915f); if(len(q)<.45f){ V r=rY(q,.12f); float m=box(r,V(),V(.082f,.118f,.042f),.026f); m=smax(m,-box(r,V(0,0,-.052f),V(.068f,.102f,.020f),.012f),.004f); A.add(TRIM,m); A.add(CHROME,box(r,V(0,0,-.031f),V(.066f,.100f,.004f),.003f)); A.add(TRIM,cone(p,V(.850f,1.215f,.94f),V(.955f,1.235f,.925f),.016f,.014f)); A.add(TRIM,cone(p,V(.850f,1.300f,.89f),V(.955f,1.330f,.915f),.012f,.012f)); } else A.add(TRIM,len(q)-.18f); }
  A.add(PAINT,pt); }
static V carPaint(int m,V p,V c){ switch(m){ case PAINT: return V(.30f,.22f,.10f); case TRIM: return V(.035f,.035f,.037f); case DARK: return V(.014f,.014f,.015f); case RUBBER: return V(.020f,.020f,.021f); case STEEL: return V(.33f,.33f,.32f); case CHROME: return V(.72f,.73f,.75f); case SEAT: return p.z<-.4f?V(.20f,.15f,.09f):V(.085f,.060f,.045f); case GLASS: return V(.02f,.025f,.025f); case PLATE: return V(.70f,.68f,.60f);
  case CLOTH: return mix(V(.075f,.092f,.060f),V(.115f,.120f,.080f),fbm(p*5.f)); case AMBER: return V(.78f,.28f,.04f); case RED: return V(.46f,.018f,.016f); case LENS: return V(.62f,.64f,.62f); } return V(.2f,.2f,.2f); }
int main(int c,char**v){ init(); return carMain(c,v,carMap,carPaint,V(-1.15f,-.02f,-2.92f),V(1.15f,1.82f,2.84f),C); }
