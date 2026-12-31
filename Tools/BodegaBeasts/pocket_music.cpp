// Original soundtrack and sound effects for Wildspark Pocket: hip-hop, R&B, pop and jazz, all synthesised here.
#include <bits/stdc++.h>
using namespace std; const int SR=32000; const double TAU=6.283185307179586;
struct Buf{vector<float>L,R;Buf(size_t n=0):L(n),R(n){}};
double mf(double m){return 440*pow(2,(m-69)/12);}
struct Song{double bpm;int bars;double swing;int div;size_t N;Buf dry,wet;mt19937 g{7};bool loop=true;vector<double>duck;
 Song(double b,int n,double sw=.5,int dv=4,double secs=0):bpm(b),bars(n),swing(sw),div(dv){N=secs?secs*SR:llround(n*4*60./b*SR);dry=Buf(N);wet=Buf(N);if(secs)loop=false;}
 double rnd(double a=-1,double b=1){return uniform_real_distribution<double>(a,b)(g);}
 double T(double beat){double u=beat*div/2,f=floor(u),r=u-f;r=r<.5?r*2*swing:swing+(r-.5)*2*(1-swing);return (f+r)*2/div*60/bpm;}
 void put(long i,double v,double pan,double send){if(i<0)return;if(loop)i%=N;else if(i>=(long)N)return;double l=v*sqrt(.5*(1-pan))*1.414,r=v*sqrt(.5*(1+pan))*1.414;dry.L[i]+=l;dry.R[i]+=r;wet.L[i]+=l*send;wet.R[i]+=r*send;}
 // --- drums
 void kick(double b,double v=1,double len=.28,double f0=48){long a=T(b)*SR;double p=0;for(int i=0;i<(len*2)*SR;i++){double t=i/(double)SR,f=f0+130*exp(-t*38);p+=TAU*f/SR;put(a+i,v*.62*(tanh(1.6*sin(p)*exp(-t/len*2.2))+.25*exp(-t*500)*rnd()),0,.02);}if(loop)duck.push_back(T(b));}
 void sub(double b,double m,double beats,double v=1,double slide=0){long a=T(b)*SR;double d=beats*60/bpm,p=0;for(int i=0;i<d*SR;i++){double t=i/(double)SR,f=mf(m+slide*min(1.,t/d*1.5))*(1+1.2*exp(-t*45));p+=TAU*f/SR;put(a+i,v*.40*tanh(2.1*sin(p)*exp(-t*1.1))*min(1.,(d-t)*40)*min(1.,t*400),0,0);}}
 void noise(double at,double v,double dec,double hp,double lp,double pan,double send,double att=0){long a=at*SR;double x1=0,y1=0,z=0,ah=exp(-TAU*hp/SR),al=1-exp(-TAU*lp/SR);for(int i=0;i<dec*7*SR;i++){double t=i/(double)SR,x=rnd();y1=ah*(y1+x-x1);x1=x;z+=al*(y1-z);put(a+i,v*z*exp(-t/dec)*(att?min(1.,t/att):1),pan,send);}}
 void snare(double b,double v=1,double tone=190,double dec=.075,double send=.16){double at=T(b);noise(at,v*.5,dec,900,9000,.04,send);noise(at,v*.22,dec*.35,3000,14000,0,.05);long a=at*SR;for(int i=0;i<.14*SR;i++){double t=i/(double)SR;put(a+i,v*.34*sin(TAU*tone*t*(1+.25*exp(-t*60)))*exp(-t*28),0,.05);}}
 void clap(double b,double v=1){double at=T(b);for(double o:{0.,.011,.021})noise(at+o,v*.33,.008,900,4200,-.08,.12);noise(at+.03,v*.42,.07,900,4600,.08,.3);}
 void rim(double b,double v=1){long a=T(b)*SR;for(int i=0;i<.06*SR;i++){double t=i/(double)SR;put(a+i,v*.35*(sin(TAU*1720*t)+.6*sin(TAU*860*t))*exp(-t*120),.25,.12);}}
 void hat(double b,double v=1,bool open=false,double pan=.22){noise(T(b),v*(open?.13:.17),open?.09:.018,7000,15000,pan,.02);}
 void ride(double b,double v=1){long a=T(b)*SR;static const double fr[6]={3130,4210,5370,6810,7920,9430};for(int i=0;i<.7*SR;i++){double t=i/(double)SR,s=0;for(int k=0;k<6;k++)s+=sin(TAU*fr[k]*t+3*sin(TAU*fr[(k+2)%6]*.37*t));put(a+i,v*.018*s*(exp(-t*5)+1.6*exp(-t*70)),-.3,.06);}}
 void crash(double b,double v=1){noise(T(b),v*.3,.45,3500,14000,-.2,.25);}
 void brush(double b,double v=1){noise(T(b),v*.16,.05,1800,8000,.1,.12,.012);}
 void scratch(double b,double v=1,int k=0){long a=T(b)*SR;double d=k?.24:.15,p=0,z=0;for(int i=0;i<d*SR;i++){double t=i/(double)SR,u=t/d,f=k?500+1500*sin(u*9.4)*sin(u*9.4):400+1900*sin(u*3.14159);p+=TAU*f/SR;double x=.55*(fmod(p/TAU,1)*2-1)+.6*rnd();z+=min(.8,f/3500)*(x-z);put(a+i,v*.3*z*min(1.,t*300)*min(1.,(d-t)*200)*(fabs(sin(u*(k?18.8:6.3)))>.2),.3,.08);}}
 // --- pitched voices
 template<class F>void voice(double b,double m,double beats,double v,double pan,double send,double rel,F f){long a=T(b)*SR;double d=beats*60/bpm;for(int i=0;i<(d+rel)*SR;i++){double t=i/(double)SR;double e=t<d?1:exp(-(t-d)/(rel*.25));put(a+i,v*e*f(t,mf(m)),pan,send);}}
 void rhodes(double b,double m,double beats,double v=1,double pan=0){voice(b,m,beats,v*.16,pan,.16,.25,[&](double t,double f){double k=exp(-t*2.2);return sin(TAU*f*t+1.5*k*v*sin(TAU*f*t)+.5*exp(-t*14)*sin(TAU*f*14*t))*(.25+.75*exp(-t*1.5))*(1+.14*sin(TAU*5.1*t))*min(1.,t*500);});}
 void vibes(double b,double m,double beats,double v=1,double pan=.2){voice(b,m,beats,v*.17,pan,.3,.6,[&](double t,double f){return (sin(TAU*f*t)*exp(-t*2.1)+.3*sin(TAU*f*4*t)*exp(-t*9)+.1*sin(TAU*f*10*t)*exp(-t*30))*(1+.25*sin(TAU*5.6*t))*min(1.,t*900);});}
 void ebass(double b,double m,double beats,double v=1){voice(b,m,beats*.94,v*.34,0,.01,.04,[&](double t,double f){double s=0;for(int k=1;k<7;k++)s+=sin(TAU*f*k*t)/k*exp(-t*(k-1)*3.2);return tanh(s*1.1)*exp(-t*1.3)*min(1.,t*300);});}
 void upright(double b,double m,double beats,double v=1){voice(b,m,beats*.92,v*.42,-.05,.05,.07,[&](double t,double f){return (sin(TAU*f*t+.5*sin(TAU*f*2*t)*exp(-t*9))*exp(-t*2.3)+.35*sin(TAU*f*2*t)*exp(-t*5)+.2*sin(TAU*f*3*t)*exp(-t*11)+.12*exp(-t*160)*sin(TAU*1300*t))*min(1.,t*350);});}
 // band-limited saw with a moving brightness: partial k fades above the cutoff
 static double saw(double f,double t,double cut,double ph=0){double s=0;int n=min(28.,min(cut*2.2,13000.)/f);for(int k=1;k<=n;k++){double w=f*k/cut;s+=sin(TAU*f*k*t+ph*k)/k/(1+w*w*w*w);}return s;}
 void pluck(double b,double m,double beats,double v=1,double pan=0){voice(b,m,beats,v*.15,pan,.26,.18,[&](double t,double f){double c=500+5200*exp(-t*9);return (saw(f*1.004,t,c)+saw(f*.996,t,c,1))*exp(-t*3.2)*min(1.,t*600);});}
 void pad(double b,double m,double beats,double v=1,double pan=0,double cut=1300){voice(b,m,beats,v*.055,pan,.35,.7,[&](double t,double f){return (saw(f*1.005,t,cut)+saw(f*.995,t,cut,2)+saw(f,t,cut,4)*.6)*min(1.,t*3.2);});}
 void ooh(double b,double m,double beats,double v=1,double pan=0){voice(b,m,beats,v*.12,pan,.42,.35,[&](double t,double f){double p=TAU*f*t+.10*min(1.,t*2)*sin(TAU*5.2*t),s=0;for(int k=1;k<9;k++){double h=f*k;s+=sin(p*k)/k*(exp(-pow((h-430)/260,2))+.45*exp(-pow((h-900)/220,2))+.10*exp(-pow((h-2600)/500,2))+.06);}return s*1.7*min(1.,t*9);});}
 void brass(double b,double m,double beats,double v=1,double pan=0){voice(b,m,beats*.9,v*.13,pan,.16,.09,[&](double t,double f){double c=700+3600*min(1.,t*22)*(.45+.55*exp(-t*5)),q=1+.004*sin(TAU*5.5*t)*min(1.,t*3)-.02*exp(-t*50);return (saw(f*q,t,c)+saw(f*q*1.006,t,c,1.3)*.7)*min(1.,t*70);});}
 void sax(double b,double m,double beats,double v=1,double pan=-.12){double br=0;voice(b,m,beats*.95,v*.17,pan,.24,.10,[&](double t,double f){double p=TAU*f*t+.16*min(1.,max(0.,t-.12)*4)*sin(TAU*5.3*t)-1.2*exp(-t*22),s=0;for(int k=1;k<13;k++){double h=f*k;s+=sin(p*k+.3*k)/pow(k,.75)*(.25+exp(-pow((h-650)/420,2))+.7*exp(-pow((h-1500)/520,2)));}br+=.3*(rnd()-br);return (s*.75+br*.22)*min(1.,t*28);});}
 void lead(double b,double m,double beats,double v=1,double pan=.1){voice(b,m,beats*.95,v*.12,pan,.3,.12,[&](double t,double f){double q=f*t+.0030*f/5.5*min(1.,t*3)*sin(TAU*5.5*t)/1.;double s=0;for(int k=1;k<14;k+=1)s+=sin(TAU*q*k)/k*(k%2?1:.45)/(1+pow(f*k/3600,4));return s*(.55+.45*exp(-t*3))*min(1.,t*120);});}
 // --- finishing: ducking, delay, room, glue, loop-safe because the effects run twice around the loop
 void write(const char*fn,double rms,double delayBeats=.75,double dl=.22,bool crackle=false){
  vector<float>dk(N,1);for(double k:duck)for(int i=0;i<.2*SR;i++){size_t j=((size_t)(k*SR)+i)%N;dk[j]=min(dk[j],(float)(.72+.28*i/(.2*SR)));}
  if(crackle){double z=0;for(size_t i=0;i<N;i++){z+=.05*(rnd()-z);double c=z*.02;if(rnd(0,1)>.9997)c+=rnd()*.06;dry.L[i]+=c;dry.R[i]+=c*.8;}}
  size_t D=max(1.,delayBeats*60/bpm*SR);vector<float>dL(D),dR(D);int cs[4]={1187,1301,1433,1553},as[2]={241,593};vector<float>cb[2][4],ap[2][2];double lp[2][4]={};for(int c=0;c<2;c++){for(int k=0;k<4;k++)cb[c][k].resize(cs[k]+c*23);for(int k=0;k<2;k++)ap[c][k].resize(as[k]+c*11);}
  vector<double>oL(N),oR(N);for(int pass=loop?0:1;pass<2;pass++)for(size_t i=0;i<N;i++){size_t n=i+pass*N;float&a=dL[n%D],&b=dR[n%D];double el=a,er=b;a=wet.L[i]+er*.38;b=wet.R[i]+el*.38;double in[2]={wet.L[i]+el*dl,wet.R[i]+er*dl},out[2];
   for(int c=0;c<2;c++){double s=0;for(int k=0;k<4;k++){auto&v=cb[c][k];float&q=v[n%v.size()];double y=q;lp[c][k]+=.45*(y-lp[c][k]);q=in[c]+lp[c][k]*.80;s+=y;}s*.0;for(int k=0;k<2;k++){auto&v=ap[c][k];float&q=v[n%v.size()];double y=q;q=s+y*.5;s=y-s*.5;}out[c]=s*.42;}
   if(pass){oL[i]=dry.L[i]*dk[i]+el*dl*.8+out[0];oR[i]=dry.R[i]*dk[i]+er*dl*.8+out[1];}}
  double e=0;size_t c=0;for(size_t i=0;i<N;i++){double q=oL[i]*oL[i]+oR[i]*oR[i];if(loop||q>1e-5){e+=q/2;c++;}}double k=rms/sqrt(e/max<size_t>(1,c));vector<int16_t>o(N*2);double pk=0,sq=0;size_t F=loop?0:SR/50;for(size_t i=0;i<N;i++)for(int ch=0;ch<2;ch++){double x=tanh((ch?oR[i]:oL[i])*k*1.05)*.93;if(F&&i>N-F)x*=(N-i)/(double)F;pk=max(pk,fabs(x));sq+=x*x;o[i*2+ch]=x*32000;}
  FILE*f=fopen((string("pocket/")+fn+".wav").c_str(),"wb");auto w4=[&](uint32_t x){fwrite(&x,4,1,f);};auto w2=[&](uint16_t x){fwrite(&x,2,1,f);};fwrite("RIFF",1,4,f);w4(36+N*4);fwrite("WAVEfmt ",1,8,f);w4(16);w2(1);w2(2);w4(SR);w4(SR*4);w2(4);w2(16);fwrite("data",1,4,f);w4(N*4);fwrite(o.data(),4,N,f);fclose(f);
  double seam=0;if(loop)seam=fabs(o[0]-o[2*N-2])/32000.;string msg=string(fn)+" "+to_string(N/(double)SR).substr(0,5)+"s peak "+to_string(pk).substr(0,4)+" rms "+to_string(sqrt(sq/N/2)).substr(0,5)+" seam "+to_string(seam).substr(0,5)+"\n";fputs(msg.c_str(),stdout);}
};
// ---- harmony helpers
struct Ch{int r;vector<int>q;};
Ch C(int r,const char*q){static map<string,vector<int>>M={{"M7",{0,4,7,11}},{"m7",{0,3,7,10}},{"M9",{0,4,7,11,14}},{"m9",{0,3,7,10,14}},{"7",{0,4,7,10}},{"9",{0,4,7,10,14}},{"13",{0,4,10,14,21}},{"M",{0,4,7}},{"m",{0,3,7}},{"m11",{0,3,7,10,14,17}},{"b9",{0,4,7,10,13}},{"h",{0,3,6,10}},{"s4",{0,5,7,10,14}},{"6",{0,4,7,9,14}},{"add",{0,4,7,14}}};return{r,M[q]};}
vector<int>vo(const Ch&c,int lo){vector<int>o;for(size_t i=c.q.size()>4?1:0;i<c.q.size();i++){int n=(c.r+c.q[i])%12;while(n<lo)n+=12;o.push_back(n);}sort(o.begin(),o.end());return o;} // rootless when rich
int bs(const Ch&c,int lo){int n=c.r;while(n<lo)n+=12;return n;}
// Melody in phrases A A' B A': my rhythm cells, strong beats land on chord tones, the rest walks the scale
typedef vector<pair<double,double>>Rh;
template<class P>void tune(Song&S,int bar0,int bars,const vector<Ch>&ch,double perBar,vector<int>scale,int lo,int hi,vector<Rh>cells,unsigned seed,P play){
 mt19937 g(seed);auto R=[&](int n){return(int)(g()%n);};auto fit=[&](int m,const Ch&c){int best=m,bd=99;for(int d=-4;d<=4;d++)for(int q:c.q)if(((m+d-c.r-q)%12+12)%12==0&&abs(d)<bd&&m+d>=lo&&m+d<=hi)bd=abs(d),best=m+d;return best;};
 vector<int>sc;for(int n=lo;n<=hi;n++)for(int s:scale)if(n%12==s%12)sc.push_back(n);
 vector<int>stepA,stepB;for(int i=0;i<64;i++){int c[7]={1,-1,1,-1,2,-2,0};stepA.push_back(c[R(7)]);stepB.push_back(c[R(7)]);}vector<int>ca,cb;for(int i=0;i<4;i++){ca.push_back(R(cells.size()));cb.push_back(R(cells.size()));}
 for(int p=0;p<bars/4;p++){bool B=p%4==2;auto&st=B?stepB:stepA;auto&ce=B?cb:ca;int idx=sc.size()*(B?6:4)/10,k=0;for(int b=0;b<4;b++){bool last=b==3;Rh cell=cells[ce[b]];if(last&&p%2)cell={{0,1.5},{1.5,1.5}};for(auto[at,d]:cell){idx=min((int)sc.size()-1,max(0,idx+st[k++%64]));int m=sc[idx];const Ch&c=ch[(int)((bar0+p*4+b)*perBar+at/4*perBar)%ch.size()];if(fmod(at,1)<.01||d>=1)m=fit(m,c);for(size_t i=0;i<sc.size();i++)if(sc[i]<=m)idx=i;play((bar0+p*4+b)*4+at,m,d,fmod(at,2)<.01?1.:.85);}}}}
