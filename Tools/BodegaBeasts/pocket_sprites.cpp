// Renders Wildspark's own sculpts down to pixel-art sprite sheets for Wildspark Pocket.
#define main sculpt_main
#include "sculpt.cpp"
#undef main
struct Img{int w,h;vector<unsigned char> p;Img(int W,int H):w(W),h(H),p(W*H*4,0){}unsigned char*at(int x,int y){return &p[(y*w+x)*4];}};
void png(const char*fn,Img&m){vector<unsigned char> raw;for(int y=0;y<m.h;y++){raw.push_back(0);raw.insert(raw.end(),m.at(0,y),m.at(0,y)+m.w*4);}
 static unsigned T[256];if(!T[1])for(int i=0;i<256;i++){unsigned c=i;for(int k=0;k<8;k++)c=c&1?0xEDB88320u^(c>>1):c>>1;T[i]=c;}
 ofstream f(fn,ios::binary);auto b4=[](unsigned v){string s;for(int i=3;i>=0;i--)s+=char(v>>(8*i));return s;};auto ch=[&](string t,string d){string z=t+d;unsigned c=~0u;for(unsigned char x:z)c=T[(c^x)&255]^(c>>8);f<<b4(d.size())<<z<<b4(~c);};
 f<<"\x89PNG\r\n\x1a\n";ch("IHDR",b4(m.w)+b4(m.h)+string("\x08\x06\0\0\0",5));string z="\x78\x01";size_t o=0;while(o<raw.size()){size_t n=min<size_t>(65535,raw.size()-o);z+=char(o+n==raw.size());z+=char(n&255);z+=char(n>>8);z+=char(~n&255);z+=char((~n>>8)&255);z.append((char*)&raw[o],n);o+=n;}unsigned a=1,b=0;for(auto x:raw){a=(a+x)%65521;b=(b+a)%65521;}z+=b4(b<<16|a);ch("IDAT",z);ch("IEND","");}
Model&get(string n){for(auto&m:models)if(m.name==n)return m;abort();}
typedef function<S(V,bool)> Pt; // point, want paint
S painted(Model&m,V p){S s=m.f(p);if(m.paint){F h=.4;V n=nrm(V{m.f(p+V{h,0,0}).d-m.f(p-V{h,0,0}).d,m.f(p+V{0,h,0}).d-m.f(p-V{0,h,0}).d,m.f(p+V{0,0,h}).d-m.f(p-V{0,0,h}).d});m.paint(s,p,n);}return s;}
// Orthographic pixel render: px = world cm per pixel, (cx,cy) = pixel of world origin
void render(Img&im,int X,int Y,int W,int H,Pt f,F psi,F tilt,F px,F cx,F cy,F bright=1){int ss_=3;psi*=3.14159265f/180;tilt*=3.14159265f/180;V fw{-cosf(tilt),0,-sinf(tilt)},r{0,-1,0},u{-sinf(tilt),0,cosf(tilt)},L=nrm(V{.62f,.42f,.75f});vector<F> cov(W*H);vector<int> idz(W*H);
 #pragma omp parallel for schedule(dynamic)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){V c;F a=0;F gl=0;for(int j=0;j<ss_;j++)for(int i=0;i<ss_;i++){V o=r*((x+(i+.5f)/ss_-cx)*px)+u*((cy-y-(j+.5f)/ss_)*px)-fw*260;F t=0;bool hit=false;V q;for(int k=0;k<110&&t<520;k++){q=rotZ(o+fw*t,-psi);F d=f(q,false).d;if(d<.25f){hit=true;break;}t+=max(.3f,d*.8f);}if(!hit)continue;
   S s=f(q,true);F h=.7f;V n=nrm(V{f(q+V{h,0,0},0).d-f(q-V{h,0,0},0).d,f(q+V{0,h,0},0).d-f(q-V{0,h,0},0).d,f(q+V{0,0,h},0).d-f(q-V{0,0,h},0).d});V nw=rotZ(n,psi);F l=dot(nw,L);F lv=l>.62f?1.28f:l>.12f?.95f:l>-.3f?.62f:.44f;V tint=l>.12f?V{1.04,1,.94}:V{.88,.92,1.2};if(s.glow>.05f){lv=1.25f;tint={1,1,1};}if(s.blink>.5f){lv=1.1f;tint={1,1,1};}c=c+s.c*tint*(lv*bright);a+=1;}
  if(a>=ss_*ss_*.42f){c=c*(1/a);unsigned char*o=im.at(X+x,Y+y);F v[3]={c.x,c.y,c.z};for(int k=0;k<3;k++){F g=powf(cl(v[k]),1/2.2f);int q=cl(roundf(g*20)/20)*255;o[k]=q;}o[3]=255;}}
 Img cp=im;for(int y=0;y<H;y++)for(int x=0;x<W;x++){if(cp.at(X+x,Y+y)[3])continue;bool e=false;int n[4][2]={{1,0},{-1,0},{0,1},{0,-1}};for(auto&d:n){int a=x+d[0],b=y+d[1];if(a>=0&&b>=0&&a<W&&b<H&&cp.at(X+a,Y+b)[3])e=true;}if(e){auto*o=im.at(X+x,Y+y);o[0]=30;o[1]=22;o[2]=46;o[3]=255;}}}
