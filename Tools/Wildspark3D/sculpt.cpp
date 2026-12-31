// Wildspark sculptor: original organic meshes from blended distance fields -> GLB.
// Units are Unreal cm, X forward, Z up. Vertex color A = 1-glow.
// UV0=(rough,blink) UV1=pivot(x,z)/100 UV2=(walk swing rad, sway) UV3=(breath,sway phase)
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef float F;
struct V{F x=0,y=0,z=0;};
V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};} V operator-(V a,V b){return{a.x-b.x,a.y-b.y,a.z-b.z};}
V operator*(V a,F s){return{a.x*s,a.y*s,a.z*s};} V operator*(V a,V b){return{a.x*b.x,a.y*b.y,a.z*b.z};}
F dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} F len(V a){return sqrtf(dot(a,a));} V nrm(V a){return a*(1/max(1e-6f,len(a)));}
V crs(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
F cl(F t,F a=0,F b=1){return min(b,max(a,t));} F ss(F a,F b,F t){t=cl((t-a)/(b-a));return t*t*(3-2*t);} F mx(F a,F b,F t){return a+(b-a)*t;} V mx(V a,V b,F t){return a+(b-a)*t;}
F hsh(int x,int y,int z){unsigned h=x*374761393u+y*668265263u+z*2147483647u*3u+z*1274126177u;h=(h^(h>>13))*1274126177u;return ((h^(h>>16))&0xffffff)/16777215.f;}
F ns(V p){int x=floorf(p.x),y=floorf(p.y),z=floorf(p.z);F u=p.x-x,v=p.y-y,w=p.z-z;u=u*u*(3-2*u);v=v*v*(3-2*v);w=w*w*(3-2*w);
 auto L=[&](int k){return mx(mx(hsh(x,y,z+k),hsh(x+1,y,z+k),u),mx(hsh(x,y+1,z+k),hsh(x+1,y+1,z+k),u),v);};return mx(L(0),L(1),w);}
F fbm(V p,int o=3){F s=0,a=.5,t=0;while(o--){s+=a*ns(p);t+=a;p=p*2.03f+V{7.1,3.3,5.7};a*=.5;}return s/t;}
F cells(V p,F*edge=0){int X=floorf(p.x),Y=floorf(p.y),Z=floorf(p.z);F a=9,b=9;for(int i=-1;i<2;i++)for(int j=-1;j<2;j++)for(int k=-1;k<2;k++){int x=X+i,y=Y+j,z=Z+k;V q{x+hsh(x,y,z),y+hsh(x+91,y,z),z+hsh(x,y+57,z)};F d=len(q-p);if(d<a){b=a;a=d;}else b=min(b,d);}if(edge)*edge=b-a;return a;}
struct S{F d=1e9;V c;F glow=0,rough=.7,px=0,pz=0,walk=0,sway=0,breath=0,ph=0,blink=0,fur=0;};
S lerpS(const S&a,const S&b,F t){S r=a;F*x=(F*)&r;const F*y=(const F*)&b;for(size_t i=1;i<sizeof(S)/sizeof(F);i++)x[i]=mx(x[i],y[i],t);return r;}
S U(S a,S b,F k=0,F sharp=1){if(k<=0)return a.d<b.d?a:b;F h=cl(.5f+.5f*(a.d-b.d)/k);F t=cl((h-.5f)*sharp+.5f);S r=lerpS(a,b,t);r.d=mx(a.d,b.d,h)-k*h*(1-h);return r;}
S cut(S a,F d,F k,V c,F amt=1){F h=cl(.5f-.5f*(a.d+d)/k);S r=a;r.d=mx(a.d,-d,h)+k*h*(1-h);r.c=mx(a.c,c,cl(h*2-.2f)*amt);return r;}
F ell(V p,V c,V r){p=p-c;V q{p.x/r.x,p.y/r.y,p.z/r.z};F k0=len(q);V g{q.x/r.x,q.y/r.y,q.z/r.z};F k1=len(g);return k1<1e-6?-min(r.x,min(r.y,r.z)):k0*(k0-1)/k1;}
F cap(V p,V a,V b,F ra,F rb){V pa=p-a,ba=b-a;F h=cl(dot(pa,ba)/dot(ba,ba));return len(pa-ba*h)-mx(ra,rb,h);}
F tor(V p,V c,F R,F r,F sx=1){p=p-c;F q=hypotf(p.x*sx,p.y)-R;return hypotf(q,p.z)-r;}
F box(V p,V c,V h,F r){p=p-c;V q{fabsf(p.x)-h.x+r,fabsf(p.y)-h.y+r,fabsf(p.z)-h.z+r};V m{max(q.x,0.f),max(q.y,0.f),max(q.z,0.f)};return len(m)+min(max(q.x,max(q.y,q.z)),0.f)-r;}
V rotY(V p,F a){F c=cosf(a),s=sinf(a);return{c*p.x+s*p.z,p.y,-s*p.x+c*p.z};} V rotX(V p,F a){F c=cosf(a),s=sinf(a);return{p.x,c*p.y-s*p.z,s*p.y+c*p.z};} V rotZ(V p,F a){F c=cosf(a),s=sinf(a);return{c*p.x-s*p.y,s*p.x+c*p.y,p.z};}
V fy(V p){p.y=fabsf(p.y);return p;}
S M(F d,V c,F rough=.7,F fur=0){S s;s.d=d;s.c=c;s.rough=rough;s.fur=fur;return s;}
// Layered tufts running along flow direction
F furH(V p,V flow,F L){flow=nrm(flow);p=p+V{ns(p*.05f)-.5f,ns(p*.05f+V{9,1,4})-.5f,0}*5;F t=dot(p,flow);V q=p-flow*t;F st=ns(q*(6.5f/L)+flow*(t*.55f/L)),fine=ns(q*(14.f/L)+flow*(t*.9f/L));F k=ns(q*(2.4f/L)+V{3,8,2});F u=t/L*.9f+k*3.2f;u=u-floorf(u);return .42f*st+.28f*fine+.55f*(1-u)*(1-u)*(.4f+st);}
struct Eye{V c,r;V gaze;V iris;F ir,pr;};
S eye(V p,const Eye&e){S s=M(ell(p,e.c,e.r),{.93,.93,.96},.08);V q=p-e.c;V n=nrm({q.x/e.r.x,q.y/e.r.y,q.z/e.r.z});V g=nrm(e.gaze);F a=acosf(cl(dot(n,g),-1,1));V up=nrm(V{0,0,1}-g*g.z),ri=crs(g,up);F uy=dot(n,up),ux=dot(n,ri);
 F i=1-ss(e.ir*.94f,e.ir*1.02f,a);F rad=a/e.ir;F fib=ns({atan2f(ux,uy)*7+20,rad*1.5f,3});V ic=mx(e.iris*.32f,e.iris*1.5f,cl(.5f-uy/e.ir*.62f+.25f*(fib-.5f)));ic=mx(ic,e.iris*.12f,ss(.8f,.95f,rad));s.c=mx(s.c,ic,i);
 s.c=mx(s.c,{.004,.004,.012},1-ss(e.pr*.9f,e.pr*1.08f,a));s.c=s.c*mx(.45f,1,ss(.75f,.2f,uy));
 F h1=hypotf(ux+e.ir*.38f,uy-e.ir*.42f),h2=hypotf(ux-e.ir*.4f,uy+e.ir*.45f);F hl=max(1-ss(e.ir*.25f,e.ir*.31f,h1),1-ss(e.ir*.11f,e.ir*.16f,h2));if(dot(n,g)>0){s.c=mx(s.c,{1,1,1},hl);s.glow=hl*.55f+i*.05f;}s.blink=1;return s;}
// Lid shell around an eye, covering everything above the tilted plane
F lid(V p,const Eye&e,F grow,F open,F tilt=0){V q=p-e.c;F d=ell(p,e.c,e.r*grow);F pl=(open*e.r.z+tilt*q.y*(e.c.y>0?1:-1))-q.z;return max(d,pl);}
F lowlid(V p,const Eye&e,F grow,F open){V q=p-e.c;return max(ell(p,e.c,e.r*grow),q.z+open*e.r.z);}

typedef function<S(V)> Fn; struct Model{string name;V lo,hi;F vox;Fn f;V flow{-.35f,0,-1};F furAmp=1.5,furL=9;function<void(S&,V,V)> paint;F aoMin=.30f;};
vector<Model> models;
S limb(S s,F px,F pz,F walk){s.px=px;s.pz=pz;s.walk=walk;return s;}
S swy(S s,F px,F pz,F sw,F ph){s.px=px;s.pz=pz;s.sway=sw;s.ph=ph;return s;}

void creatures(){
 // ---- Drumlo: barrel-chested herd beast with a taut hide drum on its back
 {Model m;m.name="Drumlo";m.lo={-105,-125,-102};m.hi={112,125,100};m.vox=.78;m.furAmp=2.3;m.furL=15;
 m.f=[](V P){V p=fy(P);F sd=P.y>0?1:-1;V fur{.02,.30,.29},cream{.80,.64,.42},horn{.58,.43,.27},rust{.50,.12,.035};
  S s=M(ell(p,{-6,0,-6},{58,52,46}),fur,.85,1);s.breath=1;
  s=U(s,M(ell(p,{26,0,-16},{40,42,38}),fur,.85,1),16);                       // chest
  s=U(s,M(ell(p,{48,0,2},{32,34,31}),fur,.85,.8),12);                        // head
  s=U(s,M(ell(p,{76,0,-9},{19,20,14.5}),cream,.6,.12),9,2);                   // muzzle
  s=U(s,M(ell(p,{70,0,-19},{16,15,9}),cream,.6,.1),5);                       // jaw
  s=U(s,M(ell(p,{91,0,-1},{7,9.5,6}),{.09,.045,.05},.18),3,3);                 // nose pad
  s=cut(s,ell(p,{97,4.4f,-1},{4,2,2.4}),1.4,{.01,.005,.01});
  {F z=-15.5f+.0055f*p.y*p.y*2.2f;s=cut(s,max(hypotf(p.z-z,0.f)-.9f,max(74-p.x,p.y-17)),1.6,{.12,.03,.03});} // mouth line
  s=U(s,M(cap(p,{84,8.5,-17},{85,9,-23},2.1,.5),{.9,.86,.74},.25),.8);           // little tusk
  s=U(s,M(ell(p,{66,21,20},{9,9,4.5}),fur*.8f,.85,.7),7);                       // brow
  {V q=rotX(p-V{44,33,16},.75f);S e=M(ell(q,{0,9,0},{8,15,4.5}),fur*.9f,.85,.6);e=U(e,M(ell(q,{3.4f,9.5,.3},{5,11,3}),{.62,.30,.27},.7),1.5,3);s=U(s,swy(e,.4f*0+44,16,.05,0),4);} // ears
  // Taut drum hide with a laced rim
  s=U(s,M(tor(p,{-12,0,37},37,5.2),horn,.55),4,2.5);{F r=hypotf(p.x+12,p.y);F dd=max(r-36,fabsf(p.z-40+.0016f*r*r)-1.6f);S h=M(dd,mx(V{.86,.72,.5},V{.70,.50,.30},ss(6,34,r)*.7f+.3f*fbm(p*.12f)),.5);s=U(s,h,2,3);
   F a=atan2f(p.y,p.x+12);F k=fmodf(a*14/3.14159f+100.5f,1.f)-.5f;V q{(hypotf(p.x+12,p.y)-41),k*8.3f,p.z-27};s=U(s,M(cap(q,{0,-3,-11},{0,3,9},1.3,1.3),cream*.8f,.7),1.2);}
  // Bony hoop plates round the barrel
  for(F x:{-34.f,-10.f}){V q=p-V{x,0,-8};F R=ell({0,q.y,q.z},{0,0,0},{100,56,48});F prof=hypotf(R*.85f,q.x);S h=M(prof-5.2f-.7f*sinf(atan2f(q.y,q.z)*22),mx(horn,cream,.45),.55);h.breath=1;h.d=max(h.d,p.z-26);s=U(s,h,3.5,2.5);}
  // Drumstick antlers with velvet mallets
  s=U(s,swy(M(cap(p,{34,20,28},{22,44,56},4.4,3),horn,.55),30,28,.04,1.2),4,2);s=U(s,swy(M(cap(p,{22,44,56},{24,70,76},3,2.6),horn,.55),30,28,.05,1.2),2);
  {S k=M(ell(p,{24,75,80},{13,13,12}),rust,.9,1.1);s=U(s,swy(k,30,28,.06,1.2),2.5,3);}
  // Legs
  auto leg=[&](F x,F y,F w,F r){V h{x,y,-26};S l=M(cap(p,h,{x-3,y+2,-62},r,r*.72f),fur*.92f,.85,.9);l=U(l,M(cap(p,{x-3,y+2,-60},{x+2,y+2,-88},r*.7f,r*.78f),fur*.7f,.85,.6),4);
   l=U(l,M(ell(p,{x+5,y+2,-90},{r*1.05f,r*.95f,8}),fur*.55f,.8,.2),4);for(int i=-1;i<2;i++)l=U(l,M(ell(p,{x+5+r*.88f-abs(i)*2.2f,y+2+i*r*.55f,-92},{5.6,4.1,5}),horn*.75f,.35),1.6,3);
   l.d=max(l.d,-97-p.z);return limb(l,x,-26,w*sd);};
  s=U(s,leg(27,25,.42,14.5),7);s=U(s,leg(-34,26,-.42,16),7);
  {S t=M(cap(p,{-60,0,4},{-82,0,16},5,3.4),fur,.85,.8);t=U(t,M(ell(p,{-90,0,22},{12,9,10}),rust,.9,1.2),3,3);s=U(s,swy(t,-58,6,.22,2),6);}
  Eye e{{66,21,8},{10.5,8.6,10.8},{.86,.50,.04},{.95,.48,.05},.80,.40};s=U(s,M(ell(p,e.c,e.r*1.2f),fur*.5f,.8,0),2.5);S b=eye(p,e);s=cut(s,ell(p,e.c+V{2.5,1.5,0},e.r*1.02f),1.5,{.015,.03,.03});s=U(s,b,0);
  s=U(s,M(lid(p,e,1.13,.52,-.25),fur*.45f,.7),1,3);s=U(s,M(lowlid(p,e,1.10,.72),fur*.6f,.7),1,3);return s;};
 m.paint=[](S&s,V p,V n){if(s.fur>.05f){F f=fbm(p*.11f);s.c=s.c*mx(.72f,1.35f,f)*mx(.8f,1.25f,furH(p,{-.35f,0,-1},15));F belly=ss(-24,-46,p.z)*ss(.6f,-.2f,n.z)*s.fur;s.c=mx(s.c,{.66,.58,.42},belly*.75f*(1-ss(.2f,.4f,fabsf(s.walk))));
   F st=ss(.55f,.62f,ns({p.x*.055f,fabsf(p.y)*.02f+3,p.z*.03f}))*ss(-20,10,p.z);s.c=s.c*mx(1,.5f,st);}};models.push_back(m);}
 // ---- Quillop: plump three-eyed spring hopper with a mantle of quills
 {Model m;m.name="Quillop";m.lo={-100,-88,-117};m.hi={78,88,100};m.vox=.72;m.furAmp=1.7;m.furL=12;
 static vector<array<V,2>> Q;{mt19937 g(5);auto r=[&](F a,F b){return a+(b-a)*(g()%10000)/1e4f;};for(int i=0;i<110;i++){F t=(i+.5f)/110;F el=mx(1.45f,-.12f,t);F az=i*2.39996f;V d{cosf(el)*cosf(az),cosf(el)*sinf(az),sinf(el)};if(d.x>.12f+.5f*max(0.f,d.z-.62f))continue;V a=V{-4,0,12}+d*V{40,42,40};V dir=nrm(d+V{-.75,0,.25});Q.push_back({a,a+dir*r(20,44)});}}
 m.f=[](V P){V p=fy(P);V plum{.34,.045,.22},lime{.50,.72,.10},pale{.86,.62,.60};
  S s=M(ell(p,{0,0,10},{46,46,44}),plum,.8,1);s.breath=1;s=U(s,M(ell(p,{8,0,-16},{34,34,30}),plum,.8,.9),14);s=U(s,M(ell(p,{20,0,-10},{31,29,31}),pale,.8,.5),6,2.5);
  s=U(s,M(ell(p,{45,0,-9},{11,15,8}),pale*1.05f,.65,.1),7);s=U(s,M(ell(p,{55,0,-5},{4,5.2,3}),{.20,.03,.08},.2),2,3);
  {F z=-14.f+.03f*p.y*p.y;s=cut(s,max(fabsf(p.z-z)-.8f,max(38-p.x,p.y-10)),1.4,{.18,.02,.05});}
  for(auto&q:Q){F bd=len(P-(q[0]+q[1])*.5f)-34;if(bd>s.d+3)continue;V ax=q[1]-q[0];F t=cl(dot(P-q[0],ax)/dot(ax,ax));S k=M(cap(P,q[0],q[1],3.7,.35),mx(V{.12,.16,.03},mx(lime,V{.95,.95,.55},ss(.7f,1,t)),ss(.05f,.35f,t)),.35);k=swy(k,q[0].x,q[0].z,.03,q[0].x*.05f);s=U(s,k,1.8,3);}
  {V q=rotX(p-V{4,42,2},-.5f);S f=M(ell(q,{-3,9,-3},{8,15,3.2})+.5f*sinf(q.y*1.3f+q.x*.6f),lime*.8f,.5);s=U(s,swy(f,4,2,.12,.6),4,2);}   // side fins
  // One powerful springy leg
  S l=M(cap(P,{-4,0,-34},{-15,0,-60},16,9.5),plum*.9f,.8,.7);l=U(l,M(cap(P,{-15,0,-60},{4,0,-84},9,6),plum*.75f,.8,.4),5);l=U(l,M(cap(P,{4,0,-84},{0,0,-104},5.6,5.2),lime*.55f,.5),4,2);
  for(int i=-1;i<2;i++){F a=i*.62f;V t{30*cosf(a),30*sinf(a),-106};l=U(l,M(cap(P,{0,0,-103},t,5.2,3.6),lime*.7f,.5),4,2);l=U(l,M(cap(P,t,t+V{9*cosf(a),9*sinf(a),-3},3,.5),{.1,.07,.05},.25),1.2,3);}l=U(l,M(cap(P,{0,0,-103},{-17,0,-107},5,3),lime*.6f,.5),4);
  {F r=hypotf(P.x,P.y),a=fabsf(atan2f(P.y,P.x));l=U(l,M(max(max(r-24,a-.7f),fabsf(P.z+106)-1.3f),lime*.45f,.45),2);}l.d=max(l.d,-112-P.z);s=U(s,limb(l,-4,-34,.16),7);
  Eye a{{38,0,24},{13,13.5,14},{1,0,.05},{.85,.80,.06},.86,.36},b{{33,25,14},{9.5,9.5,10.5},{.80,.58,.03},{.85,.80,.06},.84,.36};
  for(auto e:{a,b}){s=U(s,M(ell(p,e.c,e.r*1.17f),plum*.55f,.75),3);s=cut(s,ell(p,e.c+nrm(e.gaze)*2.5f,e.r*1.01f),1.2,{.03,.01,.02});}
  for(auto e:{a,b}){s=U(s,eye(p,e),0);s=U(s,M(lid(p,e,1.12,.60),plum*.5f,.6),1,3);s=U(s,M(lowlid(p,e,1.09,.75),plum*.7f,.6),1,3);}return s;};
 m.paint=[](S&s,V p,V n){if(s.fur>.05f){s.c=s.c*mx(.75f,1.3f,fbm(p*.13f))*mx(.78f,1.3f,furH(p,{-.35f,0,-1},12));s.c=mx(s.c,s.c*V{1.6,.8,1.7},ss(20,50,p.z)*.5f);}};models.push_back(m);}
 // ---- Skelter: armoured crystal crawler
 {Model m;m.name="Skelter";m.lo={-112,-98,-62};m.hi={122,98,74};m.vox=.72;m.furAmp=0;
 m.f=[](V P){V p=fy(P);F sd=P.y>0?1:-1;V sh{.62,.14,.045},dk{.05,.03,.035},am{1,.42,.06};
  S s=M(ell(p,{0,0,-8},{70,20,13}),dk*1.6f,.6);s.breath=.6;
  struct Pl{F x,w,h,l;};for(Pl q:{Pl{-80,25,16,22},Pl{-52,33,22,26},Pl{-18,39,27,30},Pl{18,36,25,28}}){V u=p-V{q.x,0,-6};F d=max(ell(u,{0,0,0},{q.l,q.w,q.h}),-ell(u,{-3,0,-7},{q.l*1.08f,q.w*.86f,q.h*.80f}));d=max(d,-u.z-7);F rg=.55f*sinf(hypotf(u.x+q.l,u.y)*.75f)+1.1f*(cells(p*.16f)-.5f);S pl=M(d-rg*.6f-.6f,mx(sh,sh*V{2.0,2.3,1.6},ss(-.2f,1,u.x/q.l)*.6f),.28);pl.breath=.6;s=U(s,pl,2.2,3);
   F lip=max(fabsf(ell(u,{0,0,0},{q.l,q.w,q.h}))-1.8f,fabsf(u.z+6)-2.2f);s=U(s,M(lip,V{.62,.33,.12},.35),1.5,2);}
  s=U(s,M(ell(p,{58,0,-2},{27,25,17}),sh,.3),6);{V u=p-V{54,0,4};s=U(s,M(max(ell(u,{0,0,0},{25,27,18}),-ell(u,{4,0,-6},{26,25,17}))-.6f,sh*1.3f,.28),2);}
  s=U(s,M(cap(p,{56,18,10},{44,30,26},4.5,.8),V{.62,.33,.12},.3),3,2);                      // head horns
  s=U(s,M(cap(p,{80,8,-10},{98,15,-12},4.2,3),dk*1.4f,.3),2);s=U(s,M(cap(p,{98,15,-12},{110,4,-14},3,.6),V{.62,.33,.12},.25),1.6,2);  // mandibles
  s=U(s,swy(M(cap(p,{74,9,10},{94,26,36},1.7,1.1),dk*1.5f,.4),74,10,.12,1),1.5);s=U(s,swy(M(cap(p,{94,26,36},{114,40,30},1.1,.5),am*.7f,.4),74,10,.16,1),1);
  // Jointed legs, alternating gait
  F xs[3]={36,2,-34},w[3]={1,-1,1};for(int i=0;i<3;i++){F x=xs[i],fx=(1-i)*13.f;V a{x,20,-10},b{x+fx*.6f,54,14},c{x+fx,74,-28},e{x+fx*1.2f,84,-58};S l=M(cap(p,a,b,6.5,4.6),sh*.75f,.32);l=U(l,M(ell(p,b,{6,6,6}),V{.62,.33,.12},.3),2,2);l=U(l,M(cap(p,b,c,4.9,3.4),sh,.3),2);l=U(l,M(ell(p,c,{4.4,4.4,4.4}),V{.62,.33,.12},.3),1.5,2);l=U(l,M(cap(p,c,e,3.2,.5),dk,.25),1.5,2);
   for(int k=0;k<3;k++){V o=mx(b,c,.2f+.28f*k);l=U(l,M(cap(p,o,o+V{-1,6,4},1.2,.2),dk,.3),.8,2);}s=U(s,limb(l,x,-6,.34f*w[i]*sd),2.5);}
  // Crystals growing through the shell
  auto cr=[&](V b,V d,F r,F L){V ax=nrm(d),q=p-b;F t=dot(q,ax);V u=q-ax*t;V e1=nrm(crs(ax,{0,1,.01})),e2=crs(ax,e1);F a=dot(u,e1),bb=dot(u,e2),R=0;for(int i=0;i<6;i++)R=max(R,a*cosf(i*1.0472f)+bb*sinf(i*1.0472f));F taper=r*(1-.22f*t/L);F d1=max(R-taper,-t);d1=max(d1,(R+(t-L)*.62f)*.85f);S c=M(d1,mx(am*V{.8,.35,.4},V{1,.78,.30},cl(t/L)),.08);c.glow=.10f+.45f*cl(t/L);return c;};
  s=U(s,cr({-20,0,16},{-.45,0,1},9,44),1,3);s=U(s,cr({-28,9,14},{-.5,.6,1},6,30),1,3);s=U(s,cr({-4,11,15},{-.1,.6,1},5,22),1,3);s=U(s,cr({-54,0,11},{-.6,0,1},7.5,34),1,3);s=U(s,cr({-58,11,8},{-.6,.8,1},5,22),1,3);s=U(s,cr({20,0,14},{-.25,0,1},6.5,27),1,3);s=U(s,cr({-82,0,6},{-1,0,.8},6,28),1,3);
  Eye e{{72,14,7},{7.5,7,7.5},{.8,.55,.2},{.45,.85,.10},.92,.30},f{{79,5.5,11},{4,4,4},{.95,.2,.3},{.45,.85,.10},.95,.36};for(auto g:{e,f}){S b=eye(p,g);b.glow+=.12f;s=U(s,M(ell(p,g.c,g.r*1.2f),dk*2,.4),1.5);s=cut(s,ell(p,g.c+nrm(g.gaze)*1.8f,g.r*1.02f),.8,dk);s=U(s,b,0);}
  s=U(s,M(lid(p,e,1.16,.42,-.35),sh*.8f,.3),1,3);return s;};
 m.paint=[](S&s,V p,V n){if(s.glow<.05f&&s.blink<.5f){s.c=s.c*mx(.65f,1.35f,fbm(p*.2f));s.rough=mx(s.rough,.6f,ss(.5f,.8f,fbm(p*.09f)));}};models.push_back(m);}
 // ---- Vesperoo: moon-faced night drifter wrapped in a velvet crescent mantle
 {Model m;m.name="Vesperoo";m.lo={-78,-128,-140};m.hi={62,128,122};m.vox=.78;m.furAmp=1.5;m.furL=12;
 m.f=[](V P){V p=fy(P);V vio{.13,.055,.40},moon{.74,.80,.95},pal{.36,.30,.78};
  S s=M(ell(p,{0,0,6},{34,36,34}),vio,.8,.9);s.breath=1;s=U(s,M(ell(p,{15,0,5},{24,28,26}),moon,.8,.55),5,2.5);s=U(s,M(ell(p,{-4,0,-30},{24,24,28}),vio,.8,.9),12);s=U(s,M(ell(p,{9,0,-32},{16,17,21}),moon*.95f,.85,1.1),6,2);
  s=U(s,M(ell(p,{37,0,-3},{6,8,5}),moon,.7,.1),5);s=U(s,M(ell(p,{42.5,0,-.5},{2.4,3.2,2}),{.12,.05,.20},.2),1,3);{F z=-6.f+.05f*p.y*p.y;s=cut(s,max(fabsf(p.z-z)-.55f,max(30-p.x,p.y-6)),1,{.15,.05,.2});}
  // Crescent mantle: thick at the back of the neck, tapering to upswept tips
  {F best=1e9;F tt=0;V pr{-14,0,-22};for(int i=1;i<=14;i++){F t=i/14.f;F a=-1.5708f+t*2.55f;V c{-14-10*t+6*t*t,80*cosf(a)*(1+.18f*t),4+80*sinf(a)*(1+.12f*t)};F r=17*powf(1-t,.8f)+1.0f;F r0=17*powf(1-(i-1)/14.f,.8f)+1;V q=p;q.x=(p.x+16)*.8f-16;F d=cap(q,pr,c,r0,r);if(d<best){best=d;tt=t;}pr=c;}
   S h=M(best,mx(vio*.9f,V{.62,.55,1.},ss(.55f,1,tt)),.6,.7f*(1-tt));h.glow=.30f*ss(.8f,1,tt);s=U(s,swy(h,-14,-20,.05f*tt,0),7,1.6);}
  // Wing membranes
  {V q=p-V{-16,30,-6};q=rotX(q,.25f);F ed=ell(q,{-4,42,-6},{17,46,44});F sc=.0f;for(int i=0;i<5;i++){F a=-1.2f+i*.42f;V d{0,cosf(a),sinf(a)};F t=dot(q,d);if(t>0)sc=max(sc,1.6f*cl(1-len(q-d*t)/3.2f));}F d=max(max(ed,fabsf(q.x+.006f*q.y*q.y)-1.4f-sc),-(q.y));d+=0;S w=M(d,mx(vio*1.2f,pal,ss(8,70,q.y)),.5);w.glow=.10f*ss(30,75,q.y);F spot=ss(7,5.5f,hypotf(q.y-48,q.z+6))-ss(3.6f,2.6f,hypotf(q.y-48,q.z+6));w.c=mx(w.c,{.6,.85,1},cl(spot));w.glow+=.4f*cl(spot);s=U(s,swy(w,-16,-6,.20f*ss(0,60,q.y),.5),4,2);}
  {V q=rotX(p-V{-2,20,34},.38f);S e=M(ell(q,{0,0,14},{5,9.5,24}),vio*1.1f,.8,.7);e=U(e,M(ell(q,{3.6f,0,13},{3.4,6.2,18}),{.55,.32,.62},.7),1.2,3);s=U(s,swy(e,-2,34,.07,1.4),5);}    // ears
  // Ribbon tail streamers
  for(int k=0;k<2;k++){V a{-10,k*13.f,-48};for(int i=1;i<=7;i++){F t=i/7.f;V b{-10-16*t+7*sinf(t*4.2f+k),k*13.f+k*11*t+4*sinf(t*5+k*2),-48-(k?66:84)*t};V q=p;S r=M(cap(q,a,b,5.6f*(1-.72f*(t-1/7.f)),5.6f*(1-.72f*t)),mx(vio,V{.55,.75,1.},t),.6,.4f*(1-t));r.glow=.4f*ss(.6f,1,t);s=U(s,swy(r,-10,-48,.22f*t,k*1.3f),3.5);a=b;}}
  Eye e{{24,14.5,8},{10.5,9.5,12.5},{.86,.46,.06},{.42,.22,.95},1.02,.52};s=U(s,M(ell(p,e.c,e.r*1.14f),vio*.8f,.7),2.5);s=cut(s,ell(p,e.c+nrm(e.gaze)*2.f,e.r*1.01f),1,{.02,.01,.04});S b=eye(p,e);s=U(s,b,0);s=U(s,M(lid(p,e,1.11,.56,-.15),vio*.5f,.6),1,3);
  {F d=len((p-V{36.5,0,24})*V{.6,1,1})-5;F d2=len((p-V{36.5,2.6,25.5})*V{.6,1,1})-4.6f;if(max(d,-d2)<.4f&&s.d<3){s.c=mx(s.c,{.6,.85,1},.9);s.glow=.55;}}return s;};
 m.paint=[](S&s,V p,V n){if(s.fur>.05f)s.c=s.c*mx(.75f,1.35f,fbm(p*.12f));F st=ss(.80f,.86f,ns(p*.33f+V{9,2,4}))*ss(0,-30,p.x);s.c=mx(s.c,{.8,.9,1},st*.8f);s.glow=max(s.glow,st*.5f);};models.push_back(m);}
 // ---- Monolo: weathered standing-stone guardian
 {Model m;m.name="Monolo";m.lo={-88,-124,-190};m.hi={100,124,190};m.vox=1.25;m.furAmp=0;
 m.f=[](V P){V p=fy(P);F sd=P.y>0?1:-1;V st{.62,.60,.58},gd{1,.60,.14};
  auto chip=[&](F d,V q,F a){F e;cells(q*.034f+V{3,1,7},&e);return d+a*(fbm(q*.045f)-.5f)*7+a*2.6f*(1-ss(0,.10f,e))+a*1.5f*(fbm(q*.2f,2)-.5f);};
  S s=M(chip(box(p,{-6,0,34},{46,58,60},24),P,1),st,.92);s.breath=.5;s=U(s,M(chip(box(p,{-10,0,72},{46,72,34},22),P,1),st*1.05f,.92),14);s=U(s,M(chip(box(p,{-4,0,-52},{34,42,36},18),P,1),st*.9f,.92),10);
  s=U(s,M(chip(box(p,{26,0,96},{34,34,38},17),P,.7),st*1.1f,.9),10);s=U(s,M(chip(box(p,{44,0,120},{22,36,10},7),P,.6),st*.95f,.9),6);s=U(s,M(chip(box(p,{40,0,66},{22,26,11},8),P,.5),st*.9f,.9),4); // head, brow, jaw
  // Arms of stacked boulders reaching the ground
  {S a=M(chip(ell(p,{-6,84,74},{30,28,31}),P,.9),st*1.02f,.92);a=U(a,M(chip(ell(p,{0,94,22},{20,19,34}),P,.7),st*.92f,.92),4);a=U(a,M(chip(box(p,{6,97,-52},{25,22,46},15),P,.9),st,.92),5);for(int i=0;i<3;i++)a=U(a,M(chip(box(p,{16.f,84+i*13.f,-106},{14,6.3,17},5),P,.4),st*.88f,.9),2);a=U(a,limb(M(1e3,st),0,74,.2f*sd),0);a.px=-6;a.pz=74;a.walk=.20f*sd;s=U(s,a,3);}
  {S l=M(chip(ell(p,{-6,30,-98},{25,23,36}),P,.8),st*.92f,.92);l=U(l,M(chip(box(p,{2,31,-152},{29,24,35},13),P,.9),st*.85f,.92),5);l.d=max(l.d,-185-p.z);s=U(s,limb(l,-6,-84,-.30f*sd),4);}
  // Carved glowing channels
  auto groove=[&](F d){F h=1-ss(1.0f,2.4f,d);if(h>0&&s.d<5){s.d+=2.4f*h;s.c=mx(s.c,gd,h);s.glow=max(s.glow,.62f*h);s.rough=mx(s.rough,.3f,h);}};
  if(p.x>20){F r=hypotf(p.y,p.z-24);groove(fabsf(r-20));groove(max(fabsf(p.y*.866f+(p.z-24)*.5f-7),r-17));groove(max(fabsf(p.y),fabsf(p.z+14)-18));}
  if(p.y>100){F r=hypotf(p.x-6,p.z+46);groove(fabsf(r-11));groove(max(fabsf(p.x-6),fabsf(p.z+46)-26));}
  // Crown of old crystals
  auto cr=[&](V b,V d,F r,F L){V ax=nrm(d),q=p-b;F t=dot(q,ax);V u=q-ax*t;V e1=nrm(crs(ax,{0,1,.01})),e2=crs(ax,e1);F a=dot(u,e1),bb=dot(u,e2),R=0;for(int i=0;i<6;i++)R=max(R,a*cosf(i*1.0472f)+bb*sinf(i*1.0472f));F d1=max(max(R-r*(1-.2f*t/L),-t),(R+(t-L)*.6f)*.85f);S c=M(d1,mx(V{.75,.28,.03},V{1,.8,.35},cl(t/L)),.1);c.glow=.08f+.4f*cl(t/L);return c;};
  s=U(s,cr({18,0,124},{-.1,0,1},11,54),1.5,3);s=U(s,cr({14,17,122},{-.15,.35,1},8,40),1.5,3);s=U(s,cr({0,24,112},{-.5,.6,1},7,32),1.5,3);s=U(s,cr({-32,30,98},{-.7,.4,1},9,36),1.5,3);
  Eye e{{54,0,97},{15,19,14},{1,0,-.02},{1,.55,.08},.72,.25};s=cut(s,ell(p,{58,0,97},{15,23,16.5}),2.5,{.03,.02,.02});S b=eye(p,e);b.c=b.c*V{1,.9,.7};b.glow=max(b.glow,.30f*(1-ss(.5f,.9f,acosf(cl(dot(nrm(p-e.c),{1,0,0}),-1,1)))));s=U(s,b,0);return s;};
 m.paint=[](S&s,V p,V n){if(s.glow<.05f&&s.blink<.5f){s.c=s.c*mx(.62f,1.35f,fbm(p*.03f,5));F moss=ss(.45f,.85f,n.z+.9f*(fbm(p*.05f)-.5f));s.c=mx(s.c,V{.13,.24,.05}*mx(.6f,1.5f,ns(p*.25f)),moss*.9f);F li=ss(.66f,.72f,ns(p*.09f+V{4,8,1}));s.c=mx(s.c,{.62,.55,.38},li*.45f);}};models.push_back(m);}
}
F fold(V p,F a){return a*(fbm({p.x*.13f,p.y*.13f,p.z*.26f},3)-.5f)*2;}
void hunter(){
 V teal{.022,.27,.27},vio{.15,.085,.32},lea{.19,.085,.040},rust{.62,.15,.035},skin{.90,.61,.46},hair{.62,.50,.36},plum{.30,.045,.17},gold{.80,.46,.12},ink{.035,.032,.045};
 {Model m;m.name="Hunter_Body";m.lo={-42,-30,-14};m.hi={24,30,62};m.vox=.42;m.furAmp=0;
 m.f=[=](V P){V p=fy(P);S s=M(ell(p,{0,0,1},{11.2,13.2,10}),p.z>-3.5f?teal*.9f:vio,.85);s=U(s,M(ell(p,{0,0,14},{9.8,11.8,12}),teal,.75),4,4);S ch=M(ell(p,{.5,0,31},{11.8,15.6,15}),teal,.75);ch.breath=.5;s=U(s,ch,8);s=U(s,M(cap(p,{0,7,43},{0,16,41.5},6,5.6),teal,.75),5);
  {F r=hypotf(p.x*1.17f,p.y);F fl=max(fabsf(r-15.1f-.18f*(8-p.z))-1.0f,max(p.z-10,-p.z-5.5f));fl=max(fl,-(p.x-6+0*p.y)*1.f*(p.y<2.2f?1:-1)*((p.x>0)?1:0)-(p.x>0&&p.y<2.2f?-6:9));s=U(s,M(fl,teal*.9f,.75),1.2);}    // jacket skirt
  s.d-=fold(p,.65f)*ss(48,40,p.z);
  s=U(s,M(tor(p,{0,0,9.5},12.7,1.5,1.18),lea*.7f,.45),.6,3);s=U(s,M(box(P,{11.8,0,9.5},{1.2,2.6,2.2},.7),gold,.25),.3,3);{V q=p-V{4.5,12.2,6.5};s=U(s,M(box(q,{0,0,0},{4.2,2.2,4},1.3),lea,.6),.5,3);s=U(s,M(box(q,{0,.8f,2.2},{4.4,2.2,1.6},.8),lea*1.4f,.55),.3,3);}
  if(p.x>5){s=U(s,M(cap(P,{12.0,0,12},{12.6,0,38},.45,.45),gold,.3),.3,3);s=U(s,M(max(fabsf(p.y-2.2f)-.35f,fabsf(s.d)-.35f),teal*.6f,.7),.2,3);if(fabsf(p.z-31)<4&&fabsf(p.y-8.2f)<3.6f&&s.d<1)s.c=mx(s.c,teal*1.7f,.8);}
  s=U(s,M(cap(p,{-1,0,44},{0,0,58},5,4.6),skin,.55),1.5,3);
  // Scarf: two loose wraps and a wind-blown tail
  {F a=atan2f(P.y,P.x);V q=P;q.z+=1.6f*sinf(a+.6f);S w=M(tor(q,{0,0,47.5},9.8,4.0,1.0)-.7f*sinf(a*9+P.z*.7f)-.5f*fold(P,1),rust,.9);S w2=M(tor(q,{.6,0,52},8.2,3.3,1.0)-.5f*sinf(a*7-P.z*.9f+1),rust*1.12f,.9);s=U(s,U(w,w2,.8),.8,3);
   V a0{-7,-7,49};for(int i=1;i<=6;i++){F t=i/6.f;V b{-7-24*t,-9-7*t-2*sinf(t*5),49-21*t+3*sinf(t*6)};V d=nrm(b-a0);V q2=P-a0;F h=cl(dot(q2,b-a0)/dot(b-a0,b-a0));V r=q2-(b-a0)*h;V side=nrm(crs(d,{.35f,1,0}));F u=dot(r,side);V rr=r-side*u;F wd=3.4f+1.5f*t;F dd=hypotf(max(fabsf(u)-wd,0.f),len(rr))-.75f;S k=M(dd,mx(rust,rust*1.25f,t),.9);if(t>.8f&&fabsf(u)>0)k.c=mx(k.c,{.85,.62,.3},ss(.82f,.9f,(i-1+h)/6.f));s=U(s,swy(k,-7,49,.16f*t,0),.7,3);a0=b;}}
  // Straps and field pack
  s=U(s,M(cap(p,{-9,9,45},{4,9.8,47.4},1.3,1.3),lea,.5),.4,3);s=U(s,M(cap(p,{4,9.8,47.4},{12.4,8.6,36},1.3,1.3),lea,.5),.4,3);s=U(s,M(cap(p,{12.4,8.6,36},{9.4,12,18},1.3,1.3),lea,.5),.4,3);s=U(s,M(cap(p,{9.4,12,18},{-9,12,14},1.2,1.2),lea,.5),.4,3);s=U(s,M(box(p,{12.9,8.4,33},{.8,2,1.6},.5),gold,.25),.2,3);
  {S k=M(box(p,{-20,0,27},{8,12.2,16.5},4)-.35f*fold(p,1),lea*1.15f,.6);k=U(k,M(box(p,{-20.4,0,39},{8.9,12.9,5.5},3.2),lea*.75f,.55),.4,3);k=U(k,M(box(p,{-20,13.4,21},{5.2,3,7.5},2),lea*.95f,.6),.6,3);k=U(k,M(box(p,{-20,14,25.5},{5.6,3.2,2},1),lea*.65f,.55),.3,3);
   k=U(k,M(cap(p,{-20,0,45.5},{-20,9,45.5},3.6,3.6),vio*1.3f,.9),.6,3);k=U(k,M(max(fabsf(p.y-5.5f)-1,fabsf(len((p-V{-20,0,45.5})*V{1,0,1})-3.7f)-.5f),lea*.6f,.5),.2,3);
   F r=hypotf(p.x+30,p.y);S c=M(max(r-4.1f,fabsf(p.z-24)-9.5f),{.16,.80,1},.08);c.glow=.55;k=U(k,c,0);for(F z:{13.5f,24.f,34.5f})k=U(k,M(max(fabsf(r-4.4f)-1.0f,fabsf(p.z-z)-(z==24?.7f:1.8f)),gold,.25),.2,3);s=U(s,k,.6,3);}return s;};
 m.paint=[](S&s,V p,V n){if(s.glow<.05f)s.c=s.c*mx(.82f,1.2f,fbm(p*.3f));};models.push_back(m);}
 {Model m;m.name="Hunter_Head";m.aoMin=.66;m.lo={-20,-20,48};m.hi={21,20,94};m.vox=.24;m.furAmp=0;
 static vector<array<V,4>> L;{auto lk=[&](V a,V b,V c,F r){L.push_back({a,b,c,{r,0,0}});};
  // bangs, side locks and layered back hair (mirrored with small offsets)
  lk({7,-1,76},{10.2,-1.8,72},{9.8,-.4,68.8},1.7);lk({6.5,2.5,76},{9.8,3.6,72.5},{9.2,5.2,69.6},1.7);lk({6.5,-4,76},{9,-5.4,72},{8.2,-6.8,68.6},1.7);lk({4.5,6,76},{7,7.6,71},{6,8,65},1.7);lk({4.5,-6.5,76},{6.6,-8,70},{5.6,-7.9,63.6},1.7);
  for(int s=-1;s<2;s+=2){lk({2,s*7.2f,75},{3.4,s*8.9f,67},{4,s*7.8f,57.5},1.9);lk({-1,s*8.f,75},{-.6,s*9.5f,66},{.6,s*9.6f,56},2.0);lk({-4,s*7.5f,75},{-5.5,s*9.3f,65},{-5.4,s*10.4f,54.6},2.3);}
  for(int i=-3;i<=3;i++){F y=i*2.5f;lk({-7.5,y*.8f,75},{-10.8,y*1.15f,65},{-11.6f-(i&1)*1.3f,y*1.45f,53.8f+(i&1)*2.2f},2.5);}for(int i=-2;i<=2;i++)lk({-8,i*2.6f,72},{-11.6,i*3.1f,62},{-13.8f+(i&1),i*3.8f,56.8f},2.1);}
 m.f=[=](V P){V p=fy(P);S s=M(ell(p,{-.8,0,70},{9,7.7,9.2}),skin,.5);s=U(s,M(ell(p,{2.3,0,63},{6.0,5.5,6.2}),skin,.5),3.6);s=U(s,M(ell(p,{6,0,58},{2,2.1,1.7}),skin,.5),3.2);s=U(s,M(ell(p,{4.4,3.2,62.6},{3.2,2.7,3.2}),skin,.5),4.5);
  s=U(s,M(cap(p,{0,0,60},{-1,0,46},4.4,4.7),skin*.92f,.55),2);
  s=U(s,M(cap(p,{8.0,0,67.2},{9.05,0,64.2},.35,.6),skin*1.02f,.45),1.9);
  if(p.x>4&&p.y<3&&fabsf(p.z-60.6f)<3){F zc=60.55f+.055f*p.y*p.y;s.c=mx(s.c,{.74,.30,.24},.55f*(1-ss(.35f,.85f,hypotf(p.y*.42f,p.z-zc+.42f))));s.c=mx(s.c,{.26,.055,.05},(1-ss(.10f,.24f,fabsf(p.z-zc)))*(1-ss(1.5f,1.9f,p.y)));}
  {V q=rotZ(p-V{-.3,8,66},.35f);S e=M(ell(q,{0,0,0},{2.1,.9,3}),skin,.55);e=cut(e,ell(q,{.3,.9,.2},{1.2,.6,1.9}),.4,{.45,.17,.13});s=U(s,e,.8);}
  Eye e{{5.75,3.45,66.1},{2.45,2.65,2.75},{.98,.10,-.02},{.10,.56,.54},.80,.36};s=cut(s,ell(p,{8.2,3.6,66.1},{1.5,2.3,2.1}),.6,skin*.9f);s=U(s,eye(p,e),.12,8);s=U(s,M(lid(p,e,1.08,.74,.06),skin*.97f,.5),.5,3);s=U(s,M(lowlid(p,e,1.05,.80),skin*.98f,.5),.5,3);
  {V a{8.0,1.35,67.6},b{8.3,3.3,68.75},c{6.95,5.8,67.5};s=U(s,M(min(cap(p,a,b,.16,.34),cap(p,b,c,.34,.26)),ink*.6f,.6),.15,4);s=U(s,M(cap(p,c,{6.5,6.35,67.9},.26,.05),ink*.6f,.6),.15,4);}
  s=U(s,M(min(cap(p,{8.65,1.6,71.2},{8.2,3.9,71.7},.26,.30),cap(p,{8.2,3.9,71.7},{6.7,6.1,70.7},.30,.10)),hair*.55f,.7),.25,4);
  if(s.blink<.3f&&p.x>4)s.c=mx(s.c,{.86,.34,.27},.40f*cl(1-len((p-V{6.8,4.5,62.8})*V{.5,1,1.3})/2.5f));
  // Hair
  {S h=M(max(ell(P,{-1.6,0,70.5},{10,8.9,9.8}),-(ell(P,{8.5,0,64},{8.6,8.0,9.8}))),hair,.45);h.d=max(h.d,58-P.z);for(auto&k:L){V a=k[0],pr=a;F best=1e9,bt=0;for(int i=1;i<=6;i++){F t=i/6.f;V b=mx(mx(k[0],k[1],t),mx(k[1],k[2],t),t);V q=P-pr,ab=b-pr;F u=cl(dot(q,ab)/dot(ab,ab));F tt=(i-1+u)/6;F r=k[3].x*(1-.94f*powf(tt,1.7f));F d=len(q-ab*u)-r;if(d<best){best=d;bt=tt;}pr=b;}S l=M(best,mx(hair*.75f,hair*1.25f,bt),.4);l.ph=k[1].y*.2f;l.px=k[0].x;l.pz=k[0].z;l.sway=.035f*bt;h=U(h,l,.5,2);}
   F an=atan2f(P.y,P.x+1);h.d-=.16f*(ns({an*24,P.z*.10f,1})-.5f)*2;F ring=ss(1.3f,0,fabsf(P.z-70.6f-.6f*sinf(an*14)));h.c=h.c*mx(.8f,1.2f,ns({an*20,P.z*.08f,4}))+V{.35,.32,.26}*ring;s=U(s,h,.25,5);}
  // Wide-brimmed plum field hat, goggles resting on the crown
  {F r=hypotf((P.x+1)*.95f,P.y);F zb=77.0f-.022f*r*r*.55f+.0035f*P.y*P.y*1.6f+.5f*sinf(atan2f(P.y,P.x)*3+1);S b=M(max(fabsf(P.z-zb)-.75f,r-17.2f)*.8f,plum,.85);b.d-=.25f*(1-ss(.0f,1.2f,fabsf(r-16.6f)));S c=M(ell(P,{-1.6,0,78.5},{10.2,9.7,11.6}),plum*1.08f,.85);c.d=max(c.d,76-P.z);c=cut(c,ell(P,{-2,0,92},{7,3,3.6}),3,plum*.8f,.6);c.d-=fold(P,.35f);b=U(b,c,1.6);b=U(b,M(max(fabsf(ell(P,{-1.6,0,78.5},{10.4,9.9,11.8}))-.55f,fabsf(P.z-79)-1.5f),lea,.5),.25,4);
   b=U(b,M(cap(P,{-3,9.6,80},{-9,12.6,91},.25,.1),{.9,.85,.7},.6),.2);{V q=P-V{-3,9.6,80};V d=nrm(V{-6,3,11});F t=dot(q,d);V r2=q-d*t;V sd=nrm(crs(d,{0,1,.2}));F u=dot(r2,sd);F w=2.0f*sinf(cl(t/12.8f)*3.14f);b=U(b,M(max(hypotf(max(fabsf(u)-w,0.f),dot(r2,crs(d,sd)))-.22f,max(-t,t-13)),mx(V{.95,.9,.78},rust,ss(8,11,t)),.7),.15,4);}
   for(int k=-1;k<2;k+=2){V q=P-V{8.3,k*4.f,82.6};q=rotY(rotZ(q,-k*.42f),.30f);F rr=hypotf(q.y,q.z);b=U(b,M(hypotf(rr-2.9f,q.x-1.2f)-.75f,gold,.22),.25,4);S g=M(ell(q,{.6,0,0},{1.3,2.8,2.8}),mx(V{.02,.22,.28},V{.35,.9,1},ss(-2,2.4f,q.z-q.y*.6f)),.05);g.glow=.10;b=U(b,g,0);}b=U(b,M(cap(P,{10,-1.3,82.8},{10,1.3,82.8},.5,.5),gold,.25),.2);s=U(s,b,.15,6);}
  return s;};
 m.paint=[](S&s,V p,V n){if(s.glow<.05f&&s.blink<.3f)s.c=s.c*mx(.93f,1.06f,fbm(p*.6f));};models.push_back(m);}
 {Model m;m.name="Hunter_Thigh";m.lo={-13,-11,-50};m.hi={13,11,11};m.vox=.42;m.furAmp=0;m.f=[=](V p){S s=M(cap(p,{0,0,0},{.8,0,-42},8.4,6.3),vio,.85);s=U(s,M(ell(p,{-1.5,0,-14},{8.4,7.8,16}),vio,.85),4);s.d-=fold(p,.7f)+.25f*sinf(p.z*.8f+p.y*.35f)*ss(-24,-40,p.z);s=U(s,M(tor(p,{.2,0,-18},8.1,.9),lea,.5),.4,4);s=U(s,M(box(p,{0,8.4,-20},{3.6,1.8,4.6},1),lea*1.1f,.6),.4,4);s=U(s,M(box(p,{0,9,-17.4},{3.8,1.7,1.7},.7),lea*.7f,.55),.2,4);return s;};models.push_back(m);}
 {Model m;m.name="Hunter_Shin";m.lo={-13,-10,-47};m.hi={21,10,10};m.vox=.42;m.furAmp=0;m.f=[=](V p){S s=M(cap(p,{0,0,0},{-.6,0,-30},6.3,5),vio,.85);s.d-=fold(p,.6f);s=U(s,M(ell(p,{3.6,0,-1},{4.6,5.4,6.6}),lea*1.2f,.5),.6,4);
   S b=M(cap(p,{-1,0,-19},{-1,0,-38},6.9,5.6),lea,.55);b=U(b,M(ell(p,{-1.2,0,-40},{6.8,5.5,6}),lea,.55),2);b=U(b,M(ell(p,{7.5,0,-41.5},{9.4,5.3,5}),lea,.5),4);b.d-=.4f*fold(p,1);b=U(b,M(tor(p,{-1,0,-17.5},6.7,1.7),lea*1.7f,.8),.8,3);for(F z:{-24.f,-31.f}){b=U(b,M(max(fabsf(cap(p,{-1,0,-19},{-1,0,-38},7.1,5.8))-.5f,fabsf(p.z-z)-1.1f),lea*.55f,.45),.3,4);b=U(b,M(box(p,{-1,6.9f+.07f*(z+24),z},{1.6,.7,1.6},.4),gold,.25),.2,4);}
   {F o=max(min(ell(p,{7.5,0,-43},{10.3,6,9}),ell(p,{-1.2,0,-43},{7.6,6,9})),max(p.z+42.6f,-46-p.z));b.d=max(b.d,-44-p.z);b=U(b,M(o,ink*1.2f,.8),.3,4);}return U(s,b,.6,4);};models.push_back(m);}
 {Model m;m.name="Hunter_UpperArm";m.lo={-9,-9,-32};m.hi={9,9,8};m.vox=.4;m.furAmp=0;m.f=[=](V p){S s=M(cap(p,{0,0,0},{0,0,-26},6,4.7),teal,.75);s.d-=fold(p,.65f)+.2f*sinf(p.z*1.1f+p.x*.4f);s=U(s,M(max(fabsf(cap(p,{0,0,0},{0,0,-26},6.2,4.9))-.5f,fabsf(p.z+11)-1.3f),gold*V{1,.8,.7},.6),.3,4);return s;};models.push_back(m);}
 auto hand=[=](V p,V w,V ax,V up,F curl){V sd=crs(ax,up);auto L=[&](F a,F b,F c){return w+ax*a+up*b+sd*c;};S g=M(cap(p,L(0,0,0),L(5.5,0,0),2.8,3.1),rust,.6);
   for(int i=0;i<4;i++){F c=(i-1.5f)*1.75f;V a=L(6.6f-.35f*fabsf(i-1.2f),.2,c),b=L(6.6f+3.4f*(1-curl),-3.0f*curl-.6f,c),e=L(6.6f+5.6f*(1-curl)-2.6f*curl,-5.0f*curl-1.4f,c*.92f);g=U(g,M(min(cap(p,a,b,1.15,1.02),cap(p,b,e,1.02,.8)),i<2?rust:rust*1.0f,.6),.5);}
   g=U(g,M(min(cap(p,L(1.5,0,2.2),L(4.4,-2.4,3.8),1.35,1.15),cap(p,L(4.4,-2.4,3.8),L(6.6,-4.2f*curl-1,2.4),1.1,.85)),rust,.6),.7);g=U(g,M(ell(p,L(3.6,2.7,0),{2.2,2.2,2.2}),lea,.5),.6,3);return g;};
 {Model m;m.name="Hunter_Forearm";m.lo={-9,-9,-42};m.hi={9,9,7};m.vox=.36;m.furAmp=0;m.f=[=](V p){S s=M(cap(p,{0,0,0},{1.2,0,-22},4.8,3.7),teal,.75);s.d-=fold(p,.5f);s=U(s,M(cap(p,{.9,0,-16},{1.2,0,-23},4.7,3.7),rust*.8f,.65),.4,4);s=U(s,M(tor(p,{.9,0,-15.5},4.5,.8),lea,.5),.3,4);return U(s,hand(p,{1.2,0,-24},{.12,0,-1},{0,1,0},.45),1);};models.push_back(m);}
 {Model m;m.name="Hunter_GunArm";m.lo={-8,-10,-16};m.hi={62,10,12};m.vox=.4;m.furAmp=0;m.f=[=](V p){V e{25,2,-6.5},w{45,0,-3.5};S s=M(cap(p,{0,0,0},e,6,4.8),teal,.75);s=U(s,M(cap(p,e,w,4.8,3.7),teal,.75),1.5);s.d-=fold({p.z,p.y,p.x},.6f);s=U(s,M(cap(p,mx(e,w,.68f),w,4.6,3.7),rust*.8f,.65),.4,4);return U(s,hand(p,w,nrm(V{1,-.05f,.12f}),{0,0,1},.8),1);};models.push_back(m);}
 {Model m;m.name="Blaster";m.lo={-16,-7,-14};m.hi={45,7,13};m.vox=.32;m.furAmp=0;m.f=[=](V p){V gm{.085,.10,.14},iv{.80,.74,.62};S s=M(box(p,{4,0,2.5},{12,2.7,4},1.5),gm,.3);s=U(s,M(box(p,{6,0,5.4},{9,3,2.2},1.3),iv,.3),.3,4);{V q=rotY(p-V{-2,0,-5},-.28f);s=U(s,M(box(q,{0,0,0},{2.4,1.9,6},1.2)-.12f*sinf(q.z*3),lea,.6),.8,4);}{V q=p-V{4,0,-3};s=U(s,M(hypotf(hypotf(q.x,q.z)-2.8f,q.y)-.45f,gm,.3),.4);}
   F r=hypotf(p.y,p.z-3.5f);s=U(s,M(max(r-2.3f,max(14-p.x,p.x-39)),iv,.28),.6,4);S gl=M(max(r-1.4f,max(38-p.x,p.x-41.5f)),{.2,.85,1},.1);gl.glow=.7;s=U(s,gl,0);for(F x:{19.f,25.f,31.f})s=U(s,M(hypotf(r-3.1f,p.x-x)-1.05f,gold,.2),.25,4);s=U(s,M(max(fabsf(r-2.6f)-.8f,fabsf(p.x-38)-1.8f),gm,.25),.3,4);
   S c=M(ell(p,{-1,0,8.6},{4.6,2.2,2.4}),{.2,.85,1},.05);c.glow=.6;s=U(s,c,0);s=U(s,M(max(fabsf(ell(p,{-1,0,8.6},{4.7,2.3,2.5}))-.5f,fabsf(fabsf(p.x+1)-3)-.5f),gold,.2),.2,4);s=U(s,M(box(p,{-11,0,2},{4,1.9,3.2},1.4),lea,.6),.5,4);if(fabsf(p.z-1.2f)<.35f&&p.x>-4&&p.x<14&&fabsf(p.y)>2.2f&&s.d<1){s.c={.2,.85,1};s.glow=.5;}return s;};models.push_back(m);}
}
void nature(){
 {Model m;m.name="Canopy";m.lo={-260,-260,-130};m.hi={260,260,262};m.vox=6.2;m.furAmp=0;static vector<array<F,4>> B;{mt19937 g(11);auto r=[&](F a,F b){return a+(b-a)*(g()%10000)/1e4f;};B.push_back({0,0,60,130});for(int i=0;i<15;i++){F a=i*2.4f,t=(i+.5f)/15;F R=150*sqrtf(1-powf(t*1.6f-.62f,2));B.push_back({R*cosf(a),R*sinf(a),mx(-35,165,t),r(58,86)});}}
  m.f=[](V p){S s;s.d=1e9;for(auto&b:B)s=U(s,M(len(p-V{b[0],b[1],b[2]*1.02f})-b[3],{1,1,1},.8),14);F c=cells(p*.045f),d=cells(p*.10f+V{5,1,3});s.d+=(c-.45f)*26+(d-.45f)*11;s.c=V{1,1,1}*mx(1.25f,.55f,cl(c));return s;};
  m.paint=[](S&s,V p,V n){F t=ss(-90,200,p.z+40*n.z);s.c=s.c*mx(V{.42,.62,.75},V{1.75,1.45,.85},t);};models.push_back(m);}
 {Model m;m.name="Trunk";m.lo={-75,-75,-45};m.hi={75,75,345};m.vox=3.4;m.furAmp=0;m.f=[](V p){V q=p;q.x+=9*sinf(p.z*.012f);F a=atan2f(q.y,q.x);F r=mx(34,21,cl(p.z/300))+26*expf(-max(0.f,p.z+30)/34)*(.55f+.45f*sinf(a*5+1));F bark=fabsf(2*ns({a*4.2f+10,p.z*.018f,2})-1)*5+3*fbm({q.x*.12f,q.y*.12f,p.z*.04f});F d=(hypotf(q.x,q.y)-r+4-bark)*.8f;d=max(d,max(-42-p.z,p.z-340));S s=M(d,V{1,1,1}*mx(.45f,1.7f,cl(bark/7)),.9);for(int i=0;i<3;i++){F b=i*2.1f+.5f;V e{95*cosf(b),95*sinf(b),330};s=U(s,M(cap(p,{0,0,215.f+i*22},e*V{.6,.6,1},11,6),{1,1,1},.9),12);}return s;};
  m.paint=[](S&s,V p,V n){F mo=ss(70,-10,p.z)*ss(.35f,.6f,fbm(p*.04f));s.c=mx(s.c,{.9,2.6,.9},mo*.7f);};models.push_back(m);}
 {Model m;m.name="Rock";m.lo={-150,-150,-50};m.hi={150,150,125};m.vox=3.2;m.furAmp=0;m.f=[](V p){F d=ell(p,{0,0,15},{128,118,86});mt19937 g(8);for(int i=0;i<13;i++){F a=i*2.4f,z=((g()%1000)/1000.f)*1.5f-.35f;V n=nrm({cosf(a),sinf(a),z});d=max(d,dot(p-V{0,0,15},n)-(86+(g()%24)-z*14));}F e;cells(p*.02f,&e);d+=9*(fbm(p*.035f)-.5f)*2+4*(1-ss(0,.09f,e))+2.4f*fbm(p*.15f);d=max(d,-42-p.z);return M(d,V{1,1,1}*mx(.6f,1.5f,fbm(p*.03f,4)),.95);};
  m.paint=[](S&s,V p,V n){s.c=mx(s.c,V{.42,1.05,.24}*mx(.6f,1.3f,ns(p*.2f)),ss(.55f,.9f,n.z+.7f*(fbm(p*.04f)-.5f)));};models.push_back(m);}
 {Model m;m.name="Menhir";m.lo={-62,-62,-62};m.hi={62,62,62};m.vox=1.5;m.furAmp=0;m.f=[](V p){V q=p*V{1,1,1};F tp=1-.16f*(p.z/50);q.x/=tp;q.y/=tp;F d=box(q,{0,0,0},{48,48,51},9);F e;cells(V{p.x*.03f,p.y*.03f,p.z*.05f},&e);d+=5*(fbm({p.x*.05f,p.y*.05f,p.z*.09f})-.5f)*2+2*(1-ss(0,.09f,e));return M(d,V{1,1,1}*mx(.6f,1.5f,fbm(p*.06f,4)),.95);};
  m.paint=[](S&s,V p,V n){s.c=mx(s.c,{.42,1.0,.26},ss(.5f,.9f,n.z+.7f*(fbm(p*.1f)-.5f))+.6f*ss(-20,-48,p.z)*ns(p*.15f));};models.push_back(m);}
}
struct Vx{V p,n,c;F a,uv[8];}; 
void glb(string name,vector<Vx>&v,vector<unsigned>&ix){auto g=[](V p){return V{p.x,p.z,p.y};};string b;size_t n=v.size();V lo{1e9,1e9,1e9},hi{-1e9,-1e9,-1e9};auto put=[&](F f){b.append((char*)&f,4);};
 for(auto&x:v){V q=g(x.p)*.01f;put(q.x);put(q.y);put(q.z);lo={min(lo.x,q.x),min(lo.y,q.y),min(lo.z,q.z)};hi={max(hi.x,q.x),max(hi.y,q.y),max(hi.z,q.z)};}for(auto&x:v){V q=g(x.n);put(q.x);put(q.y);put(q.z);}for(auto&x:v){put(cl(x.c.x));put(cl(x.c.y));put(cl(x.c.z));put(cl(x.a));}for(int k=0;k<4;k++)for(auto&x:v){put(x.uv[2*k]);put(x.uv[2*k+1]);}
 for(size_t i=0;i<ix.size();i+=3){unsigned t[3]={ix[i],ix[i+1],ix[i+2]};V A=g(v[t[0]].p),B=g(v[t[1]].p),C=g(v[t[2]].p);if(dot(crs(B-A,C-A),g(v[t[0]].n+v[t[1]].n+v[t[2]].n))<0)swap(t[1],t[2]);b.append((char*)t,12);}
 ostringstream j;size_t o=0;j<<"{\"asset\":{\"version\":\"2.0\"},\"scene\":0,\"scenes\":[{\"nodes\":[0]}],\"nodes\":[{\"mesh\":0,\"name\":\""<<name<<"\"}],\"materials\":[{\"name\":\"Skin\"}],\"meshes\":[{\"name\":\""<<name<<"\",\"primitives\":[{\"material\":0,\"attributes\":{\"POSITION\":0,\"NORMAL\":1,\"COLOR_0\":2,\"TEXCOORD_0\":3,\"TEXCOORD_1\":4,\"TEXCOORD_2\":5,\"TEXCOORD_3\":6},\"indices\":7}]}],\"buffers\":[{\"byteLength\":"<<b.size()<<"}],\"bufferViews\":[";
 size_t sz[8]={12,12,16,8,8,8,8,0};for(int k=0;k<8;k++){size_t L=k<7?sz[k]*n:ix.size()*4;j<<(k?",":"")<<"{\"buffer\":0,\"byteOffset\":"<<o<<",\"byteLength\":"<<L<<"}";o+=L;}j<<"],\"accessors\":[";const char*ty[8]={"VEC3","VEC3","VEC4","VEC2","VEC2","VEC2","VEC2","SCALAR"};
 for(int k=0;k<8;k++){j<<(k?",":"")<<"{\"bufferView\":"<<k<<",\"componentType\":"<<(k<7?5126:5125)<<",\"count\":"<<(k<7?n:ix.size())<<",\"type\":\""<<ty[k]<<"\"";if(!k)j<<",\"min\":["<<lo.x<<","<<lo.y<<","<<lo.z<<"],\"max\":["<<hi.x<<","<<hi.y<<","<<hi.z<<"]";j<<"}";}j<<"]}";string s=j.str();while(s.size()%4)s+=' ';
 ofstream f("sculpt/SK_"+name+".glb",ios::binary);auto u=[&](unsigned x){f.write((char*)&x,4);};u(0x46546C67);u(2);u(28+s.size()+b.size());u(s.size());u(0x4E4F534A);f<<s;u(b.size());u(0x004E4942);f<<b;printf("%-16s verts %7zu tris %7zu  x %.0f..%.0f y %.0f..%.0f z %.0f..%.0f\n",name.c_str(),n,ix.size()/3,lo.x*100,hi.x*100,lo.z*100,hi.z*100,lo.y*100,hi.y*100);}
void mesh(Model&m){auto f=[&](V p){S s=m.f(p);if(m.furAmp>0&&s.fur>.01f&&fabsf(s.d)<m.furAmp*4)s.d-=s.fur*m.furAmp*(furH(p,m.flow,m.furL)-.45f);return s;};
 int X=(m.hi.x-m.lo.x)/m.vox+2,Y=(m.hi.y-m.lo.y)/m.vox+2,Z=(m.hi.z-m.lo.z)/m.vox+2;vector<F> g((size_t)X*Y*Z,1e3);auto I=[&](int x,int y,int z){return ((size_t)z*Y+y)*X+x;};auto P=[&](F x,F y,F z){return m.lo+V{x,y,z}*m.vox;};const int B=6;
 #pragma omp parallel for schedule(dynamic) collapse(2)
 for(int bz=0;bz<Z;bz+=B)for(int by=0;by<Y;by+=B)for(int bx=0;bx<X;bx+=B){F c=m.f(P(bx+B*.5f,by+B*.5f,bz+B*.5f)).d;bool skip=fabsf(c)>B*m.vox*2.2f+m.furAmp*2+4*m.vox;for(int z=bz;z<min(Z,bz+B);z++)for(int y=by;y<min(Y,by+B);y++)for(int x=bx;x<min(X,bx+B);x++){bool ed=!x||!y||!z||x==X-1||y==Y-1||z==Z-1;F d=skip?c:f(P(x,y,z)).d;g[I(x,y,z)]=ed?max(d,.01f):d;}}
 vector<int> id(g.size(),-1);vector<V> ps;for(int z=0;z<Z-1;z++)for(int y=0;y<Y-1;y++)for(int x=0;x<X-1;x++){V a;int n=0;for(int e=0;e<12;e++){static const int E[12][2]={{0,1},{2,3},{4,5},{6,7},{0,2},{1,3},{4,6},{5,7},{0,4},{1,5},{2,6},{3,7}};int i=E[e][0],j=E[e][1];F p=g[I(x+(i&1),y+(i>>1&1),z+(i>>2))],q=g[I(x+(j&1),y+(j>>1&1),z+(j>>2))];if((p<0)!=(q<0)){F t=p/(p-q);a=a+mx(V{F(i&1),F(i>>1&1),F(i>>2)},V{F(j&1),F(j>>1&1),F(j>>2)},t);n++;}}if(n){id[I(x,y,z)]=ps.size();ps.push_back(P(x,y,z)+a*(m.vox/n));}}
 vector<Vx> v(ps.size());
 #pragma omp parallel for schedule(dynamic,256)
 for(size_t i=0;i<ps.size();i++){V p=ps[i];V o=p;F h=m.vox*.45f;auto gr=[&](V q,F h){return V{f(q+V{h,0,0}).d-f(q-V{h,0,0}).d,f(q+V{0,h,0}).d-f(q-V{0,h,0}).d,f(q+V{0,0,h}).d-f(q-V{0,0,h}).d}*(.5f/h);};
  for(int k=0;k<2;k++){V G=gr(p,h);F l2=max(.2f,dot(G,G));V st=G*(-f(p).d/l2);F l=len(st);if(l>m.vox*.4f)st=st*(m.vox*.4f/l);p=p+st;}V dv=p-o;if(len(dv)>m.vox*.7f)p=o+dv*(m.vox*.7f/len(dv));V n=nrm(gr(p,m.vox*.7f));S s=f(p);if(m.paint)m.paint(s,p,n);
  F ao=0,w=0;F sc=len(m.hi-m.lo)*.012f;for(int k=1;k<=5;k++){F t=sc*k*.8f;F q=1.f/k;ao+=q*cl(m.f(p+n*t).d/t);w+=q;}ao=ao/w;ao=mx(m.aoMin,1,ss(.05f,.85f,ao));if(s.glow<.05f)s.c=s.c*mx(V{ao*.85f,ao*.8f,ao},V{ao,ao,ao},ao);
  Vx q;q.p=p;q.n=n;q.c=s.c;q.a=1-cl(s.glow);F u[8]={s.rough,s.blink,s.px*.01f,s.pz*.01f,s.walk,s.sway,s.breath,s.ph};copy(u,u+8,q.uv);v[i]=q;}
 vector<unsigned> ix;auto Q=[&](int a,int b,int c,int d){if(a<0||b<0||c<0||d<0)return;if(len(v[a].p-v[c].p)<len(v[b].p-v[d].p)){for(int k:{a,b,c,a,c,d})ix.push_back(k);}else for(int k:{a,b,d,b,c,d})ix.push_back(k);};
 for(int z=1;z<Z-1;z++)for(int y=1;y<Y-1;y++)for(int x=1;x<X-1;x++){bool s=g[I(x,y,z)]<0;if(s!=(g[I(x+1,y,z)]<0))Q(id[I(x,y-1,z-1)],id[I(x,y,z-1)],id[I(x,y,z)],id[I(x,y-1,z)]);if(s!=(g[I(x,y+1,z)]<0))Q(id[I(x-1,y,z-1)],id[I(x,y,z-1)],id[I(x,y,z)],id[I(x-1,y,z)]);if(s!=(g[I(x,y,z+1)]<0))Q(id[I(x-1,y-1,z)],id[I(x,y-1,z)],id[I(x,y,z)],id[I(x-1,y,z)]);}
 glb(m.name,v,ix);}
void ground(){auto bump=[](F x,F y,F cx,F cy,F r){return ss(0,1,1-hypotf(x-cx,y-cy)/r);};auto H=[&](double x,double y){double h=170*sin(x/2300)*cos(y/1900)+90*sin(x/900+1.3)*sin(y/1100);h*=1-bump(x,y,0,0,2200);double A[3][4]={{-4200,3800,2600,-520},{4700,-3800,3000,520},{5000,5000,3400,950}};for(auto&a:A){double b=bump(x,y,a[0],a[1],a[2]);h=h*(1-b*.8)+a[3]*b;}double r=hypot(x,y);if(r>8300)h+=pow((min(r,10800.)-8300)/1500,2)*1500;return (F)h;};
 int N=100;F S0=22000;vector<Vx> v;vector<unsigned> ix;for(int i=0;i<=N;i++)for(int j=0;j<=N;j++){F x=-S0/2+S0*i/N,y=-S0/2+S0*j/N;Vx q{};q.p={x,y,H(x,y)};q.n=nrm({H(x-60,y)-H(x+60,y),H(x,y-60)-H(x,y+60),120});q.c={1,1,1};q.a=1;v.push_back(q);}
 for(int i=0;i<N;i++)for(int j=0;j<N;j++){unsigned a=i*(N+1)+j,b=a+N+1,c=b+1,d=a+1;for(unsigned k:{a,b,c,a,c,d})ix.push_back(k);}glb("Ground",v,ix);}
void grass(){mt19937 g(4);auto r=[&](F a,F b){return a+(b-a)*(g()%10000)/1e4f;};vector<Vx> v;vector<unsigned> ix;for(int k=0;k<15;k++){F a=r(0,6.28),x=r(-34,34),y=r(-34,34),h=r(26,58),w=r(1.9,3.1),ln=r(8,26);V s{cosf(a),sinf(a),0},d{-sinf(a),cosf(a),0};unsigned b=v.size();for(int i=0;i<=4;i++){F t=i/4.f;V c=V{x,y,-6}+d*(ln*t*t)+V{0,0,(h+6)*(t-.12f*t*t)};F ww=w*(1-t*t*.98f);for(int q=-1;q<2;q+=2){Vx o{};o.p=c+s*(ww*q);o.n={0,0,1};o.c=mx(V{.30,.42,.40},V{1,.96,.62},t);o.a=1;o.uv[0]=t;v.push_back(o);}}for(int i=0;i<4;i++){unsigned p=b+2*i;for(unsigned z:{p,p+1,p+3,p,p+3,p+2})ix.push_back(z);}}
 // two small meadow flowers per tuft are too many; one bud
 {V c{12,-9,40};unsigned b=v.size();for(int i=0;i<=5;i++){Vx o{};F a=i*1.2566f;o.p=i==5?c:c+V{5.5f*cosf(a),5.5f*sinf(a),2.2};o.n={0,0,1};o.c=i==5?V{1,.75,.25}:V{1,.93,.98};o.a=.5;o.uv[0]=.8;v.push_back(o);}for(int i=0;i<5;i++)for(unsigned z:{b+5,b+i,b+(i+1)%5})ix.push_back(z);}
 glb("Grass",v,ix);}
int main(int c,char**a){creatures();hunter();nature();for(auto&m:models)if(c<2||find(a+1,a+c,m.name)!=a+c)mesh(m);if(c<2||string(a[1])=="ground"){ground();grass();}}
