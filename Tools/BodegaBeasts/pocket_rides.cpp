// Bodega Beasts rides: original low-poly models, flat facets, warm sun, soft shadow.
#include <cmath>
#include <cstdlib>
#include <vector>
#include <string>
#include <cstdio>
#include <algorithm>
#include <functional>
using namespace std; typedef float F; const F PI=3.14159265f;
struct V{F x,y,z; V operator+(V b)const{return{x+b.x,y+b.y,z+b.z};} V operator-(V b)const{return{x-b.x,y-b.y,z-b.z};} V operator*(F s)const{return{x*s,y*s,z*s};} V operator*(V b)const{return{x*b.x,y*b.y,z*b.z};}};
F dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} V cross(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};} V nrm(V a){F l=sqrt(dot(a,a));return a*(1/max(l,1e-9f));}
V rgb(int h){auto f=[](int c){return pow(c/255.f,2.2f);};return{f(h>>16&255),f(h>>8&255),f(h&255)};}
struct T{V a,b,c,k;F sp;}; typedef vector<V> R;
bool GLASS=true; float ROT=0; bool SLOT=true; // wheel turn, 0..1 of the way to the next spoke; slots make a solid hub show it
struct Mesh{vector<T> t; V k{1,1,1}; F sp=.15f;
 void col(int h,F s=.15f){k=rgb(h);sp=s;}
 void tri(V a,V b,V c){t.push_back({a,b,c,k,sp});} void quad(V a,V b,V c,V d){tri(a,b,c);tri(a,c,d);}
 void cap(const R&r){V m{0,0,0};for(V p:r)m=m+p;m=m*(1.f/r.size());for(size_t i=0;i<r.size();i++)tri(m,r[i],r[(i+1)%r.size()]);}
 void loft(const vector<R>&g){for(size_t j=0;j+1<g.size();j++)for(size_t i=0,n=g[j].size();i<n;i++)quad(g[j][i],g[j][(i+1)%n],g[j+1][(i+1)%n],g[j+1][i]);cap(g[0]);cap(g.back());}
 // chamfered block; the ends can pull in
 void block(F x0,F x1,F y0,F y1,F z0,F z1,F c){auto s=[&](F x,F in){F a=y0+in,b=y1-in,d=z0+in,e=z1-in;return R{{x,a+c,d},{x,b-c,d},{x,b,d+c},{x,b,e-c},{x,b-c,e},{x,a+c,e},{x,a,e-c},{x,a,d+c}};};loft({s(x0,c*.8f),s(x0+c,0),s(x1-c,0),s(x1,c*.8f)});}
 void tube(V a,V b,F r0,F r1=-1,int n=7){if(r1<0)r1=r0;V d=nrm(b-a),u=nrm(cross(d,fabs(d.y)<.9f?V{0,1,0}:V{1,0,0})),v=cross(d,u);R p,q;for(int i=0;i<n;i++){F t=2*PI*(i+.5f)/n;V o=u*cos(t)+v*sin(t);p.push_back(a+o*r0);q.push_back(b+o*r1);}loft({p,q});}
 void ball(V c,V r,int n=9,int m=6){vector<R>g;for(int j=0;j<=m;j++){F f=PI*(j+.03f)/(m+.06f);R q;for(int i=0;i<n;i++){F t=2*PI*(i+(j%2)*.5f)/n;q.push_back({c.x+r.x*sin(f)*cos(t),c.y+r.y*cos(f),c.z+r.z*sin(f)*sin(t)});}g.push_back(q);}loft(g);}
 // fat tire on a z axle, with rim and spokes
 void wheel(V c,F r,F w,int rim,int spk=5,F fat=.36f){int n=16;col(0x2c2a34,.25f);F h=r*fat;F pr[8][2]={{r-h,-w*.8f},{r-h*.5f,-w},{r-h*.12f,-w*.8f},{r,-w*.35f},{r,w*.35f},{r-h*.12f,w*.8f},{r-h*.5f,w},{r-h,w*.8f}};
  for(int i=0;i<n;i++)for(int j=0;j<8;j++){auto p=[&](int a,int b){F t=2*PI*(a-2*ROT)/n;return V{c.x+pr[b%8][0]*cos(t),c.y+pr[b%8][0]*sin(t),c.z+pr[b%8][1]};};if(j==3&&i%2)k=rgb(0x565466);else k=rgb(0x2c2a34);quad(p(i,j),p(i+1,j),p(i+1,j+1),p(i,j+1));}
  col(rim,.4f);if(spk>7){disc(c,r-h*.95f,w*.62f,12);col(0xf6f0e4,.5f);disc(c,(r-h)*.45f,w*.8f,8);if(SLOT){col(0x34323e,.1f);for(int i=0;i<4;i++){F t=PI*.5f*(i+.5f-ROT);V d{cos(t),sin(t),0};for(int q=-1;q<=1;q+=2)tube(c+d*((r-h)*.42f)+V{0,0,q*w*.72f},c+d*((r-h)*1.02f)+V{0,0,q*w*.72f},r*.085f,r*.13f,5);}}}else{for(int i=0;i<spk;i++){F t=2*PI*(i+.25f-ROT)/spk;tube(c,{c.x+(r-h)*cos(t),c.y+(r-h)*sin(t),c.z},w*.26f,w*.26f,5);}disc(c,r*.2f,w*.75f,8);for(int i=0;i<n;i++){F a=2*PI*i/n,b=2*PI*(i+1)/n,q=r-h*.98f;tube({c.x+q*cos(a),c.y+q*sin(a),c.z},{c.x+q*cos(b),c.y+q*sin(b),c.z},w*.4f,w*.4f,4);}}}
 void disc(V c,F r,F w,int n){tube({c.x,c.y,c.z-w},{c.x,c.y,c.z+w},r,r,n);}
 // panel laid on a quad a(bottom left) b(bottom right) c(top right) d(top left)
 void panel(V a,V b,V c,V d,F u0,F u1,F v0,F v1,F off){auto p=[&](F u,F v){V l=a+(b-a)*u,h=d+(c-d)*u;return l+(h-l)*v;};V n=nrm(cross(b-a,d-a));for(int s=-1;s<=1;s+=2){V o=n*(off*s);quad(p(u0,v0)+o,p(u1,v0)+o,p(u1,v1)+o,p(u0,v1)+o);}}
};
int PA=0,PB=0; int pc_(int a){return PA?PA:a;} int pd_(int a){return PA?PB:a;}
void car(Mesh&m,int paint,int dark,int roof,int kind){
 F z=.46f; m.col(paint,.45f); m.block(-1.02f,1.02f,.24f,.60f,-z,z,.09f); m.col(dark,.2f); m.block(-1.04f,1.04f,.17f,.33f,-z-.015f,z+.015f,.05f);
 m.col(paint,.45f); if(kind!=1)m.block(.36f,.99f,.54f,.66f,-z+.05f,z-.05f,.05f); m.block(-.98f,-.58f,.54f,.67f,-z+.05f,z-.05f,.05f);
 F x0=kind==1?-.96f:-.66f,x1=.44f,t0=kind==1?-.86f:-.46f,t1=.10f,y0=.60f,y1=1.0f,zb=.42f,zt=.33f;
 V A{x0,y0,zb},B{x1,y0,zb},C{t1,y1,zt},D{t0,y1,zt},A2{x0,y0,-zb},B2{x1,y0,-zb},C2{t1,y1,-zt},D2{t0,y1,-zt};
 m.col(roof,.4f); m.quad(A,B,C,D);m.quad(A2,B2,C2,D2);m.quad(D,C,C2,D2);m.quad(B,B2,C2,C);m.quad(A,A2,D2,D); m.block(t0-.02f,t1+.02f,.97f,1.04f,-zt-.02f,zt+.02f,.03f);
 m.col(0x5cb4d8,.9f); for(int s=0;s<2;s++){V a=s?A2:A,b=s?B2:B,c=s?C2:C,d=s?D2:D;m.panel(a,b,c,d,.07f,.50f,.14f,.84f,.012f);m.panel(a,b,c,d,.56f,.90f,.14f,.84f,.012f);}
 m.col(0x7ccce8,.9f); m.panel(B,B2,C2,C,.08f,.92f,.12f,.88f,.012f); m.panel(A,A2,D2,D,.10f,.90f,.2f,.84f,.012f);
 m.col(0xe8e4dc,.6f); m.block(.98f,1.065f,.25f,.35f,-z+.05f,z-.05f,.03f); m.block(-1.065f,-.98f,.25f,.35f,-z+.05f,z-.05f,.03f); for(int s=-1;s<=1;s+=2){m.block(-.96f,.96f,.40f,.44f,s*(z+.005f)-.01f,s*(z+.005f)+.01f,.004f);
  m.col(0xfff0b0,.9f);m.ball({1.0f,.48f,s*.31f},{.06f,.085f,.10f},8,5);m.col(0xe83c34,.6f);m.block(-1.05f,-.98f,.42f,.54f,s*.32f-.09f,s*.32f+.09f,.02f);m.col(dark,.2f);m.block(.24f,.34f,.64f,.72f,s*.50f-.05f,s*.50f+.05f,.02f);m.col(0xe8e4dc,.6f);}
 m.col(0x2c2a34,.2f); m.block(1.0f,1.045f,.40f,.55f,-.17f,.17f,.02f);
 for(int s=-1;s<=1;s+=2)for(F x:{-.60f,.62f}){m.col(0x1c1a24,.0f);m.disc({x,.25f,s*.40f},.285f,.075f,14);m.wheel({x,.215f,s*.43f},.23f,.09f,0xb8bcc8,9);}
 if(kind==1){m.col(0x3a3844,.3f);for(F x:{-.7f,-.35f,0.f})m.tube({x,1.09f,-.32f},{x,1.09f,.32f},.02f);for(int s=-1;s<=1;s+=2)m.tube({-.8f,1.09f,s*.3f},{.08f,1.09f,s*.3f},.022f);m.col(0xc88848);m.block(-.68f,-.30f,1.10f,1.30f,-.2f,.2f,.03f);}
}
void bars(Mesh&m,V top,F w,F back){m.col(0xb8bcc8,.5f);m.tube({top.x,top.y,-w*.55f},{top.x,top.y,w*.55f},.026f);for(int s=-1;s<=1;s+=2){m.tube({top.x,top.y,s*w*.55f},{top.x-back,top.y+.05f,s*w},.026f);m.col(0x2c2a34,.2f);m.tube({top.x-back*.8f,top.y+.045f,s*w*.88f},{top.x-back*1.7f,top.y+.03f,s*w*1.16f},.042f,.042f,6);m.col(0xb8bcc8,.5f);}}
void bike(Mesh&m){ V r{-.52f,.31f,0},f{.56f,.31f,0},bb{-.04f,.31f,0},st{-.20f,.80f,0},hd{.38f,.84f,0},hb{.42f,.68f,0};
 m.wheel(r,.31f,.055f,0xf2e8d0,6,.28f);m.wheel(f,.31f,.055f,0xf2e8d0,6,.28f);
 m.col(pc_(0xf04848),.55f);m.tube(bb,st,.045f);m.tube(st+V{.02f,-.06f,0},hd,.045f);m.tube(bb,hb,.055f);for(int s=-1;s<=1;s+=2){V z{0,0,s*.075f};m.tube(r+z,bb+z*.6f,.026f);m.tube(r+z,st+z*.4f+V{.01f,-.08f,0},.026f);m.col(0xf8c048,.5f);m.tube(f+z,hb+z*.7f,.032f);m.col(0xf04848,.55f);}
 m.col(0xf8c048,.5f);m.tube(hb+V{.01f,-.04f,0},hd+V{-.02f,.10f,0},.05f);m.col(0x2c2a34,.3f);m.tube(st,st+V{-.03f,.10f,0},.028f);m.block(-.42f,-.06f,.88f,.98f,-.10f,.10f,.04f);
 bars(m,{.36f,1.02f,0},.27f,.05f);
 m.col(0xb8bcc8,.5f);m.disc(bb,.11f,.05f,10);m.tube(bb+V{0,0,.07f},bb+V{.12f,-.12f,.10f},.02f);m.tube(bb+V{0,0,-.07f},bb+V{-.12f,.12f,-.10f},.02f);m.col(0x2c2a34);m.block(.05f,.20f,.15f,.21f,.09f,.21f,.015f);m.block(-.20f,-.05f,.40f,.46f,-.21f,-.09f,.015f);
 m.col(0xc88848,.1f);m.block(.52f,.80f,.74f,.95f,-.16f,.16f,.03f);m.col(0x8a5230);m.block(.545f,.775f,.94f,.955f,-.13f,.13f,.004f);m.col(0xfff0b0,.9f);m.ball({.83f,.83f,0},{.04f,.055f,.055f},8,5);
 m.col(0xe83c34,.6f);m.ball({-.44f,.80f,0},{.04f,.045f,.045f},7,4);}
