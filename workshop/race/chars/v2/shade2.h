static const Ch*C; 
static V gaze(0,0,1);
static inline float mapd(V p,int*m=0){Acc a; C->map(a,p); float b=1e9; int k=0; for(int i=0;i<NM;i++) if(a.d[i]<b){b=a.d[i];k=i;} if(m)*m=k; return b;}
static V env(V d){ // a studio: a big soft window, a red and a blue strip, a dark floor
  V c=mix(V(.05f,.04f,.08f),V(.30f,.30f,.42f),ss(-.3f,.9f,d.y)); auto sb=[&](V n,float w,float s){return ss(w,w+s,dot(d,nrm(n)));}; c=c+V(1.9f,1.8f,1.65f)*sb(V(-.6f,.65f,.6f),.88f,.03f)+C->L.rim*(1.6f*sb(V(.95f,.25f,-.1f),.84f,.08f))+C->L.key2*(1.f*sb(V(-.95f,-.1f,.1f),.88f,.06f))+V(.5f,.5f,.55f)*sb(V(.25f,.1f,1),.985f,.006f); return c; }
struct Px{V c; float a,z; V n; int m;};
static V (*irisFn)(V)=0; static inline V IRIS(V p){return irisFn?irisFn(p):C->L.iris;}
static float SPECK=1;
static Px shade(V ro,V rd,float tmin,float tmax){
  float t=tmin; int m=0; bool hit=false; float mind=1e9; for(int i=0;i<220&&t<tmax;i++){float d=mapd(ro+rd*t); if(d<.0009f*t*.16f+.0004f){hit=true;break;} t+=d*.7f; }
  Px o; o.a=0;o.z=1e3;o.m=-1; if(!hit) return o; V p=ro+rd*t; mapd(p,&m); V eyeC=EC; float eyeR=ER;
  const float e=.0016f; V n=nrm(V(mapd(p+V(e,0,0))-mapd(p-V(e,0,0)),mapd(p+V(0,e,0))-mapd(p-V(0,e,0)),mapd(p+V(0,0,e))-mapd(p-V(0,0,e))));
  const Look&L=C->L; V col; float rough=.55f,metal=0,spec=.35f,sss=0,em=0,coat=0; 
  switch(m){case SKIN:col=L.skin;sss=1;rough=.45f;spec=.3f+L.gloss*.4f;coat=L.gloss;break;case SKIN2:col=L.skin2;sss=.6f;rough=.4f;coat=L.gloss;break;case LID:col=L.skin2;sss=.8f;rough=.35f;spec=.5f;break;case LIP:col=L.lip;sss=.6f;rough=.25f;spec=.7f;break;case TOOTH:col=V(.95f,.93f,.86f);rough=.18f;spec=.8f;coat=.4f;break;case MOUTH:col=V(.13f,.015f,.03f);rough=.4f;break;
   case HAIR:col=L.hair;rough=.46f;spec=.30f;break;case BROW:col=L.hair*.6f;rough=.6f;break;case SUIT:col=L.suit;rough=.75f;spec=.2f;break;case SHIRT:col=L.shirt;rough=.8f;break;case RED:col=L.red;rough=.4f;spec=.6f;break;case CAPE:col=L.cape;rough=.6f;spec=.35f;break;case GOLD:col=L.gold;metal=1;rough=.25f;break;case METAL:col=V(.42f,.46f,.54f);metal=1;rough=.24f;break;case DARK:col=V(.035f,.035f,.05f);rough=.3f;spec=.5f;coat=.3f;break;case GLOW:col=L.glow;em=2.2f;break;case HORN:col=L.horn;rough=.38f;spec=.5f;break;case FUR:col=L.fur;rough=.9f;sss=.6f;break;case GEM:col=L.glow*.55f;coat=1;em=.35f;break;case EYE:col=V(.96f,.93f,.9f);coat=1;rough=.12f;break;}
  if(C->paint){col=C->paint(m,p,col);}
  if(m==EYE){ V q=nrm(p-eyeC); float c=dot(q,gaze),a=acosf(cl(c,-1,1)); V ux=nrm(cross(V(0,1,0),gaze)),uy=cross(gaze,ux); float x=dot(q,ux),y=dot(q,uy),an=atan2f(y,x); float ir=.62f; 
    float veins=ss(.55f,.8f,fbm(V(an*4,a*3,2)))*ss(.7f,1.3f,a); col=mix(col,V(.85f,.35f,.3f),veins*.5f); col=col*mixf(1,.72f,ss(.9f,1.5f,a));
    float f=.5f+.5f*sinf(an*38+3*sinf(an*7)); V I=mix(IRIS(p)*.35f,IRIS(p)*1.25f,cl(1.15f-a/ir)*(.65f+.35f*f)); I=mix(I,IRIS(p)*V(1.5f,1.35f,1.1f),ss(-.1f,-.5f,y/ir)*.55f); float ring=ss(ir,ir-.05f,a); I=I*mixf(.25f,1,ss(ir,ir-.13f,a)); col=mix(col,I,ring); em=ring*.35f;
    float pu=L.slit?sqrtf(x*x*22+y*y*1.6f):a; float pr=L.slit?.62f:.26f; col=mix(col,V(.01f,.005f,.01f),ss(pr+.03f,pr-.03f,pu)*ring); if(pu<pr)em=0;
    V g=nrm(gaze+V(-.33f,.36f,0)); float hl=ss(.972f,.98f,dot(q,g)); V g2=nrm(gaze+V(.28f,-.3f,0)); hl=max(hl,.55f*ss(.986f,.992f,dot(q,g2))); if(hl>0){col=mix(col,V(1,1,1),hl);em=mixf(em,1.1f,hl);} }
  // light
  V v=rd*-1; V kl=nrm(V(-.55f,.72f,.75f)),rl=nrm(V(.8f,.35f,-.62f)),fl=nrm(V(.75f,.05f,.7f)),bl=nrm(V(-.9f,-.05f,-.35f));
  float ao=0,w=.5f; for(int i=1;i<=5;i++){float h=.05f*i*i*.55f+.02f; ao+=(h-mapd(p+n*h))*w; w*=.62f;} ao=cl(1-1.9f*ao,.08f,1);
  float sh=1; {float tt=.03f; for(int i=0;i<34&&tt<4;i++){float d=mapd(p+n*.012f+kl*tt); sh=min(sh,.5f+.5f*d/(.075f*tt+.01f)); if(sh<0)break; tt+=cl(d,.025f,.22f);} sh=max(sh,0.f); sh=sh*sh*(3-2*sh);}
  float nk=dot(n,kl); float wrap=mixf(0,.35f,sss); float dk=cl((nk+wrap)/(1+wrap)); dk=mixf(dk,ss(0,.55f,dk),.45f)*mixf(sh,1,.06f); // slightly graphic
  V kcol(1.85f,1.74f,1.6f); V dif=kcol*dk; if(sss>0){float tr=ss(0,.3f,dk)*ss(.75f,.3f,dk); dif=dif+V(.55f,.12f,.10f)*(tr*sss);} 
  dif=dif+V(.40f,.42f,.62f)*(.55f+.45f*n.y)*ao+V(.42f,.26f,.30f)*(.5f-.5f*n.y)*ao*.8f+V(.62f,.55f,.7f)*(cl(dot(n,fl))*.42f*ao);
  float fr=powf(1-cl(dot(n,v)),3.f); V rim=L.rim*(cl(dot(n,rl)*1.2f+.15f)*ss(.35f,.95f,1-cl(dot(n,v)))*2.6f*(.4f+.6f*ao))+L.key2*(cl(dot(n,bl)+.1f)*ss(.4f,1.f,1-cl(dot(n,v)))*1.7f*ao);
  auto gg=[&](V l,float r){V h=nrm(l+v); float nh=cl(dot(n,h)),a2=r*r*r*r,d=nh*nh*(a2-1)+1; return min(a2/(3.14f*d*d),14.f)*cl(dot(n,l))*.25f;};
  V R=rd-n*(2*dot(rd,n)); V ev=env(R); V c;
  if(metal>0) c=col*(ev*(1.0f*ao+.1f)+dif*.28f)+kcol*col*(gg(kl,rough)*sh*.9f); else { c=col*dif*.78f+kcol*(spec*gg(kl,rough)*sh)+ev*((coat*.35f+spec*.05f)*(.06f+.94f*powf(1-cl(dot(n,v)),4.f))*ao*1.6f); if(coat>0) c=c+kcol*(coat*gg(kl,.16f)*sh*.5f); }
  c=c+rim*(V(.25f,.25f,.25f)+col*.75f)+col*em; o.c=c; o.a=1;o.z=t;o.n=n;o.m=m; return o; }