const vector<int>MAJ={0,2,4,5,7,9,11};vector<int>key(int r,vector<int>s){for(int&x:s)x=(x+r)%12;return s;}
const vector<int>MIN={0,2,3,5,7,8,10},DOR={0,2,3,5,7,9,10},BLU={0,3,5,6,7,10},PENT={0,2,4,7,9},MPEN={0,3,5,7,10};
Rh q8={{0,.5},{.5,.5},{1.5,.5},{2,1},{3,.5},{3.5,.5}},lng={{0,1.5},{1.5,.5},{2,1.5}},synco={{0,.75},{.75,.75},{1.5,1},{2.75,.5},{3.25,.5}},ans={{1,.5},{1.5,.5},{2,.75},{2.75,1}},run={{0,.5},{.5,.5},{1,.5},{1.5,.5},{2,.5},{2.5,.5},{3,.75}},sparse={{.5,1},{2,1.5}};

void title(){Song S(76,16,.56);vector<Ch>c={C(5,"M9"),C(4,"m9"),C(2,"m9"),C(7,"13"),C(5,"M9"),C(9,"m9"),C(2,"m11"),C(0,"M9")}; // R&B: "Porch Lights"
 for(int b=0;b<16;b++){auto&h=c[b%8];double t=b*4;auto v=vo(h,57);for(size_t i=0;i<v.size();i++){S.rhodes(t+.02*i,v[i],1.7,.8,-.2+.1*i);S.rhodes(t+2.5+.02*i,v[i],1.2,.55,-.2+.1*i);S.pad(t,v[i],4,.55,i%2?.5:-.5,900);}int r=bs(h,29);S.sub(t,r,1.6,.75);S.sub(t+2.5,r,1.1,.6);if(b%2)S.sub(t+3.5,r+7>40?r-5:r+7,.4,.5);
  if(b>=4){S.kick(t,.8);S.kick(t+2.5,.65);S.clap(t+1,.6);S.clap(t+3,.65);for(int i=0;i<16;i++)if(i%4!=2||b%2)S.hat(t+i*.25,i%2?.35:.6);if(b%4==3)for(int i=0;i<3;i++)S.hat(t+3.5+i/6.,.5);}else S.rim(t+3,.5);if(b>=8){S.ooh(t,v[1]+12>76?v[1]:v[1]+12,3.6,.6,-.35);S.ooh(t,v[2],3.6,.5,.35);}}
 tune(S,0,16,c,1,key(0,PENT),67,84,{lng,sparse,ans},21,[&](double b,int m,double d,double v){S.vibes(b,m,d,v*.75);});S.write("S_PocketTitle",.13,.75,.25,true);}