void moped(Mesh&m){ V r{-.52f,.245f,0},f{.60f,.245f,0};m.wheel(r,.25f,.085f,0xe8e4dc,9,.42f);m.wheel(f,.25f,.08f,0xe8e4dc,9,.42f);
 int P=pc_(0x28b0a0);auto s=[&](F x,F a,F b,F z){F c=z*.45f;return R{{x,a+c,-z},{x,b-c,-z},{x,b,-z+c},{x,b,z-c},{x,b-c,z},{x,a+c,z},{x,a,z-c},{x,a,-z+c}};};
 m.col(P,.55f);m.loft({s(-.90f,.42f,.56f,.09f),s(-.78f,.36f,.68f,.18f),s(-.45f,.32f,.74f,.21f),s(-.16f,.26f,.70f,.18f),s(-.08f,.24f,.40f,.16f)});m.block(-.14f,.36f,.20f,.31f,-.17f,.17f,.035f);
 m.col(pd_(0x1c8478),.3f);m.block(-.10f,.32f,.30f,.325f,-.13f,.13f,.006f);
 m.col(P,.55f);m.quad({.30f,.22f,-.19f},{.30f,.22f,.19f},{.44f,.86f,.15f},{.44f,.86f,-.15f});m.loft({R{{.28f,.22f,-.19f},{.28f,.22f,.19f},{.37f,.22f,.16f},{.37f,.22f,-.16f}},R{{.36f,.62f,-.20f},{.36f,.62f,.20f},{.48f,.62f,.12f},{.48f,.62f,-.12f}},R{{.40f,.92f,-.11f},{.40f,.92f,.11f},{.52f,.92f,.08f},{.52f,.92f,-.08f}}});
 for(int q=0;q<5;q++){F a=PI*(.12f+q*.17f),b=a+PI*.17f;m.quad({f.x+.30f*cos(a),f.y+.30f*sin(a),-.12f},{f.x+.30f*cos(b),f.y+.30f*sin(b),-.12f},{f.x+.30f*cos(b),f.y+.30f*sin(b),.12f},{f.x+.30f*cos(a),f.y+.30f*sin(a),.12f});}
 m.col(0xb8bcc8,.5f);for(int q=-1;q<=1;q+=2)m.tube(f+V{0,0,q*.11f},{.47f,.62f,q*.09f},.028f);bars(m,{.44f,.98f,0},.27f,.06f);
 m.col(0xf6f0e4,.5f);m.tube({.46f,.86f,0},{.57f,.85f,0},.105f,.115f,10);m.col(0xfff0b0,.9f);m.ball({.58f,.85f,0},{.035f,.09f,.09f},9,5);m.col(0x9ce0f0,.9f);m.quad({.50f,.96f,-.14f},{.50f,.96f,.14f},{.42f,1.22f,.11f},{.42f,1.22f,-.11f});
 m.col(0x6a4030,.3f);m.block(-.62f,-.10f,.70f,.81f,-.15f,.15f,.045f);m.col(0xf8c048,.3f);m.block(-1.02f,-.68f,.72f,1.02f,-.19f,.19f,.045f);m.col(0xe08a28,.3f);m.block(-1.03f,-.67f,.90f,.93f,-.195f,.195f,.01f);m.col(0xe83c34,.6f);m.ball({-.92f,.52f,0},{.05f,.05f,.08f},7,4);
 m.col(0xb8bcc8,.6f);m.tube({-.20f,.22f,.2f},{-.86f,.27f,.2f},.04f,.055f);}