static V tone(V c){auto f=[](float x){x*=.86f; x=(x*(2.51f*x+.03f))/(x*(2.43f*x+.59f)+.14f); return powf(cl(x),1/2.2f);}; V r(f(c.x),f(c.y),f(c.z)); float g=r.x*.3f+r.y*.59f+r.z*.11f; return V(cl(g+(r.x-g)*1.14f),cl(g+(r.y-g)*1.14f),cl(g+(r.z-g)*1.14f)); }
static void render(const Ch&ch,int W,int H,int SS,const char*out){ C=&ch; gaze=nrm(ch.look); int w=W*SS,h=H*SS; vector<Px> B(w*h); V ro(0,ch.oy,17); float sc=6.15f/ch.zoom/17; atomic<int> row(0); auto job=[&]{int y; while((y=row++)<h) for(int x=0;x<w;x++){V rd=nrm(V((x+.5f-w*.5f)/h*sc,(h*.5f-y-.5f)/h*sc,-1)); B[y*w+x]=shade(ro,rd,12.2f,20.5f);} }; vector<thread> T; for(int i=0;i<4;i++)T.emplace_back(job); for(auto&t:T)t.join();
  // an ink line where the shape or the depth jumps
  int R=max(1,(int)roundf(h/1500.f*1.9f)); vector<float> ink(w*h,0); for(int y=0;y<h;y++)for(int x=0;x<w;x++){Px&p=B[y*w+x]; float e=0; for(int k=0;k<8;k++){int X=x+(int)roundf(R*cosf(k*.785f)),Y=y+(int)roundf(R*sinf(k*.785f)); if(X<0||Y<0||X>=w||Y>=h)continue; Px&q=B[Y*w+X]; if(p.a!=q.a){if(!p.a||1)e=max(e,1.f);} else if(p.a&&q.z-p.z<-.16f)e=max(e,.9f); else if(p.a&&p.m!=q.m&&(p.m==LIP||p.m==EYE||p.m==LID||q.m==EYE)==0)e=max(e,.28f);} ink[y*w+x]=e;}
  FILE*f=fopen(out,"wb"); fprintf(f,"P7\nWIDTH %d\nHEIGHT %d\nDEPTH 4\nMAXVAL 255\nTUPLTYPE RGB_ALPHA\nENDHDR\n",W,H); vector<unsigned char> O(W*H*4); for(int y=0;y<H;y++)for(int x=0;x<W;x++){V s;float a=0; for(int j=0;j<SS;j++)for(int i=0;i<SS;i++){int k=(y*SS+j)*w+x*SS+i; Px&p=B[k]; float e=ink[k]; V c=p.a?tone(p.c):V(0,0,0); float A=max(p.a,e); c=mix(c,V(.05f,.02f,.06f),e*.85f); s=s+c*A; a+=A;} V c=a>0?s*(1/a):V(); unsigned char*q=&O[(y*W+x)*4]; q[0]=c.x*255+.5f;q[1]=c.y*255+.5f;q[2]=c.z*255+.5f;q[3]=a/(SS*SS)*255+.5f;} fwrite(O.data(),1,O.size(),f); fclose(f); }
