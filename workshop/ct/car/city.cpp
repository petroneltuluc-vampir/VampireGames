// a small hatchback, own design: soft wedge, black bumpers, square lamps
#include "base.h"
static Car C;
static void init(){
  C.B.lo={1.72f,.225f, 1.86f,.262f, 1.925f,.34f, 1.948f,.46f, 1.945f,.58f, 1.915f,.688f, 1.83f,.742f, 1.62f,.792f, 1.30f,.846f, .98f,.892f, .60f,.915f, 0,.930f, -.70f,.940f, -1.40f,.945f, -1.74f,.935f, -1.855f,.905f, -1.905f,.82f, -1.930f,.66f, -1.935f,.48f, -1.905f,.34f, -1.83f,.262f, -1.68f,.225f, -1.f,.200f, 0,.195f, 1.f,.200f};
  C.B.up={1.10f,.80f, 1.02f,.868f, .80f,1.010f, .52f,1.190f, .30f,1.318f, .10f,1.378f, -.25f,1.412f, -.75f,1.414f, -1.15f,1.392f, -1.34f,1.352f, -1.47f,1.25f, -1.65f,1.075f, -1.79f,.93f, -1.84f,.82f, -1.5f,.76f, 0,.74f};
  C.B.w=Lut({0,.70f,.20f,.735f,.30f,.785f,.45f,.812f,.60f,.822f,.70f,.822f,.80f,.812f,.90f,.788f,.95f,.768f,1.10f,.715f,1.25f,.655f,1.36f,.600f,1.42f,.570f});
  C.B.plan=Lut({-1.95f,.905f,-1.75f,.955f,-1.3f,.985f,-.6f,1.f,.6f,1.f,1.2f,.985f,1.6f,.955f,1.80f,.925f,1.95f,.890f});
  C.B.cr=.050f; C.B.bf=.17f; C.B.br=.10f; C.B.ubf=.20f; C.B.ubr=.12f; C.B.k=.085f; C.B.ku=.105f; C.B.kj=.035f;
  C.W={{1.185f,.285f,.185f,.705f,1},{-1.215f,.285f,.185f,.705f,1}}; C.arch=.048f;
  C.win={{.735f,.945f, .27f,1.262f, .13f,1.302f, -.35f,1.325f, -.35f,.945f}, {-.43f,.945f, -.43f,1.325f, -.98f,1.312f, -1.12f,1.285f, -1.215f,1.20f, -1.33f,.965f}}; for(auto&w:C.win) for(size_t i=0;i<w.size();i++) ; C.wr=0;
  C.fy0=.925f; C.fy1=1.318f; C.fz=.10f; C.fm=.062f; C.ry0=.965f; C.ry1=1.302f; C.rz=-1.28f; C.rm=.095f;
  C.sl={{.62f,.90f,.665f,.80f,.690f,.60f,.690f,.40f,.64f,.29f,-.36f,.29f,-.392f,.33f,-.392f,1.338f,-.35f,1.352f,.13f,1.332f,.30f,1.280f,.80f,.95f}, {1.62f,.742f,.90f,.865f}, {-1.50f,.76f,-1.66f,.76f,-1.66f,.62f,-1.50f,.62f,-1.50f,.76f}};
  C.tl={{0,1.775f,.55f,1.70f,.60f,1.64f,.665f,1.02f,.60f,.985f}, {.560f,.12f,.563f,-1.25f}};
  C.fl={}; C.bl={{.0f,.585f,.60f,.585f,.655f,.64f,.655f,.92f,.560f,1.33f}};
  C.cy=.30f; C.cz0=-1.42f; C.cz1=.70f; C.rows={{-.12f,false,.42f},{-.98f,true,.42f}}; C.dash=.60f; C.handles={V(0,.845f,-.255f)}; C.hstyle=0; C.make(3.9f,1.42f); }