R hull(F x,F w,F y0,F y1,F keel){return{{x,y1,-w},{x,(y0+y1)*.5f,-w*.92f},{x,y0,-w*keel},{x,y0,w*keel},{x,(y0+y1)*.5f,w*.92f},{x,y1,w}};}
void boat(Mesh&m){ m.col(pc_(0xd86038),.45f);m.loft({hull(-.92f,.36f,.04f,.40f,.6f),hull(-.30f,.42f,.0f,.40f,.6f),hull(.35f,.38f,.0f,.44f,.45f),hull(.80f,.20f,.08f,.50f,.25f),hull(1.12f,.03f,.30f,.56f,.2f)});
 m.col(0xfff4dc,.4f);m.loft({hull(-.94f,.385f,.33f,.43f,1),hull(-.30f,.445f,.33f,.43f,1),hull(.35f,.40f,.37f,.47f,1),hull(.80f,.22f,.42f,.53f,1),hull(1.14f,.035f,.50f,.59f,1)});
 m.col(0xb87840,.2f);m.block(-.84f,.12f,.42f,.445f,-.34f,.34f,.008f);m.col(0x8a5230,.2f);for(F z:{-.17f,0.f,.17f})m.block(-.84f,.12f,.444f,.450f,z-.008f,z+.008f,.002f);
 m.col(0x28889c,.3f);m.block(-.62f,-.36f,.44f,.60f,-.28f,.28f,.04f);m.block(-.66f,-.58f,.56f,.80f,-.28f,.28f,.03f);
 m.col(0xfff4dc,.4f);m.block(.16f,.34f,.44f,.62f,-.30f,.30f,.04f);if(GLASS){m.col(0x8cd8f0,.9f);m.quad({.34f,.60f,-.32f},{.34f,.60f,.32f},{.16f,.92f,.27f},{.16f,.92f,-.27f});}m.col(0xb8bcc8,.6f);if(!GLASS)for(int s=-1;s<=1;s+=2)m.tube({.34f,.60f,s*.32f},{.16f,.92f,s*.27f},.022f);m.tube({.16f,.92f,-.27f},{.16f,.92f,.27f},.022f);
 {V c{-.02f,.76f,0},ax=nrm({-.94f,.35f,0}),u=nrm(V{.35f,.94f,0});m.col(0xb8bcc8,.5f);m.tube({.20f,.56f,0},c,.03f);m.col(0x2c2a34,.3f); // the steering wheel, on a column out of the dash
  for(int i=0;i<12;i++){F a=2*PI*i/12,b=2*PI*(i+1)/12;auto q=[&](F t){return c+u*(.13f*cos(t))+V{0,0,.17f*sin(t)};};m.tube(q(a),q(b),.03f,.03f,6);}for(int i=0;i<3;i++){F a=2*PI*i/3+PI;m.tube(c,c+u*(.13f*cos(a))+V{0,0,.17f*sin(a)},.018f,.018f,5);}m.col(0xf04848,.5f);m.ball(c+ax*.01f,{.045f,.045f,.045f},7,4);}
 m.col(0x3a3844,.4f);m.block(-1.14f,-.90f,.40f,.74f,-.12f,.12f,.05f);m.col(0xf04848,.4f);m.block(-1.15f,-.89f,.60f,.65f,-.125f,.125f,.01f);m.col(0x3a3844,.4f);m.tube({-1.03f,.42f,0},{-1.03f,.0f,0},.05f);
 m.col(0xf8c048,.4f);m.tube({-.80f,.44f,-.3f},{-.80f,1.12f,-.3f},.018f);m.quad({-.80f,.90f,-.3f},{-.80f,1.12f,-.3f},{-1.10f,1.08f,-.3f},{-1.08f,.90f,-.3f});
 for(int i=0;i<10;i++){F a=2*PI*i/10,b=2*PI*(i+1)/10;m.col(i%3?0xfff4dc:0xf04848,.2f);m.tube({.55f+.13f*cos(a),.56f+.02f*cos(a),.13f*sin(a)},{.55f+.13f*cos(b),.56f+.02f*cos(b),.13f*sin(b)},.035f,.035f,5);}}