void trail(){Song S(114,24);vector<Ch>c={C(0,"add"),C(7,"add"),C(9,"m7"),C(5,"M9"),C(0,"add"),C(4,"m7"),C(5,"M9"),C(7,"s4")}; // Pop: "Open Gate"
 for(int b=0;b<24;b++){auto&h=c[b%8];double t=b*4;auto v=vo(h,60);int r=bs(h,36);bool full=b>=8;for(int i=0;i<8;i++){S.ebass(t+i*.5,r+(i%2?12:0),.45,i%2?.55:.8);S.pluck(t+i*.5,v[(i*2+b)%v.size()]+(i%4==3?12:0),.4,full?.5:.7,i%2?.45:-.45);}
  for(int x:v)S.pad(t,x,4,.5,x%2?.5:-.5,1700);for(double k:{0.,1.,2.,3.})S.kick(t+k,full?.75:.5,.2);if(full||b>=4){S.clap(t+1,.6);S.clap(t+3,.6);}for(int i=0;i<4;i++)S.hat(t+i+.5,.8,full&&i%2);if(full)for(int i=0;i<16;i++)S.hat(t+i*.25,.22,false,-.3);if(b%8==0)S.crash(t,.5);}
 tune(S,0,24,c,1,key(0,PENT),69,86,{q8,synco,lng},5,[&](double b,int m,double d,double v){if(b>=32)S.lead(b,m,d,v*.85);else S.vibes(b,m,d,v*.9);});S.write("S_PocketTrail",.13,.75,.2);}
