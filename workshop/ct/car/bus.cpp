// an old city bus, own design: rounded box, big windows, two folding doors, round lamps
#include "base.h"
static Car C; static F2 FD;
static const float WB=1.235f;
static void init(){
  C.B.lo={5.96f,.355f, 6.10f,.385f, 6.175f,.48f, 6.205f,.68f, 6.215f,1.00f, 6.200f,1.32f, 6.150f,1.62f, 6.075f,2.05f, 5.995f,2.45f, 5.930f,2.70f, 5.840f,2.865f, 5.660f,2.955f, 5.30f,2.985f, 3.f,2.995f, 0,2.998f, -3.f,2.995f, -5.50f,2.985f, -5.90f,2.95f, -6.075f,2.865f, -6.155f,2.70f, -6.185f,2.35f, -6.205f,1.50f, -6.205f,.75f, -6.185f,.50f, -6.10f,.385f, -5.96f,.355f, -3.f,.330f, 0,.330f, 3.f,.330f};
  C.B.w=Lut({0,1.18f,.33f,1.195f,.50f,1.222f,.80f,1.235f,1.30f,1.236f,1.80f,1.226f,2.30f,1.200f,2.60f,1.172f,2.80f,1.140f,3.00f,1.095f});
  C.B.plan=Lut({-6.25f,.972f,-5.9f,.988f,-5.2f,1.f,5.f,1.f,5.6f,.985f,5.95f,.958f,6.25f,.92f});
  C.B.cr=.030f; C.B.bf=.090f; C.B.br=.040f; C.B.k=.20f; C.B.ku=.1f; C.B.kj=.03f;
  C.W={{3.500f,.480f,.280f,1.075f,3},{-2.420f,.480f,.300f,1.065f,3}}; C.arch=.070f; C.lip=.012f;
  auto R=[](float a,float b,float c,float d,float r){ return Pl{a+r,c,b-r,c,b-r*.3f,c+r*.3f,b,c+r,b,d-r,b-r*.3f,d-r*.3f,b-r,d,a+r,d,a+r*.3f,d-r*.3f,a,d-r,a,c+r,a+r*.3f,c+r*.3f}; };
  C.win={R(2.62f,4.16f,1.36f,2.36f,.07f),R(.94f,2.52f,1.36f,2.36f,.07f),R(-2.24f,-.68f,1.36f,2.36f,.07f),R(-3.90f,-2.34f,1.36f,2.36f,.07f),R(-5.56f,-4.00f,1.36f,2.36f,.07f),R(4.36f,4.83f,.62f,2.34f,.05f),R(4.95f,5.42f,.62f,2.34f,.05f),R(-.49f,-.02f+.12f,.62f,2.34f,.05f),R(.22f,.73f,.62f,2.34f,.05f),R(5.56f,5.80f,1.20f,2.26f,.05f)}; C.wr=0;
  C.fy0=1.18f; C.fy1=2.34f; C.fz=5.6f; C.fm=.095f; C.ry0=1.55f; C.ry1=2.38f; C.rz=-5.9f; C.rm=.17f; C.sealw=.013f; C.cab=.07f;
  C.sl={{4.30f,.45f,4.30f,2.42f,5.48f,2.42f,5.48f,.45f,4.30f,.45f},{4.89f,.45f,4.89f,2.42f},{-.55f,.45f,-.55f,2.42f,.79f,2.42f,.79f,.45f,-.55f,.45f},{.16f,.45f,.16f,2.42f},{2.55f,.42f,2.55f,1.10f},{1.70f,.42f,1.70f,1.10f},{-3.25f,.42f,-3.25f,1.10f},{-4.10f,.42f,-4.10f,1.10f},{-5.05f,.42f,-5.05f,1.10f},{-5.85f,.42f,-5.85f,1.10f},{-6.2f,1.10f,-.62f,1.10f},{.86f,1.10f,4.24f,1.10f}};
  C.tl={}; C.fl={{0,.80f,.98f,.80f},{0,1.11f,1.10f,1.11f}}; C.bl={{.95f,.62f,.95f,1.42f,0,1.42f},{0,.62f,.95f,.62f}}; C.gw=.0045f;
  C.cy=.42f; C.cz0=-5.4f; C.cz1=6.0f; C.dash=5.62f; C.handles={}; C.make(12.45f,3.02f); }