void plane(Mesh&m){SLOT=false; auto s=[&](F x,F y,F h,F w){R r;for(int i=0;i<9;i++){F t=2*PI*(i+.5f)/9;r.push_back({x,y+h*sin(t),w*cos(t)});}return r;};
 m.col(0xfff0d8,.45f);m.loft({s(-1.05f,.58f,.04f,.03f),s(-.70f,.54f,.12f,.09f),s(-.20f,.50f,.21f,.18f),s(.35f,.49f,.23f,.20f),s(.70f,.49f,.20f,.19f)});m.col(0xf08030,.5f);m.loft({s(.68f,.49f,.215f,.205f),s(.86f,.49f,.19f,.18f)});m.col(0x3a3844,.4f);m.loft({s(.86f,.49f,.10f,.10f),s(1.02f,.49f,.02f,.02f)});
 auto wing=[&](F x0,F x1,F y,F z0,F z1,F tp,F th,F dih){for(int q=-1;q<=1;q+=2){auto w=[&](F z,F a,F b,F yy,F h){return R{{a,yy,q*z},{(a+b)*.5f+.05f,yy+h,q*z},{b,yy,q*z},{(a+b)*.5f+.05f,yy-h*.5f,q*z}};};m.loft({w(z0,x0,x1,y,th),w(z1,x0+tp,x1-tp*.6f,y+dih,th*.6f)});}};
 m.col(pc_(0x3c90d8),.45f);wing(-.12f,.38f,.44f,.12f,.92f,.08f,.055f,.08f);m.col(0xf8c048,.45f);wing(-.02f,.31f,.525f,.93f,1.10f,.05f,.04f,.02f);m.col(pc_(0x3c90d8),.45f);wing(-1.06f,-.76f,.60f,.03f,.42f,.07f,.03f,.0f);
 m.loft({R{{-1.10f,.60f,-.03f},{-.72f,.60f,-.03f},{-.72f,.60f,.03f},{-1.10f,.60f,.03f}},R{{-1.16f,1.02f,-.015f},{-.98f,1.02f,-.015f},{-.98f,1.02f,.015f},{-1.16f,1.02f,.015f}}});m.col(0xf8c048,.45f);m.block(-1.17f,-.965f,.94f,1.03f,-.025f,.025f,.006f);
 m.col(0x7cd0ec,.95f);m.ball({.14f,.70f,0},{.30f,.17f,.14f},9,6);m.col(0x3a3844,.3f);m.tube({.96f,.14f,0},{.96f,.84f,0},.03f,.03f,5);m.tube({.96f,.49f,-.35f},{.96f,.49f,.35f},.03f,.03f,5);
 for(int q=-1;q<=1;q+=2){m.col(0xb8bcc8,.5f);m.tube({.30f,.36f,q*.15f},{.36f,.12f,q*.30f},.03f);m.wheel({.36f,.11f,q*.32f},.12f,.05f,0xe8e4dc,9,.4f);}}