void city(){Song S(90,16,.60);vector<Ch>c={C(9,"m9"),C(2,"m9"),C(5,"M9"),C(4,"b9")}; // Hip-hop: "Marble Steps"
 for(int b=0;b<16;b++){auto&h=c[b%4];double t=b*4;auto v=vo(h,57);int r=bs(h,33);for(double k:{0.,.75,2.5}){for(int x:v)S.rhodes(t+k,x,k==.75?.4:.6,k?.55:.8,x%2?.25:-.25);}S.upright(t,r,.9,.9);S.upright(t+1.5,r+7,.4,.7);S.upright(t+2.5,r,.6,.85);S.upright(t+3.25,r+(b%2?10:5),.5,.7);
  S.kick(t,1,.2,54);S.kick(t+1.75,.6,.18,54);S.kick(t+2.5,.9,.2,54);S.snare(t+1,1,185,.085);S.snare(t+3,1,185,.085);if(b%4==3)S.snare(t+3.75,.35);for(int i=0;i<8;i++)S.hat(t+i*.5,i%2?.5:.85);if(b%4==1)S.hat(t+3.5,.8,true);if(b%4==3){S.scratch(t+2,.6);S.scratch(t+3.5,.55,1);}if(b>=8&&b%2==0){S.brass(t+3.5,v[2],.35,.6,-.3);S.brass(t+3.5,v[1],.35,.6,.3);}}
 tune(S,0,16,c,1,key(9,MPEN),67,82,{ans,sparse,synco},11,[&](double b,int m,double d,double v){S.vibes(b,m,d,v*.8);});S.write("S_PocketCity",.14,.75,.18,true);}