static void carMap(Acc&A,V p){ Skin K=common(A,p,C); float x=p.x,y=p.y,z=p.z,d=K.d; float pt=K.paint;
  if(d<.05f&&d>-1.3f){ // inside: seats in rows, poles, floor over the wheels
    if(y<1.75f&&y>.35f){ static const float ZS[]={3.05f,2.30f,1.55f,-1.15f,-1.90f,-2.65f,-3.40f,-4.15f,-4.90f}; float b=1e9; for(float s:ZS) if(fabsf(z-s)<b) b=fabsf(z-s); float zc=0; for(float s:ZS) if(fabsf(z-s)==b) zc=s; V q=p-V(.74f,.90f,zc); float s=box(q,V(0,0,0),V(.40f,.045f,.21f),.04f); V r=rX(q-V(0,.02f,-.20f),-.14f); s=min(s,box(r,V(0,.34f,0),V(.40f,.36f,.030f),.03f)); s=max(s,d+.09f); A.add(SEAT,s); A.add(CHROME,torus(r,V(0,.70f,0),V(0,0,1),.20f,.012f)); A.add(TRIM,box(q,V(0,-.25f,0),V(.05f,.25f,.15f),.01f)); }
    A.add(INNER,max(fabsf(y-.415f)-.015f,d+.05f)); float px=fabsf(x-.36f),pz=fabsf(per(z-1.f,1.5f)); if(px<.3f) A.add(AMBER,max(sqrtf(px*px+pz*pz)-.017f,d+.10f)); A.add(AMBER,max(sqrtf(powf(x-.40f,2)+powf(y-2.45f,2))-.016f,d+.10f)); }
  else if(d<.3f) A.add(SEAT,max(.06f,d>0?d:.1f));
  if(d<.40f){
    if(z>5.f){ // the face
      for(int i=0;i<2;i++){ float r=sqrtf(powf(x-(.68f+.255f*i),2)+powf(y-.955f,2)); pt=smax(pt,-max(r-.106f,-.07f-d),.005f); A.add(CHROME,ext(fabsf(r-.108f)-.011f,fabsf(d+.006f)-.022f,.006f)); if(i==0) A.add(LENS,on(d,r-.099f,-.045f,-.002f+.012f*(1-r*r/.0098f)+.0014f*bump(.001f,.004f,per(x,.020f)),.003f)); else A.add(AMBER,on(d,r-.099f,-.045f,.004f+.0016f*bump(.001f,.004f,per(r,.018f)),.003f)); }
      float gr=rbox(x,y,0,.955f,.440f,.075f,.03f); pt=smax(pt,-max(gr,-.05f-d),.006f); A.add(DARK,max(gr-.004f,fabsf(d+.040f)-.010f)); A.add(TRIM,max(max(gr,fabsf(per(y-.955f,.030f))-.0075f),fabsf(d+.012f)-.012f)); A.add(CHROME,on(d,fabsf(gr)-.010f,-.02f,.010f,.006f));
      float sg=rbox(x,y,0,2.590f,.790f,.125f,.04f); pt=smax(pt,-max(sg,-.04f-d),.006f); A.add(DARK,max(sg-.003f,fabsf(d+.030f)-.006f)); A.add(RUBBER,on(d,fabsf(sg)-.013f,-.03f,.008f,.006f));
      A.add(RUBBER,max(max(x-.012f,fabsf(d+.004f)-.009f),K.win));
      if(!LIGHTC) A.add(TRIM,cone(V(x,y,z),V(.05f,1.150f,6.235f),V(.62f,1.70f,6.10f),.010f,.009f)); }
    // bumpers, skirts with a step in the sheet
    float ez=max(5.30f-z,5.66f+z)>0&&fabsf(z)<5.3f?1.f:-1.f; float bz=min(5.62f-z,5.62f+z); A.add(TRIM,on(d,max(fabsf(y-.520f)-.115f,bz),-.02f,.040f,.020f)); (void)ez; A.add(PLATE,on(d,max(rbox(x,y,0,.520f,.260f,.056f,.010f),0.f-fabsf(z)+5.f),.02f,.046f));
    if(x>.8f){ A.add(CHROME,on(d,max(max(fabsf(y-1.115f)-.012f,fabsf(z)-6.05f),min(fabsf(z-4.89f)-.60f,fabsf(z-.12f)-.68f)<0?.05f:-1.f),-.01f,.010f,.006f)); A.add(TRIM,on(d,max(max(fabsf(y-.445f)-.030f,-(K.arch-.02f)),max(fabsf(z)-5.6f,min(fabsf(z-4.89f)-.60f,fabsf(z-.12f)-.68f)<0?.05f:-1.f)),-.01f,.012f,.008f)); 
      // top slits of the windows
      if(y>1.9f){ float w=max(K.win+.0f,2.045f-y); A.add(RUBBER,max(max(K.win,fabsf(y-2.045f)-.013f),max(fabsf(d+.006f)-.010f,min(fabsf(z-4.89f)-.60f,fabsf(z-.12f)-.68f)<0?.05f:-1.f))); (void)w; } }
    // rubber between the wings of the doors, handles
    if(x>.8f){ for(float zz:{4.89f,.16f}) A.add(RUBBER,on(d,max(max(fabsf(z-zz)-.022f,.46f-y),y-2.41f),-.02f,.007f,.005f)); }
    if(z<-5.6f){ // the back: engine lid with slits, lamps
      float gr=rbox(x,y,0,.930f,.70f,.17f,.02f); pt=smax(pt,-max(max(gr,-(fabsf(per(y-.93f,.046f))-.0085f)),-.03f-d),.004f); for(int i=0;i<3;i++){ float r=sqrtf(powf(x-1.045f,2)+powf(y-(.80f+.185f*i),2)); A.add(CHROME,ext(fabsf(r-.076f)-.009f,fabsf(d-.004f)-.014f,.006f)); A.add(i==0?LENS:i==1?RED:AMBER,on(d,r-.070f,-.01f,.012f+.0016f*bump(.001f,.004f,per(r,.016f)),.006f)); } float sg=rbox(x,y,.0f,2.590f,.30f,.115f,.03f); pt=smax(pt,-max(sg,-.03f-d),.006f); A.add(DARK,max(sg-.003f,fabsf(d+.026f)-.005f)); A.add(TRIM,on(d,fabsf(sg)-.010f,-.03f,.006f,.005f)); } }
  // roof: hatches and the cooling box
  { A.add(PAINT,box(p,V(0,3.045f,2.6f),V(.36f,.050f,.42f),.03f)); A.add(PAINT,box(p,V(0,3.045f,-4.4f),V(.36f,.050f,.42f),.03f)); float ac=box(p,V(0,3.100f,-1.2f),V(.78f,.125f,1.25f),.06f); ac+=.010f*bump(.006f,.006f,per(z,.14f))*ss(.5f,.6f,x)*ss(.92f,.90f,x); A.add(PAINT,ac); }
  // big mirrors on arms
  if(!FARC){ V q=p-V(1.30f,2.02f,6.20f); if(len(q)<.7f){ V r=rY(q,.25f); float m=box(r,V(0,0,0),V(.095f,.190f,.045f),.035f); m=smax(m,-box(r,V(0,0,-.056f),V(.080f,.170f,.020f),.012f),.004f); A.add(TRIM,m); A.add(CHROME,box(r,V(0,0,-.034f),V(.078f,.168f,.004f),.003f)); static const Tube T{V(1.02f,2.46f,5.90f),V(1.14f,2.47f,6.10f),V(1.27f,2.42f,6.19f),V(1.30f,2.25f,6.20f)}; A.add(TRIM,hose(p,T,.016f)); } else A.add(TRIM,len(q)-.6f); }
  A.add(DARK,box(p,V(0,.40f,-4.6f),V(.7f,.10f,.9f),.03f)); A.add(DARK,cyl(p,V(0,.48f,-2.42f),V(.9f,.48f,-2.42f),.08f)); A.add(DARK,cyl(p,V(0,.48f,3.5f),V(.9f,.48f,3.5f),.06f));
  A.add(PAINT,pt); }
