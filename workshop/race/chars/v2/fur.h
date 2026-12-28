// Real strands: hairs grow from the visible surface, bend with gravity, gather in locks and are lit one by one
struct Hair{ float len,wid,dens,lift,grav,clump; V dir,col,tip; };           // what grows at a point; dens 0: nothing
typedef bool(*FurFn)(V p,V n,int m,Hair&o);
static float toneL(V c){return c.x*.3f+c.y*.59f+c.z*.11f;}
static void furPass(vector<Px>&B,int w,int h,V ro,float sc,FurFn F,V(*albedo)(int,V)){
  struct St{int i;float z;}; vector<St> S; float px=h/sc/17; V kl=nrm(V(-.55f,.72f,.75f)),rl=nrm(V(.8f,.35f,-.62f)),bl=nrm(V(-.9f,-.05f,-.35f));
  vector<float> Z(w*h); for(int i=0;i<w*h;i++)Z[i]=B[i].z; vector<Px> B0=B;
  for(int i=0;i<w*h;i++){ if(!B[i].a) continue; int m=B[i].m; if(m!=HAIR&&m!=FUR&&m!=SKIN&&m!=BROW)continue; S.push_back({i,B[i].z}); }
  sort(S.begin(),S.end(),[](const St&a,const St&b){return a.z>b.z||(a.z==b.z&&a.i<b.i);});
  // far strands first, in thin layers of depth, and a mixed order inside a layer
  auto rnd=[](uint32_t&s){s^=s<<13;s^=s>>17;s^=s<<5;return (s&0xffffff)/16777216.f;};
  for(auto&st:S){ uint32_t s=st.i*2654435761u+12345u; for(int k=0;k<3;k++)rnd(s); int x=st.i%w,y=st.i/w; V rd=nrm(V((x+.5f-w*.5f)/h*sc,(h*.5f-y-.5f)/h*sc,-1)); V p=ro+rd*st.z,n=B0[st.i].n; Hair H; H.dens=0; if(!F(p,n,B0[st.i].m,H)||H.dens<=0) continue; if(rnd(s)>H.dens/(H.len*H.wid*px*px)) continue;
    V alb=albedo(B0[st.i].m,p); float lit=cl(toneL(B0[st.i].c)/max(.0008f,toneL(alb)),.05f,3.2f);
    // the lock it belongs to
    float cs=H.clump; V g=p*(1/cs); V c0(floorf(g.x)+.5f,floorf(g.y)+.5f,floorf(g.z)+.5f); float hh=h1(c0.x*17.1f+c0.y*91.3f+c0.z*37.7f); V cr=(c0+V(h1(hh*91)-.5f,h1(hh*57)-.5f,h1(hh*23)-.5f)*.6f)*cs; V cd=nrm(V(h1(hh*311)-.5f,h1(hh*177)-.5f,h1(hh*719)-.5f));
    V d=H.dir-n*dot(H.dir,n); d=nrm(nrm(d)+n*H.lift+cd*.28f+V(rnd(s)-.5f,rnd(s)-.5f,rnd(s)-.5f)*.22f); float L=H.len*(.55f+.6f*rnd(s))*(.75f+.5f*hh); int N=max(6,(int)(L*px/2.2f)); N=min(N,140); float step=L/N; V q=p; V pull=(cr-p); pull=pull-n*dot(pull,n)*.8f; float br=.68f+.62f*rnd(s),warm=rnd(s); float wave=6+5*hh,ph=hh*20;
    for(int i=0;i<=N;i++){ float t=(float)i/N; d=nrm(d+V(0,-1,0)*(H.grav*step*3.f)+V(cosf(ph+t*wave),0,sinf(ph+t*wave))*(.17f*step/max(H.len,.05f)*3)); V q2=q+d*step+pull*(1.1f*t*step/L); V T=nrm(q2-q); q=q2;
      V r=q-ro; float sx=r.x/-r.z/sc*h+w*.5f,sy=h*.5f-r.y/-r.z/sc*h; float z=len(r); float wd=H.wid*px*.5f*(t<.6f?1:1-.85f*(t-.6f)/.4f); wd=max(wd,.42f);
      float tl=dot(T,kl); V hv=nrm(kl+nrm(r)*-1); float th=dot(T,hv); float dif=sqrtf(max(0.f,1-tl*tl)),sp=powf(sqrtf(max(0.f,1-th*th)),46.f); float tr=dot(T,rl); float edge=1-cl(dot(n,V(0,0,1)));
      V c=mix(H.col,H.tip,t*t*.9f+.1f*warm)*(br*lit*(.38f+.95f*t)*(.55f+.55f*dif)); c=c+(H.tip+V(.05f,.05f,.05f))*(sp*lit*.55f*br*ss(.1f,.5f,t)); c=c+C->L.rim*(powf(edge,2.2f)*sqrtf(max(0.f,1-tr*tr))*cl(dot(n,rl)*1.3f+.3f)*.55f*t)+C->L.key2*(powf(edge,2.2f)*cl(dot(n,bl)*1.3f+.3f)*.35f*t);
      int x0=(int)floorf(sx-wd-1),x1=(int)ceilf(sx+wd+1),y0=(int)floorf(sy-wd-1),y1=(int)ceilf(sy+wd+1); for(int Y=max(0,y0);Y<=min(h-1,y1);Y++)for(int X=max(0,x0);X<=min(w-1,x1);X++){ float dd=sqrtf((X+.5f-sx)*(X+.5f-sx)+(Y+.5f-sy)*(Y+.5f-sy)); float a=cl(wd+.5f-dd); if(a<=0)continue; a*=.62f; int k=Y*w+X; if(z>Z[k]+.05f) continue; Px&P=B[k]; if(P.a<=0){P.c=c;P.a=a;P.z=z;P.m=HAIR;} else { P.c=mix(P.c,c,a); P.a=P.a+(1-P.a)*a; } }
    } } }