void rnb(){Song S(88,16,.57);vector<Ch>c={C(3,"M9"),C(2,"m7"),C(7,"m9"),C(0,"9"),C(8,"M9"),C(7,"m7"),C(5,"m9"),C(10,"13")}; // R&B: "Corner Glow"
 for(int b=0;b<16;b++){auto&h=c[b%8];double t=b*4;auto v=vo(h,58);int r=bs(h,34);for(size_t i=0;i<v.size();i++){S.rhodes(t+.03*i,v[i],1.4,.7,-.3+.15*i);S.rhodes(t+1.75,v[i],.5,.4);S.rhodes(t+3,v[i],.8,.5);}S.ebass(t,r,1.2,.9);S.ebass(t+1.75,r+12,.25,.5);S.ebass(t+2.25,r+7,.6,.7);S.ebass(t+3.5,r+10,.45,.6);
  S.kick(t,.9);S.kick(t+.75,.45);S.kick(t+2.25,.8);S.snare(t+1,.7,210,.06,.3);S.snare(t+3,.7,210,.06,.3);S.clap(t+3,.35);for(int i=0;i<16;i++)S.hat(t+i*.25,i%4==0?.6:.3);if(b%2)S.rim(t+3.75,.5);S.ooh(t+.5,v[2],3,.55,-.4);S.ooh(t+.5,v[1],3,.5,.4);}
 tune(S,0,16,c,1,key(3,MAJ),65,80,{lng,synco,sparse},33,[&](double b,int m,double d,double v){S.sax(b,m,d,v*.62);});S.write("S_PocketSoul",.13,.75,.24);}
void walk(Song&S,const vector<Ch>&c,int b,double v){auto&h=c[b%c.size()],&n=c[(b+1)%c.size()];int r=bs(h,33),nx=bs(n,33);int w[4]={r,r+h.q[1],r+h.q[2],nx+((b%2)?1:-1)};for(int i=0;i<4;i++){S.upright(b*4+i,w[i],.95,v*(i?.85:1));}if(b%4==2)S.upright(b*4+3.5,w[3]+(b%2?1:-1),.4,v*.5);}
void jazz(){Song S(138,32,.66,2);vector<Ch>c={C(2,"m9"),C(7,"13"),C(0,"M9"),C(9,"b9"),C(2,"m9"),C(7,"13"),C(0,"6"),C(0,"6"),C(5,"m9"),C(10,"13"),C(3,"M9"),C(3,"M9"),C(2,"h"),C(7,"b9"),C(0,"6"),C(9,"b9")}; // Jazz: "Lotus Lounge"
 for(int b=0;b<32;b++){double t=b*4;walk(S,c,b,.95);auto v=vo(c[b%16],56);for(int x:v){if(b%2==0){S.rhodes(t+.02,x,.9,.6);S.rhodes(t+2.5,x,.4,.5);}else{S.rhodes(t+1.5,x,.45,.55);S.rhodes(t+3,x,.5,.4);}}for(double k:{0.,1.,1.5,2.,3.,3.5})S.ride(t+k,k==1||k==3?1.1:.8);S.hat(t+1,.55,false,-.2);S.hat(t+3,.55,false,-.2);S.brush(t+1,.7);S.brush(t+3,.7);if(b%4==3){S.snare(t+2.5,.25);S.snare(t+3.5,.3);}if(b%2==0)S.kick(t,.28,.15);}
 tune(S,0,32,c,1,key(0,MAJ),62,81,{q8,run,ans,lng},9,[&](double b,int m,double d,double v){if((int)(b/32)%2==0)S.sax(b,m,d,v*.95);else S.vibes(b,m,d,v);});S.write("S_PocketJazz",.12,1,.12);}