void sail(Mesh&m,int hc,int sc){ m.col(hc,.4f);m.loft({hull(-.80f,.24f,.05f,.30f,.6f),hull(-.2f,.30f,.0f,.28f,.5f),hull(.45f,.20f,.02f,.32f,.4f),hull(.98f,.02f,.20f,.40f,.2f)});m.col(0xfff4dc,.3f);m.loft({hull(-.82f,.26f,.25f,.33f,1),hull(-.2f,.32f,.23f,.31f,1),hull(.45f,.22f,.27f,.35f,1),hull(1.0f,.025f,.36f,.43f,1)});m.col(0xb87840);m.block(-.7f,.4f,.30f,.325f,-.2f,.2f,.006f);m.block(-.35f,.05f,.3f,.44f,-.15f,.15f,.03f);
 m.col(0x8a5230);m.tube({.12f,.3f,0},{.12f,1.72f,0},.028f);m.tube({.12f,.52f,0},{-.72f,.50f,.08f},.022f);
 for(int i=0;i<4;i++){F a=.56f+i*.27f,b=a+.27f;auto w=[&](F y){return .80f*(1-(y-.56f)/1.1f);};m.col(i%2?0xfff4dc:sc,.15f);V p{.10f,a,0},q{.10f,b,0},r{.10f-w(b)*.5f,b,.10f*w(b)},s{.10f-w(a)*.5f,a,.10f*w(a)},t{.10f-w(b),b,.04f},u{.10f-w(a),a,.04f};m.quad(p,q,r,s);m.quad(s,r,t,u);}
 m.col(0xfff4dc,.15f);m.tri({.18f,1.5f,0},{.90f,.48f,0},{.34f,.52f,.13f});m.tri({.18f,1.5f,0},{.34f,.52f,.13f},{.18f,.56f,0});m.col(0xf04848);m.tri({.12f,1.72f,0},{.12f,1.60f,0},{-.12f,1.66f,.02f});}