static V carPaint(int m,V p,V c){ switch(m){ case PAINT: { V w=PLAIN?V(1,1,1):V(.64f,.61f,.52f); V red(.30f,.030f,.026f); if(p.y<1.10f) return red; if(p.y>1.17f&&p.y<1.215f&&p.z<5.9f) return red; if(p.y>2.47f&&p.y<2.80f&&fabsf(p.z)<6.f&&p.x>.8f) return red*.9f; return w; }
  case TRIM: return V(.030f,.031f,.033f); case DARK: return V(.014f,.014f,.015f); case RUBBER: return V(.020f,.020f,.021f); case STEEL: return V(.36f,.36f,.36f); case CHROME: return V(.72f,.73f,.75f); case SEAT: return V(.16f,.055f,.030f); case GLASS: return V(.02f,.025f,.025f); case PLATE: return V(.70f,.70f,.66f); case INNER: return V(.065f,.060f,.055f);
  case AMBER: return fabsf(p.z)<5.7f?V(.62f,.36f,.05f):V(.78f,.28f,.04f); case RED: return V(.46f,.018f,.016f); case LENS: return V(.62f,.64f,.62f); } return V(.2f,.2f,.2f); }
int main(int c,char**v){ init(); return carMain(c,v,carMap,carPaint,V(-1.45f,-.02f,-6.32f),V(1.45f,3.26f,6.34f),C); }
