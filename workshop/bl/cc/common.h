#include "../../race/chars/base.h"
#include "mesher.h"
#define RGB(r,g,b) V(powf(r/255.f,2.2f),powf(g/255.f,2.2f),powf(b/255.f,2.2f))
static const char* NAMES[NM]={"skin","skin2","eye","lid","lip","tooth","mouth","hair","brow","suit","shirt","red","cape","gold","metal","dark","glow","horn","fur","gem"};
static float bump(float w,float e,float x){return ss(w+e,w,fabsf(x));}
static float rnd(float a,float b,float r){return sqrtf(a*a+b*b)-r;}
static Grid GB; static Tex Tc,Tl,Tb;
static float link(V p,V a,V b,float R,float r,int i){ V d=nrm(b-a),c=(a+b)*.5f; V u=fabsf(d.y)<.9f?V(0,1,0):V(1,0,0); V s=nrm(cross(d,u)),t=cross(s,d); if(i&1){V k=s;s=t;t=k;} V q=p-c; float x=dot(q,d),y=dot(q,t),z=dot(q,s); float L=len(b-a)*.5f; x=max(fabsf(x)-L*.55f,0.f); float l=sqrtf(x*x+y*y)-R; return sqrtf(l*l+z*z)-r; }
