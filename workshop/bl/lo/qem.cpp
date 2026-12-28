// fewer triangles, borders between colours stay clean:  qem in.bin out.bin N
#include <cstdio>
#include <vector>
#include <queue>
#include <cmath>
#include <algorithm>
#include <set>
#include <map>
using namespace std; typedef double D; struct V3{D x,y,z;}; V3 operator+(V3 a,V3 b){return{a.x+b.x,a.y+b.y,a.z+b.z};} V3 operator-(V3 a,V3 b){return{a.x-b.x,a.y-b.y,a.z-b.z};} V3 operator*(V3 a,D k){return{a.x*k,a.y*k,a.z*k};} D dot(V3 a,V3 b){return a.x*b.x+a.y*b.y+a.z*b.z;} V3 cr(V3 a,V3 b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};} D len(V3 a){return sqrt(dot(a,a));}
struct Q{ D a[10]={0}; void plane(V3 n,D d,D w){ D p[4]={n.x,n.y,n.z,d}; int k=0; for(int i=0;i<4;i++)for(int j=i;j<4;j++)a[k++]+=w*p[i]*p[j]; } void add(const Q&o){for(int i=0;i<10;i++)a[i]+=o.a[i];} D err(V3 v)const{ return a[0]*v.x*v.x+2*a[1]*v.x*v.y+2*a[2]*v.x*v.z+2*a[3]*v.x+a[4]*v.y*v.y+2*a[5]*v.y*v.z+2*a[6]*v.y+a[7]*v.z*v.z+2*a[8]*v.z+a[9]; }
 bool best(V3&v)const{ D A=a[0],B=a[1],C=a[2],E=a[4],F=a[5],I=a[7],d=-a[3],e=-a[6],f=-a[8]; D det=A*(E*I-F*F)-B*(B*I-F*C)+C*(B*F-E*C); D sc=A+E+I; if(fabs(det)<1e-4*sc*sc*sc) return false; v.x=(d*(E*I-F*F)-B*(e*I-F*f)+C*(e*F-E*f))/det; v.y=(A*(e*I-F*f)-d*(B*I-F*C)+C*(B*f-e*C))/det; v.z=(A*(E*f-e*F)-B*(B*f-e*C)+d*(B*F-E*C))/det; return true; } };