// ---------------------------------------------------------------- render
struct Img{int w,h;vector<F>p;Img(int a,int b):w(a),h(b),p(a*b*4,0.f){}};
void raster(const vector<V>&s,int W,int H,function<void(int,int,F,int)>f){for(size_t i=0;i<s.size();i+=3){V a=s[i],b=s[i+1],c=s[i+2];F d=(b.x-a.x)*(c.y-a.y)-(c.x-a.x)*(b.y-a.y);if(fabs(d)<1e-9f)continue;int x0=max(0.f,floor(min({a.x,b.x,c.x}))),x1=min(W-1.f,ceil(max({a.x,b.x,c.x}))),y0=max(0.f,floor(min({a.y,b.y,c.y}))),y1=min(H-1.f,ceil(max({a.y,b.y,c.y})));
 for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){F px=x+.5f,py=y+.5f,u=((px-a.x)*(c.y-a.y)-(c.x-a.x)*(py-a.y))/d,v=((b.x-a.x)*(py-a.y)-(px-a.x)*(b.y-a.y))/d;if(u<0||v<0||u+v>1)continue;f(x,y,a.z+(b.z-a.z)*u+(c.z-a.z)*v,i/3);}}}
void render(const Mesh&m,Img&I,int ox,int oy,int cw,int ch,F yaw,F pit,F scale,F base,bool ground){const int S=4;int W=cw*S,H=ch*S;F cy=cos(yaw),sy=sin(yaw),cp=cos(pit),sp=sin(pit);
 auto view=[&](V p){V q{p.x*cy+p.z*sy,p.y,-p.x*sy+p.z*cy};return V{q.x,q.y*cp-q.z*sp,q.y*sp+q.z*cp};};vector<V>v;F lo=1e9;for(auto&t:m.t)for(V p:{t.a,t.b,t.c}){V q=view(p);v.push_back(q);lo=min(lo,q.y);}
 F sc=scale*S;auto scr=[&](V q){return V{W*.5f+q.x*sc,base*S-(q.y-lo)*sc,q.z};};
 V L=nrm({-.48f,.80f,.52f}),lu=nrm(cross({0,1,0},L)),lv=cross(L,lu);const int N=700;F ls=N/4.2f;auto lit=[&](V q){return V{N*.5f+dot(q,lu)*ls,N*.5f+dot(q-V{0,.4f,0},lv)*ls,dot(q,L)};};
 vector<F>sm(N*N,-1e9f);vector<V>l,s;for(V q:v){l.push_back(lit(q));s.push_back(scr(q));}raster(l,N,N,[&](int x,int y,F z,int){F&q=sm[y*N+x];q=max(q,z);});
 auto shade=[&](V q,F bias){V p=lit(q);F t=0;for(int a=-1;a<=1;a++)for(int b=-1;b<=1;b++){int x=p.x+a*2.2f,y=p.y+b*2.2f;if(x>=0&&y>=0&&x<N&&y<N&&sm[y*N+x]>p.z+bias)t++;}return 1-t/9;};
 vector<F>zb(W*H,-1e9f);vector<int>id(W*H,-1);raster(s,W,H,[&](int x,int y,F z,int i){F&q=zb[y*W+x];if(z>q){q=z;id[y*W+x]=i;}});
 vector<V>nn(m.t.size());for(size_t i=0;i<nn.size();i++){V n=nrm(cross(v[i*3+1]-v[i*3],v[i*3+2]-v[i*3]));nn[i]=n.z<0?n*-1:n;}
 V up=nrm({0,cp,sp}),hv=nrm(L+V{0,0,1});
 #pragma omp parallel for
 for(int y=0;y<ch;y++)for(int x=0;x<cw;x++){V c{0,0,0};F al=0;for(int j=0;j<S;j++)for(int i=0;i<S;i++){int X=x*S+i,Y=y*S+j,k=id[Y*W+X];V q{(X+.5f-W*.5f)/sc,(base*S-Y-.5f)/sc+lo,0};
   if(k<0){if(ground&&sp>.05f){q.z=-(q.y)*cp/sp;/* y' = -z*sp on the ground plane */V w{q.x,q.y,-q.y/sp*cp};F sh=(1-shade(w,.02f))*min(1.f,min(min(x,cw-1-x)/34.f,(ch-1-y)/10.f));al+=sh*.34f;c=c+V{.02f,.02f,.06f}*(sh*.34f);}continue;}
   q.z=zb[Y*W+X];V n=nn[k];F nl=max(0.f,dot(n,L)),sh=nl>0?shade(q,.05f):0,sky=.5f+.5f*dot(n,up),hgt=min(1.f,max(0.f,dot(q,up)/1.1f));
   V li=V{1.52f,1.30f,.98f}*(nl*sh)+V{.34f,.42f,.62f}*(.35f+.75f*sky)+V{.20f,.12f,.06f}*(1-sky);li=li*(.80f+.22f*hgt);const T&t=m.t[k];V o=t.k*li;F h=pow(max(0.f,dot(n,hv)),26.f)*t.sp*sh;o=o+V{1,.93f,.8f}*(h*.8f)+V{.5f,.65f,.85f}*(t.sp*.10f*pow(1-max(0.f,n.z),3.f));
   o={o.x/(1+o.x*.12f),o.y/(1+o.y*.12f),o.z/(1+o.z*.12f)};c=c+o;al+=1;}
  al/=S*S;c=c*(1.f/(S*S));if(al<=.004f)continue;F*o=&I.p[((oy+y)*I.w+ox+x)*4];o[0]=c.x/al;o[1]=c.y/al;o[2]=c.z/al;o[3]=al;}
 // thin dark rim so shapes stay readable on busy ground
 vector<F>a(cw*ch);for(int y=0;y<ch;y++)for(int x=0;x<cw;x++)a[y*cw+x]=I.p[((oy+y)*I.w+ox+x)*4+3];
 for(int y=0;y<ch;y++)for(int x=0;x<cw;x++){F mx=0;for(int j=-2;j<=2;j++)for(int i=-2;i<=2;i++)if(i*i+j*j<=5&&x+i>=0&&y+j>=0&&x+i<cw&&y+j<ch){F q=a[(y+j)*cw+x+i];if(q>.6f)mx=max(mx,q);}F*o=&I.p[((oy+y)*I.w+ox+x)*4];F q=a[y*cw+x],r=mx*.62f*(q>.6f?0:1);if(r>q){V d{.018f,.014f,.03f};F u=q/r;o[0]=o[0]*u+d.x*(1-u);o[1]=o[1]*u+d.y*(1-u);o[2]=o[2]*u+d.z*(1-u);o[3]=r;}else if(q>.6f&&q<1){o[3]=max(q,.62f);}}
}
void save(string n,Img&I){string c="ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgba -s "+to_string(I.w)+"x"+to_string(I.h)+" -i - "+n;FILE*f=popen(c.c_str(),"w");vector<unsigned char>b(I.w*I.h*4);for(size_t i=0;i<b.size();i++)b[i]=min(255.f,max(0.f,(i%4==3?I.p[i]:pow(max(0.f,I.p[i]),1/2.2f))*255+.5f));fwrite(b.data(),1,b.size(),f);pclose(f);}
int main(){const int C=240;Img I(C*12,C*10);int pv[6][2]={{0,0},{0xe83c4c,0x7a1c2c},{0x3878e8,0x1c3c80},{0x38b060,0x1c5c38},{0xff62b0,0x98286c},{0x3c3a4c,0x201e2c}};F yw[4]={-PI/2,PI+.24f,-.24f,PI/2};void(*mk[5])(Mesh&)={bike,moped,[](Mesh&m){car(m,pc_(0x9a50e0),pd_(0x4a2a86),0xf4ecff,0);},boat,plane};F sc[5]={98,98,99,98,97},ba[5]={218,221,219,236,232};
 // where the hands go, in the game's 48-unit cells: ride, facing, then x y of the +z and -z grip
 {FILE*g=fopen("pocket/grips.txt","w");V gp[5]={{.2975f,1.057f,.275f},{.365f,1.017f,.275f},{},{-.04f,.745f,.165f},{}};for(int k:{0,1,3}){Mesh m;mk[k](m);for(int d=0;d<4;d++){F yaw=(k<3&&(d==1||d==2)?(d==1?PI:0.f):yw[d]),pit=.42f,cy=cos(yaw),sy=sin(yaw),cp=cos(pit),sp=sin(pit);
   auto view=[&](V p){V q{p.x*cy+p.z*sy,p.y,-p.x*sy+p.z*cy};return V{q.x,q.y*cp-q.z*sp,q.y*sp+q.z*cp};};F lo=1e9;for(auto&t:m.t)for(V p:{t.a,t.b,t.c})lo=min(lo,view(p).y);fprintf(g,"%d %d",k,d);for(int s=1;s>-2;s-=2){V q=view({gp[k].x,gp[k].y,gp[k].z*s});fprintf(g," %.2f %.2f",(C*.5f+q.x*sc[k])/5,(ba[k]-(q.y-lo)*sc[k])/5);}fprintf(g,"\n");}}fclose(g);}
 for(int q=0;q<6;q++)for(int k=0;k<5;k++){PA=pv[q][0];PB=pv[q][1];SLOT=true;for(int d=0;d<4;d++){GLASS=d>0;Mesh m;mk[k](m);GLASS=true;render(m,I,(d+q%3*4)*C,(k+q/3*5)*C,C,C,(k<3&&(d==1||d==2)?(d==1?PI:0.f):yw[d]),k==4?.62f:.42f,sc[k],ba[k],k<3);}}save("pocket/T_PocketRides.png",I);
 // three more wheel positions for everything that rolls: cell = ((turn*6+paint)*3+ride)*4+facing, sixteen to a row
 {Img Z(C*16,C*14);SLOT=true;for(int f=0;f<3;f++)for(int q=0;q<6;q++)for(int k=0;k<3;k++){PA=pv[q][0];PB=pv[q][1];ROT=(f+1)*.25f;Mesh m;mk[k](m);for(int d=0;d<4;d++){int n=((f*6+q)*3+k)*4+d;render(m,Z,n%16*C,n/16*C,C,C,d==1?PI:d==2?0.f:yw[d],.42f,sc[k],ba[k],true);}}ROT=0;save("pocket/T_PocketSpin.png",Z);}
 PA=0;
 if(getenv("PARKED")){Img P(C*4,C*2);int pc[4][4]={{0xe84850,0x7a2430,0xf6e8dc,0},{0x3c80d8,0x20407c,0x3c80d8,1},{0xf0e4c8,0x8a7058,0xc85c3c,0},{0x34a878,0x1c5c48,0x34a878,1}};
 for(int k=0;k<4;k++){Mesh m;car(m,pc[k][0],pc[k][1],pc[k][2],pc[k][3]);render(m,P,k*C,0,C,C,k%2?0.f:PI,.42f,99,230,true);}
 int sc2[3][2]={{0xe84850,0xf8b048},{0x3c80d8,0x68d0c8},{0x34a878,0xf47890}};for(int k=0;k<3;k++){Mesh m;sail(m,sc2[k][0],sc2[k][1]);render(m,P,k*C,C,C,C,k%2?PI+.35f:-.35f,.30f,112,226,false);}save("/tmp/wsp/parked.png",P);}}