static void cityMap(Acc&A,V p){ Skin K=common(A,p,C); float x=p.x,y=p.y,z=p.z,d=K.d; float pt=K.paint;
  if(d<.35f){
    // bumpers: black plastic round both ends, as far as the wheel houses
    float by=y-.415f; float reg=max(fabsf(by)-.088f,max(-K.arch+.012f,min(1.30f-z,1.33f+z))); float bp=on(d,reg,-.03f,.030f-.02f*ss(.05f,.09f,fabsf(by)),.014f); bp=smax(bp,-on(d,max(fabsf(y-.418f)-.010f,.60f-fabsf(z)),.020f,.09f,.004f),.004f); A.add(TRIM,bp);
    if(z>1.3f){ // the face: a slim grille between two square lamps
      float gr=rbox(x,y,0,.632f,.405f,.040f,.012f); pt=smax(pt,-max(gr,-.07f-d),.006f); A.add(DARK,max(gr-.004f,fabsf(d+.058f)-.012f)); A.add(TRIM,max(max(gr,fabsf(per(y-.632f,.0205f))-.0042f),fabsf(d+.016f)-.012f)); A.add(TRIM,max(max(gr,fabsf(per(x,.135f))-.004f),fabsf(d+.024f)-.012f)); A.add(TRIM,on(d,fabsf(gr)-.007f,-.03f,.005f)); A.add(CHROME,on(d,rbox(x,y,.30f,.632f,.055f,.0055f,.004f),-.03f,.006f,.002f));
      float la=rbox(x,y,.548f,.632f,.128f,.062f,.022f); pt=smax(pt,-max(la,-.08f-d),.006f); A.add(TRIM,on(d,fabsf(la-.002f)-.008f,-.05f,.003f)); A.add(LENS,on(d,la+.004f,-.045f,-.006f+.002f*(bump(.001f,.004f,per(x,.022f)))));
      float bl=rbox(x,y,.728f,.632f,.044f,.056f,.018f); pt=smax(pt,-max(bl,-.06f-d),.005f); A.add(AMBER,on(d,bl+.003f,-.045f,-.003f+.0015f*bump(.001f,.003f,per(y,.012f)))); 
      A.add(TRIM,on(d,rbox(x,y,0,.418f,.285f,.066f,.012f),-.02f,.036f)); A.add(PLATE,on(d,rbox(x,y,0,.420f,.260f,.056f,.010f),.02f,.041f));
      float fg=rbox(x,y,.0f,.268f,.42f,.022f,.012f); A.add(DARK,on(d,fg,-.05f,.006f)); }
    if(z<-1.3f){ // the back: tall lamps beside the lid
      float la=rbox(x,y,.715f,.735f,.050f,.125f,.018f); pt=smax(pt,-max(la,-.06f-d),.005f); A.add(TRIM,on(d,fabsf(la-.001f)-.007f,-.04f,.004f)); float rib=.0018f*bump(.001f,.004f,per(y,.016f)); A.add(RED,on(d,max(la+.004f,.722f-y),-.05f,.002f+rib)); A.add(AMBER,on(d,max(la+.004f,max(y-.716f,.668f-y)),-.05f,.002f+rib)); A.add(LENS,on(d,max(la+.004f,y-.662f),-.05f,.002f+rib));
      A.add(TRIM,on(d,rbox(x,y,0,.690f,.300f,.072f,.014f),-.03f,.006f)); A.add(PLATE,on(d,rbox(x,y,0,.678f,.260f,.056f,.010f),.0f,.011f)); A.add(TRIM,on(d,rbox(x,y,0,.775f,.13f,.016f,.010f),-.02f,.026f,.008f));
      if(!LIGHTC) A.add(STEEL,ext(fabsf(sqrtf(powf(x-.40f,2)+powf(y-.215f,2))-.024f)-.004f,fabsf(z+1.80f)-.10f,.003f)); if(!LIGHTC) A.add(RUBBER,cone(p,V(0,.985f,-1.835f),V(.02f,1.13f,-1.70f),.007f,.005f)); }
    // rubber strip along the side, sill
    float st=max(max(fabsf(y-.560f)-.026f,-(K.arch-.030f)),max(z-1.62f,-1.70f-z)); if(x>.5f) A.add(TRIM,on(d,st,-.02f,.012f,.008f)); if(x>.5f) A.add(DARK,on(d,max(max(y-.262f,.205f-y),max(-(K.arch-.02f),fabsf(z)-1.5f)),-.03f,.004f));
    // rain gutter, wipers, side mirrors, aerial
    if(!LIGHTC) A.add(TRIM,cone(p,V(.06f,.925f,1.005f),V(.50f,.958f,.86f),.0065f,.0055f)); if(!LIGHTC) A.add(TRIM,on(d,seg2(x,z,.10f,.955f,.60f,.80f)-.006f,.012f,.020f,.002f)); A.add(TRIM,max(on(d,max(fabsf(z-1.035f)-.045f,x-.62f),-.02f,.004f),.0f)==0?on(d,max(fabsf(z-1.035f)-.045f,x-.62f),-.02f,.004f):on(d,max(fabsf(z-1.035f)-.045f,x-.62f),-.02f,.004f)); }
  if(!FARC){ V q=p-V(.875f,1.005f,.640f); if(len(q)<.40f){ V r=rY(q,.18f); float m=box(r,V(),V(.092f,.062f,.045f),.030f); m=smax(m,-box(r,V(0,0,-.055f),V(.078f,.050f,.020f),.012f),.004f); A.add(TRIM,m); A.add(CHROME,box(r,V(0,0,-.034f),V(.076f,.048f,.004f),.003f)); A.add(TRIM,cone(p,V(.745f,.955f,.655f),V(.81f,.985f,.65f),.026f,.022f)); } else A.add(TRIM,len(q)-.14f); }
  A.add(PAINT,pt); }
static V cityPaint(int m,V p,V c){ switch(m){ case PAINT: return V(.42f,.05f,.045f); case TRIM: return V(.030f,.031f,.033f); case DARK: return V(.012f,.012f,.013f); case RUBBER: return V(.020f,.020f,.021f); case STEEL: return V(.36f,.37f,.38f); case CHROME: return V(.80f,.81f,.83f); case SEAT: return V(.075f,.070f,.070f); case GLASS: return V(.02f,.025f,.025f); case PLATE: return V(.72f,.72f,.68f);
  case AMBER: return V(.78f,.26f,.03f); case RED: return V(.50f,.020f,.018f); case LENS: { float r=eld(p.x-.548f,p.y-.632f,.115f,.050f); float k=p.z>0?1.f:.6f; return V(.62f,.64f,.62f)*(k*(.55f+.45f*ss(.0f,-.03f,r))); } } return V(.2f,.2f,.2f); }
int main(int c,char**v){ init(); return carMain(c,v,cityMap,cityPaint,V(-1.05f,-.02f,-2.02f),V(1.05f,1.50f,2.05f),C); }
