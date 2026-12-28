// A small ray marcher for cartoon characters that are built from soft shapes
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <thread>
#include <atomic>
#include <algorithm>
using namespace std;
struct V{float x,y,z; V(float a=0,float b=0,float c=0):x(a),y(b),z(c){} };
static inline V operator+(V a,V b){return V(a.x+b.x,a.y+b.y,a.z+b.z);} static inline V operator-(V a,V b){return V(a.x-b.x,a.y-b.y,a.z-b.z);} static inline V operator*(V a,float k){return V(a.x*k,a.y*k,a.z*k);} static inline V operator*(V a,V b){return V(a.x*b.x,a.y*b.y,a.z*b.z);}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} static inline float len(V a){return sqrtf(dot(a,a));} static inline V nrm(V a){return a*(1.f/(len(a)+1e-9f));} static inline V cross(V a,V b){return V(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline float cl(float x,float a=0,float b=1){return x<a?a:x>b?b:x;} static inline float mixf(float a,float b,float t){return a+(b-a)*t;} static inline V mix(V a,V b,float t){return a+(b-a)*t;} static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a));return x*x*(3-2*x);}
static inline V rY(V p,float a){float c=cosf(a),s=sinf(a);return V(c*p.x-s*p.z,p.y,s*p.x+c*p.z);} static inline V rX(V p,float a){float c=cosf(a),s=sinf(a);return V(p.x,c*p.y+s*p.z,-s*p.y+c*p.z);} static inline V rZ(V p,float a){float c=cosf(a),s=sinf(a);return V(c*p.x+s*p.y,-s*p.x+c*p.y,p.z);}
static inline float smin(float a,float b,float k){ if(k<=0) return min(a,b); float h=max(k-fabsf(a-b),0.f)/k; return min(a,b)-h*h*k*.25f; } static inline float smax(float a,float b,float k){return -smin(-a,-b,k);}
static inline float ell(V p,V c,V r){V q=p-c; V a(q.x/r.x,q.y/r.y,q.z/r.z),b(q.x/(r.x*r.x),q.y/(r.y*r.y),q.z/(r.z*r.z)); float k=len(a),m=len(b); return m<1e-6f?-min(r.x,min(r.y,r.z)):k*(k-1)/m;}
static inline float ball(V p,V c,float r){return len(p-c)-r;}
static inline float cone(V p,V a,V b,float ra,float rb){V ba=b-a; float t=cl(dot(p-a,ba)/dot(ba,ba)); return len(p-a-ba*t)-mixf(ra,rb,t);}
static inline float box(V p,V c,V h,float r){V q=p-c; V d(fabsf(q.x)-h.x+r,fabsf(q.y)-h.y+r,fabsf(q.z)-h.z+r); return len(V(max(d.x,0.f),max(d.y,0.f),max(d.z,0.f)))+min(max(d.x,max(d.y,d.z)),0.f)-r;}
static inline float torus(V p,V c,V ax,float R,float r){V v=p-c; float h=dot(v,ax); float l=len(v-ax*h)-R; return sqrtf(l*l+h*h)-r;}
// a curved strand (quadratic). t: how far along
static inline float bez(V p,V a,V b,V c,float ra,float rb,float*to=0,int n=8){ float bd=1e9,bt=0; V q=a; for(int i=1;i<=n;i++){float t=(float)i/n; V r=a*((1-t)*(1-t))+b*(2*t*(1-t))+c*(t*t); V ba=r-q; float h=cl(dot(p-q,ba)/(dot(ba,ba)+1e-9f)); float tt=(i-1+h)/n; float d=len(p-q-ba*h)-mixf(ra,rb,tt); if(d<bd){bd=d;bt=tt;} q=r;} if(to)*to=bt; return bd; }
static inline V mirx(V p){return V(fabsf(p.x),p.y,p.z);}
static inline float h1(float n){float s=sinf(n)*43758.5453f; return s-floorf(s);}
static inline float vn(V p){V i(floorf(p.x),floorf(p.y),floorf(p.z)),f=p-i; f=V(f.x*f.x*(3-2*f.x),f.y*f.y*(3-2*f.y),f.z*f.z*(3-2*f.z)); auto H=[&](float a,float b,float c){return h1((i.x+a)*127.1f+(i.y+b)*311.7f+(i.z+c)*74.7f);}; return mixf(mixf(mixf(H(0,0,0),H(1,0,0),f.x),mixf(H(0,1,0),H(1,1,0),f.x),f.y),mixf(mixf(H(0,0,1),H(1,0,1),f.x),mixf(H(0,1,1),H(1,1,1),f.x),f.y),f.z);}
static inline float fbm(V p){return vn(p)*.55f+vn(p*2.1f+V(3,1,7))*.3f+vn(p*4.3f+V(9,2,1))*.15f;}
// cells of a hexagon grid: x,y in, distance to the edge out (0 at the edge)
static inline float hexd(float x,float y,float*id=0){ const float sx=1,sy=1.7320508f; auto M=[&](float a,float s){return a-s*floorf(a/s);}; float ax=M(x,sx)-sx/2,ay=M(y,sy)-sy/2,bx=M(x-sx/2,sx)-sx/2,by=M(y-sy/2,sy)-sy/2; bool A=ax*ax+ay*ay<bx*bx+by*by; float gx=A?ax:bx,gy=A?ay:by; if(id)*id=h1((x-gx)*17.3f+(y-gy)*91.7f); gx=fabsf(gx);gy=fabsf(gy); return .5f-max(gx,gx*.5f+gy*.8660254f); }
enum{SKIN,SKIN2,EYE,LID,LIP,TOOTH,MOUTH,HAIR,BROW,SUIT,SHIRT,RED,CAPE,GOLD,METAL,DARK,GLOW,HORN,FUR,GEM,NM};
struct Acc{ float d[NM]; Acc(){for(int i=0;i<NM;i++)d[i]=1e9;} void add(int m,float v,float k=0){d[m]=smin(d[m],v,k);} void cut(int m,float v,float k=.05f){d[m]=smax(d[m],-v,k);} };
struct Look{ V skin,skin2,blush,lip,hair,iris,suit,shirt,red,cape,gold,horn,fur,glow,rim,key2; int slit; float gloss; };
struct Ch{ const char*name; Look L; void(*map)(Acc&,V); V (*paint)(int m,V p,V c); V look; float zoom; float oy; };