int main(){creatures();hunter();const char*N[5]={"Drumlo","Quillop","Skelter","Vesperoo","Monolo"};for(auto n:N)get(n).furAmp=0;
 // battle sheet: 5 x (front,back), 80 px
 {Img im(400,160);F sc[5]={2.75,2.95,2.75,3.1,5.0},oy[5]={41,38,44,41,41};for(int i=0;i<5;i++){Model&m=get(N[i]);Pt f=[&](V p,bool c){return c?painted(m,p):m.f(p);};render(im,i*80,0,80,80,f,38,12,sc[i],40,oy[i]);render(im,i*80,80,80,80,f,-142,16,sc[i]*.92f,40,oy[i]);}png("pocket/T_PocketBattlers.png",im);}
 // small followers: 5 rows, down/left/right/up, 32 px
 {Img im(128,160);F sc[5]={7.4,7.4,7.8,8.0,11.8},oy[5]={17,18,20,16,16};F ps[4]={0,90,-90,180};for(int i=0;i<5;i++){Model&m=get(N[i]);Pt f=[&](V p,bool c){return c?painted(m,p):m.f(p);};for(int d=0;d<4;d++)render(im,d*32,i*32,32,32,f,ps[d],32,sc[i],16,oy[i],1.15f);}png("pocket/T_PocketMinis.png",im);}
 // chibi walkers: rows = person, cols = dir*3 + frame, 24x32
 {Img im(288,128);Model&hd=get("Hunter_Head"),&bd=get("Hunter_Body"),&th=get("Hunter_Thigh"),&sh=get("Hunter_Shin"),&ua=get("Hunter_UpperArm"),&fa=get("Hunter_Forearm");
  struct Re{V jacket,hat,scarf,pants,hair;bool pack;};Re who[4]={{{.03,.42,.42},{.50,.07,.28},{.95,.26,.06},{.24,.16,.55},{.85,.70,.48},1},{{.45,.22,.50},{.12,.38,.20},{.90,.75,.25},{.28,.20,.15},{.75,.75,.80},0},{{.90,.55,.12},{.08,.25,.55},{.25,.75,.80},{.12,.18,.32},{.16,.07,.05},0},{{.35,.10,.10},{.22,.22,.26},{.45,.60,.30},{.18,.16,.20},{.55,.16,.05},0}};F ps[4]={0,90,-90,180};
  for(int w=0;w<4;w++)for(int d=0;d<4;d++)for(int k=0;k<3;k++){Re R=who[w];F sw=k==0?0:(k==1?.75f:-.75f);
   auto near=[](V a,V b){F la=len(a)+1e-4,lb=len(b);return len(a*(1/la)-b*(1/lb))<.30f;};
   Pt f=[&,sw,R](V p,bool c){auto g=[&](Model&m,V q){return c?painted(m,q):m.f(q);};auto re=[&](S s,V to){s.c=to*cl(.75f+.6f*len(s.c)*.3f,.7f,1.1f);return s;};S b=g(bd,p);if(!R.pack&&p.x<-13)b.d=max(b.d,(-11-p.x));if(c){V t{.022,.27,.27},ru{.62,.15,.035},v{.15,.085,.32};if(near(b.c,t))b=re(b,R.jacket);else if(near(b.c,ru))b=re(b,R.scarf);else if(near(b.c,v))b=re(b,R.pants);}
     F K=1.62f;V q=(p-V{0,0,50})*(1/K)+V{0,0,50};S h=g(hd,q);h.d*=K;if(c){if(near(h.c,{.30,.045,.17}))h=re(h,R.hat);else if(q.z<78&&near(h.c,{.62,.50,.36})&&h.blink<.4f&&!(q.x>5&&fabsf(q.y)<5&&q.z<69))h=re(h,R.hair);}S s=U(b,h);
     for(int e=-1;e<2;e+=2){V a=p-V{0,e*8.5f,0};a=rotY(a,e*sw*.75f);if(e<0)a.y=-a.y;V z=a*(1/1.0f);z.z*=1.55f;S t=g(th,z);t.d*=.62f;S u=g(sh,z-V{.8,0,-42});u.d*=.62f;if(c&&near(t.c,{.15,.085,.32}))t=re(t,R.pants);if(c&&near(u.c,{.15,.085,.32}))u=re(u,R.pants);s=U(s,U(t,u));
       V m=p-V{0,e*20.f,42};m=rotY(m,-e*sw*.9f);m=rotX(m,e*-.18f);if(e<0)m.y=-m.y;S x=g(ua,m);S y=g(fa,m-V{0,0,-26});if(c&&near(x.c,{.022,.27,.27}))x=re(x,R.jacket);if(c&&near(y.c,{.022,.27,.27}))y=re(y,R.jacket);s=U(s,U(x,y));}return s;};
   render(im,(d*3+k)*24,w*32,24,32,f,ps[d],20,6.1f,12,k?20.f:21.f,1.25f);}
  for(int w=0;w<4;w++)for(int k=0;k<9;k++){int d=k/3,y=w*32+(k%3?11:10),x=k*24;auto dot=[&](int a){for(int j=0;j<2;j++){auto*o=im.at(x+a,y+j);o[0]=34;o[1]=26;o[2]=52;o[3]=255;}};if(d==0){dot(10);dot(13);}if(d==1)dot(10);if(d==2)dot(13);}
  png("pocket/T_PocketWalkers.png",im);}
}