struct Ed{D c;int a,b,sa,sb;V3 p;bool operator<(const Ed&o)const{return c>o.c;}};
int main(int argc,char**argv){ FILE*f=fopen(argv[1],"rb"); int nv,nf; if(fread(&nv,4,1,f)!=1||fread(&nf,4,1,f)!=1)return 1; vector<float>fv(nv*3),w(nv); vector<int>T(nf*3),L(nf); size_t r=fread(fv.data(),4,nv*3,f); r+=fread(T.data(),4,nf*3,f); r+=fread(L.data(),4,nf,f); r+=fread(w.data(),4,nv,f); fclose(f); int N=atoi(argv[3]); D el=argc>4?atof(argv[4]):2e-4;
 vector<V3>P(nv); for(int i=0;i<nv;i++)P[i]={fv[i*3],fv[i*3+1],fv[i*3+2]}; vector<Q>q(nv); vector<vector<int>>vf(nv); vector<char>dead(nf,0); vector<int>st(nv,0); vector<char>bd(nv,0);
 map<pair<int,int>,vector<int>>E; auto fn=[&](int t){return cr(P[T[t*3+1]]-P[T[t*3]],P[T[t*3+2]]-P[T[t*3]]);};
 for(int t=0;t<nf;t++){ V3 n=fn(t); D a=len(n); if(a<1e-14){} V3 m=a>1e-14?n*(1/a):V3{0,0,0}; for(int k=0;k<3;k++){int v=T[t*3+k]; vf[v].push_back(t); q[v].plane(m,-dot(m,P[v]),a*.5); int u=T[t*3+(k+1)%3]; E[{min(u,v),max(u,v)}].push_back(t);} }
 for(auto&e:E){ auto&t=e.second; bool open=t.size()==1,mix=t.size()==2&&L[t[0]]!=L[t[1]]; if(open||mix||t.size()>2){ int a=e.first.first,b=e.first.second; V3 d=P[b]-P[a]; D l=len(d); if(l<1e-9)continue; for(int k:t){ V3 n=fn(k); V3 s=cr(d,n); D m=len(s); if(m<1e-12)continue; s=s*(1/m); D W=l*l*(open?4.:2.5); q[a].plane(s,-dot(s,P[a]),W); q[b].plane(s,-dot(s,P[a]),W); } bd[a]=max<int>(bd[a],open?2:1); bd[b]=max<int>(bd[b],open?2:1);} }
 priority_queue<Ed>H; auto push=[&](int a,int b){ Q s=q[a]; s.add(q[b]); D l=len(P[a]-P[b]); V3 c[4]={P[a],P[b],(P[a]+P[b])*.5,{0,0,0}}; int n=3; if(s.best(c[3])&&len(c[3]-c[2])<1.2*l)n=4; if(bd[a]!=bd[b]){ c[0]=bd[a]>bd[b]?P[a]:P[b]; n=1; } D be=1e30; V3 p=c[0]; for(int i=0;i<n;i++){ D e=max(0.,s.err(c[i])); if(e<be-1e-15)be=e,p=c[i]; } D W=(w[a]+w[b])*.5; H.push({(be+el*l*l*l)*W,a,b,st[a],st[b],p}); };
 for(auto&e:E)push(e.first.first,e.first.second); int live=nf; vector<char>gone(nv,0);
 while(live>N&&!H.empty()){ Ed e=H.top(); H.pop(); int a=e.a,b=e.b; if(gone[a]||gone[b]||st[a]!=e.sa||st[b]!=e.sb)continue; // link test
  set<int>na,nb; int sh=0; for(int t:vf[a])if(!dead[t])for(int k=0;k<3;k++)na.insert(T[t*3+k]); for(int t:vf[b])if(!dead[t]){bool h=false;for(int k=0;k<3;k++){nb.insert(T[t*3+k]);h|=T[t*3+k]==a;} sh+=h;} int com=0; for(int v:na)if(v!=a&&v!=b&&nb.count(v))com++; if(com!=sh||sh==0)continue;
  bool bad=false; for(int s=0;s<2&&!bad;s++){ int v=s?b:a,o=s?a:b; for(int t:vf[v]){ if(dead[t])continue; int*i=&T[t*3]; if(i[0]==o||i[1]==o||i[2]==o)continue; V3 n0=fn(t); V3 c[3]; for(int k=0;k<3;k++)c[k]=i[k]==v?e.p:P[i[k]]; V3 n1=cr(c[1]-c[0],c[2]-c[0]); D l0=len(n0),l1=len(n1); D m=max(len(c[1]-c[0]),max(len(c[2]-c[1]),len(c[0]-c[2]))); if(l1<.06*m*m||dot(n0,n1)<.25*l0*l1){bad=true;break;} } } if(bad)continue;
  P[a]=e.p; q[a].add(q[b]); w[a]=max(w[a],w[b]); bd[a]=max(bd[a],bd[b]); gone[b]=1; st[a]++; for(int t:vf[b]){ if(dead[t])continue; int*i=&T[t*3]; bool h=i[0]==a||i[1]==a||i[2]==a; if(h){dead[t]=1;live--;} else{ for(int k=0;k<3;k++)if(i[k]==b)i[k]=a; vf[a].push_back(t);} } vf[b].clear(); vector<int>k2; for(int t:vf[a])if(!dead[t])k2.push_back(t); vf[a]=k2; set<int>nn; for(int t:vf[a])for(int k=0;k<3;k++)if(T[t*3+k]!=a)nn.insert(T[t*3+k]); for(int v:nn)push(a,v); }
 vector<int>id(nv,-1),oF,oL; vector<float>oV; int c=0; for(int t=0;t<nf;t++)if(!dead[t]){ for(int k=0;k<3;k++){int v=T[t*3+k]; if(id[v]<0){id[v]=c++; oV.push_back(P[v].x);oV.push_back(P[v].y);oV.push_back(P[v].z);} oF.push_back(id[v]);} oL.push_back(L[t]); }
 f=fopen(argv[2],"wb"); int m=oL.size(); fwrite(&c,4,1,f); fwrite(&m,4,1,f); fwrite(oV.data(),4,c*3,f); fwrite(oF.data(),4,m*3,f); fwrite(oL.data(),4,m,f); fclose(f); }