void cave(){Song S(74,12,.60);vector<Ch>c={C(0,"m9"),C(8,"M7"),C(5,"m9"),C(7,"b9")}; // Lo-fi hip-hop: "Under Everything"
 for(int b=0;b<12;b++){auto&h=c[b%4];double t=b*4;auto v=vo(h,53);int r=bs(h,31);for(int x:v){S.pad(t,x,4,.8,x%2?.6:-.6,600);S.rhodes(t+.5,x,1.5,.45,x%2?.3:-.3);}S.sub(t,r,2.2,.7);S.sub(t+2.75,r,.9,.55);S.kick(t,.75,.25,46);S.kick(t+2.75,.5,.22,46);S.snare(t+1,.4,170,.1,.4);S.snare(t+3,.45,170,.1,.4);for(int i=0;i<8;i++)S.hat(t+i*.5,i%2?.25:.45);if(b%2)S.rim(t+2.25,.45);}
 tune(S,0,12,c,1,key(0,MPEN),67,84,{sparse,ans},17,[&](double b,int m,double d,double v){S.vibes(b,m,d*1.4,v*.6,b/2-floor(b/2)>.4?.5:-.5);});S.write("S_PocketCave",.11,.75,.4,true);}
void fight(){Song S(142,24);vector<Ch>c={C(4,"m7"),C(4,"m7"),C(0,"M7"),C(11,"b9")}; // Hip-hop battle: "Block Rumble"
 for(int b=0;b<24;b++){auto&h=c[b%4];double t=b*4;auto v=vo(h,55);int r=bs(h,28);S.sub(t,r,1.4,1);S.sub(t+1.5,r,.9,.8);S.sub(t+(b%2?2.75:3.25),r,.7,.9,b%4==3?7:0);S.kick(t,1,.22,50);S.kick(t+1.5,.75,.2,50);if(b%2)S.kick(t+3.5,.8,.2,50);S.snare(t+2,1.05,200,.09,.22);S.clap(t+2,.7);
  for(int i=0;i<8;i++)S.hat(t+i*.5,i%2?.5:.8);if(b%2)for(int i=0;i<6;i++)S.hat(t+3+i/6.,.35+.07*i,false,-.25);else for(int i=0;i<4;i++)S.hat(t+1+i*.125,.4,false,-.25);if(b%4==0){for(int x:v)S.brass(t,x,.7,.85,x%2?.4:-.4);if(b>=8)for(int x:v)S.brass(t+1.5,x,.3,.7,x%2?.4:-.4);}if(b%4==3)S.scratch(t+3,.7,1);for(int i=0;i<8;i++)S.pluck(t+i*.5,v[(i*3)%v.size()]+12,.3,.36,i%2?.5:-.5);if(b%8==0)S.crash(t,.6);}
 tune(S,4,20,c,1,key(4,MPEN),64,81,{synco,q8,ans},3,[&](double b,int m,double d,double v){S.lead(b,m,d,v*.95);});S.write("S_PocketFight",.16,.75,.15);}
void rival(){Song S(132,24);vector<Ch>c={C(9,"m7"),C(5,"M7"),C(0,"add"),C(7,"add"),C(9,"m7"),C(5,"M7"),C(2,"m7"),C(4,"7")}; // Pop battle: "Side by Side"
 for(int b=0;b<24;b++){auto&h=c[b%8];double t=b*4;auto v=vo(h,60);int r=bs(h,33);for(int i=0;i<16;i++)S.pluck(t+i*.25,v[i%v.size()]+(i%8>4?12:0),.2,.42,i%2?.5:-.5);for(int i=0;i<8;i++)S.ebass(t+i*.5,r+(i%4==3?12:0),.42,.85);for(double k:{0.,.75,1.5,2.5,3.25})for(int x:v)if(b>=8||k==0)S.brass(t+k,x,.4,.38,x%2?.5:-.5);for(int k=0;k<4;k++)S.kick(t+k,.9,.2);S.snare(t+1,.8);S.snare(t+3,.8);S.clap(t+1,.5);S.clap(t+3,.5);for(int i=0;i<4;i++)S.hat(t+i+.5,.9,true);if(b%8==7)for(int i=0;i<8;i++)S.snare(t+2+i*.25,.3+.07*i);if(b%8==0)S.crash(t,.7);}
 tune(S,0,24,c,1,key(9,MPEN),69,86,{q8,synco,run},14,[&](double b,int m,double d,double v){S.lead(b,m,d,v);});S.write("S_PocketRival",.155,.75,.16);}
void dojo(){Song S(172,32,.64,2);vector<Ch>c={C(0,"m7"),C(0,"m7"),C(5,"m7"),C(0,"m7"),C(8,"9"),C(7,"b9"),C(0,"m7"),C(7,"b9")}; // Jazz battle: "Ten Dojo Swing"
 for(int b=0;b<32;b++){double t=b*4;walk(S,c,b,1);auto v=vo(c[b%8],58);for(double k:{0.,1.,1.5,2.,3.,3.5})S.ride(t+k,k==1||k==3?1.3:.9);S.hat(t+1,.8,false,-.2);S.hat(t+3,.8,false,-.2);S.kick(t,.6,.16);S.kick(t+2.5,.45,.16);S.snare(t+1.5,.35);S.snare(t+3,b%2?.7:.4);
  double hit[2][3]={{0,1.5,-1},{.5,2.5,3.5}};for(double k:hit[b%2])if(k>=0)for(int x:v)S.brass(t+k,x,k==1.5?.9:.35,.58,x%2?.45:-.45);for(int x:v)S.rhodes(t+(b%2?1.5:2.5),x,.4,.45);if(b%8==7){for(int i=0;i<6;i++)S.snare(t+2+i/3.,.4+.08*i);}if(b%8==0)S.crash(t,.7);}
 tune(S,0,32,c,1,key(0,BLU),62,82,{run,q8,ans,synco},27,[&](double b,int m,double d,double v){S.sax(b,m,d,v*1.05);});S.write("S_PocketDojo",.15,1,.1);}
void boss(){Song S(108,24,.60);vector<Ch>c={C(2,"m9"),C(10,"M7"),C(7,"m9"),C(9,"b9")}; // New jack swing R&B battle: "Crown Heights Up"
 for(int b=0;b<24;b++){auto&h=c[b%4];double t=b*4;auto v=vo(h,58);int r=bs(h,31);for(double k:{0.,.75,1.75,2.5,3.25})S.ebass(t+k,r+(k==1.75?12:k==3.25?10:0),.45,.95);S.sub(t,r,1,.7);S.kick(t,1);S.kick(t+.75,.7);S.kick(t+1.75,.75);S.kick(t+2.5,.9);S.snare(t+1,1.1,195,.1,.35);S.snare(t+3,1.1,195,.1,.35);S.clap(t+1,.6);S.clap(t+3,.6);for(int i=0;i<16;i++)S.hat(t+i*.25,i%4==0?.8:i%2?.35:.55);
  for(int x:v){S.ooh(t,x+12>79?x:x+12,3.8,.5,x%2?.5:-.5);S.pad(t,x,4,.7,x%2?-.6:.6,1500);if(b%2==0){S.brass(t+1.5,x,.3,.6);S.brass(t+2.25,x,.5,.65);}S.rhodes(t+.5,x,.4,.4);S.rhodes(t+2,x,.4,.4);}if(b%4==3)S.scratch(t+3.5,.6);if(b%8==0)S.crash(t,.8);}
 tune(S,0,24,c,1,key(2,MPEN),69,86,{synco,q8,lng},41,[&](double b,int m,double d,double v){if(b<32)S.sax(b,m-12<62?m:m-12,d,v*.9);else{S.lead(b,m,d,v*.9);S.sax(b,m-12,d,v*.5);}});S.write("S_PocketBoss",.16,.75,.2);}
void fx(){auto mk=[](double s,double bpm=120){return Song(bpm,1,.5,4,s);}; // beats at 120 bpm: 1 beat = half a second
 {auto S=mk(.12);S.rim(0,1);S.hat(0,.7);S.write("FX_Tick",.10,.75,0);}
 {auto S=mk(.5);S.rhodes(0,51,.18,1.3);S.rhodes(0,52,.18,1.1);S.rhodes(.3,46,.3,1.3);S.rhodes(.3,47,.3,1);S.write("FX_Nope",.12,.75,0);}
 {auto S=mk(1.5);int n[5]={60,64,67,71,74};for(int i=0;i<5;i++)S.rhodes(i*.1,n[i]+5,1.6,1,-.3+.15*i);S.vibes(.55,84,1.5,.9);S.write("FX_Perk",.13);}
 {auto S=mk(1.7);for(int x:{62,66,69,73}){S.brass(0,x,.22,1);S.brass(.5,x+3,.22,1);S.brass(1,x+5,1.3,1);}S.kick(0,1);S.kick(.5,.8);S.clap(1,1);S.crash(1,.5);S.write("FX_Catch",.17);}
 {auto S=mk(1.);S.pluck(0,72,.2,1.4);S.pluck(.12,79,.2,1.4);S.pluck(.24,84,.9,1.6);S.noise(0,.35,.12,1500,9000,0,.3);S.kick(0,.8);S.write("FX_Fire",.15);}
 {auto S=mk(.45);S.scratch(0,1.6,0);S.scratch(.35,1.5,1);S.write("FX_Scratch",.15,.75,0);}
 {auto S=mk(.4);S.snare(0,1.4,210,.07,.1);S.kick(0,1,.12);S.clap(0,.6);S.write("FX_Smack",.18,.75,0);}
 {auto S=mk(.6);S.snare(0,1.3,140,.1,.15);S.kick(0,1.2,.22,42);S.brass(0,45,.35,1);S.brass(0,46,.35,.9);S.write("FX_Hurt",.17,.75,0);}
 {auto S=mk(.6);S.noise(0,.9,.07,1800,12000,-.4,.2,.05);S.ride(.12,5);S.noise(.1,.5,.03,5000,15000,.4,.2);S.write("FX_Slash",.15,.75,.1);}
 {auto S=mk(.7);S.noise(0,.35,.03,900,4200,0,.1);S.kick(.05,.9,.13,95);S.noise(.05,.8,.02,1500,9000,-.2,.2);S.noise(.09,.5,.2,2600,9500,.3,.25);S.rim(.05,.7);S.write("FX_Bow",.17,.75,.15);}
 {auto S=mk(1.6);int n[6]={74,78,81,85,86,90};for(int i=0;i<6;i++)S.pluck(i*.13,n[i],.7,1.1,-.6+.24*i);S.noise(0,.5,.3,3000,14000,-.5,.3);S.noise(.5,.4,.3,3000,14000,.5,.3);S.ooh(.3,81,1.6,.5);S.write("FX_Ribbon",.13,.75,.2);}
 {auto S=mk(1.6);for(int i=0;i<4;i++)S.kick(i*.35,1.4-.2*i,.3,36);S.sub(0,29,2.4,1.8,-4);S.noise(0,1.1,.35,70,900,0,.3);for(int i=0;i<6;i++)S.rim(.2+i*.31,.5);S.write("FX_Quake",.2,.75,.2);}
 {auto S=mk(1.6);S.noise(0,1,.06,900,7000,0,.2);for(int i=0;i<8;i++)S.pluck(.15+i*.07,86-i*3,.25,1,i%2?.5:-.5);S.snare(.85,.6,240,.05,.1);S.rhodes(.9,66,1,.9);S.write("FX_Net",.15,.75,.2);}
 {auto S=mk(1.6);double t[6]={0,.18,.32,.55,.7,1};int n[6]={79,86,83,91,88,95};for(int i=0;i<6;i++)S.vibes(t[i],n[i],.5,.9,-.4+.16*i);S.sub(0,45,.5,.8,12);S.ooh(.4,76,1.7,.6);S.write("FX_Bubble",.13,.75,.2);}
 {auto S=mk(1.6);int n[7]={50,53,57,60,62,65,69};for(int i=0;i<7;i++)S.pluck(i*.16,n[i],.8,1.2,.5-.16*i);S.noise(.1,.3,.6,1200,5000,-.3,.5);S.rim(.3,.4);S.rim(.75,.4);S.upright(0,38,1.4);S.write("FX_Vine",.14,.75,.2);}
 {auto S=mk(1.6);int n[6]={67,70,72,75,77,79};double t[6]={0,.25,.5,.67,1,1.25};for(int i=0;i<6;i++){S.rhodes(t[i],n[i],.5,1);S.brass(t[i],n[i]-12,.2,.5);}S.hat(0,.6);S.hat(.5,.6);S.hat(1,.6);S.kick(0,.8);S.clap(1,.7);S.write("FX_Notes",.13,.75,.2);}
 {auto S=mk(.8);S.noise(0,1.3,.03,500,13000,0,.25);S.noise(.01,.6,.14,300,3500,0,.35);S.kick(0,1.4,.16,55);S.rim(0,1);S.write("FX_Gun",.19,.75,.15);}
 {auto S=mk(1.6);S.sub(0,28,2.6,2.2,-5);S.noise(0,1.4,.2,80,1800,0,.4);S.noise(0,.8,.05,900,9000,0,.2);S.kick(0,1.5,.35,38);S.write("FX_Boom",.21,.75,.2);}
 {auto S=mk(1.6);int n[8]={62,65,69,72,76,79,84,88};for(int i=0;i<8;i++)S.vibes(i*.11,n[i],1.3,1,-.6+.17*i);for(int x:{62,69,76})S.ooh(.4,x,1.6,.7);S.write("FX_Magic",.13,.25,.4);}
 {auto S=mk(1.9);for(int x:{65,69,72,76}){S.ooh(0,x,2.4,1,x%2?.4:-.4);S.rhodes(.03*(x-65),x,2.4,.9);}S.vibes(.6,84,1,.7);S.vibes(1,88,1.5,.7);S.write("FX_Heal",.13);}
 {auto S=mk(1.);int n[4]={67,71,74,79};for(int i=0;i<4;i++)S.pluck(i*.2,n[i],.35,1.3,-.3+.2*i);S.clap(.8,.8);S.pluck(.8,83,.8,1.2);S.write("FX_Level",.15);}
 {auto S=mk(.9);for(int i=0;i<4;i++)S.rhodes(i*.28,66-i*4,.3,1.1);S.kick(1.1,.9,.25,40);S.write("FX_Down",.14);}
 {Song S(104,1,.58,4,4.6);int ch[4][4]={{65,69,72,76},{67,70,74,77},{69,72,76,79},{70,74,77,81}};double at[4]={0,1,2,3};for(int i=0;i<4;i++)for(int x:ch[i]){S.brass(at[i],x,i==3?3:.5,.9,x%2?.4:-.4);S.rhodes(at[i],x,.8,.6);}for(int b=0;b<4;b++){S.kick(b,1);if(b%2)S.clap(b,1);for(int i=0;i<4;i++)S.hat(b+i*.25,.6);}int m[7]={77,79,81,84,82,81,84};double mt[7]={.5,.75,1.5,2,2.5,2.75,3.25};for(int i=0;i<7;i++)S.sax(mt[i],m[i],i==6?2.2:.4,1);S.upright(0,41,.9);S.upright(1,43,.9);S.upright(2,45,.9);S.upright(3,34,3);S.crash(3,.7);S.write("FX_Win",.16);}}
int main(){void(*J[])()={title,trail,city,rnb,jazz,cave,fight,rival,dojo,boss,fx};
#pragma omp parallel for schedule(dynamic) num_threads(8)
 for(int i=0;i<11;i++)J[i]();}
