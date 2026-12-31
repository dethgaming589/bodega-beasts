// Bodega Beasts: designs one original boulder room per dojo.
// Works backwards from the finished room (pulling boulders off their plates), so every layout is solvable
// and "pushes" is the true minimum. Board 14 x 8; a walk-only corridor lies above and a lobby below it.
#include <bits/stdc++.h>
using namespace std; const int W=14,H=8,N=W*(H+2); typedef array<unsigned char,5> B;
struct S{B b; unsigned char p; bool operator==(const S&o)const{return b==o.b&&p==o.p;}};
struct Hs{size_t operator()(const S&s)const{size_t h=s.p; for(auto x:s.b)h=h*1000003u+x; return h;}};
int D[4]={-1,1,-W,W}; bool wall[N];
bool step(int a,int d,int&t){int x=a%W; if(d==0&&x==0||d==1&&x==W-1)return false; t=a+D[d]; return t>=0&&t<N;}
bool board(int c){return c>=W&&c<W*(H+1)&&!wall[c];}
void fill(const B&b,int n,int p,vector<char>&r){r.assign(N,0); vector<char> bl(N,0); for(int i=0;i<n;i++)bl[b[i]]=1; vector<int> q{p}; r[p]=1; while(q.size()){int a=q.back();q.pop_back();for(int d=0;d<4;d++){int t;if(step(a,d,t)&&!wall[t]&&!bl[t]&&!r[t]){r[t]=1;q.push_back(t);}}}}
int top(const vector<char>&r){for(int i=0;i<N;i++)if(r[i])return i; return 0;}
int main(){
  int nb[10]={2,2,3,3,3,3,4,4,4,4}, want[10]={5,8,10,12,15,17,19,22,25,28};
  int which=atoi(getenv("DJ")); int n=nb[which],goal=want[which]; mt19937 q(7700+which*37); auto R=[&](int m){return (int)(q()%m);};
  double best=-1; string out; auto t0=chrono::steady_clock::now();
  for(int tr=0;chrono::duration<double>(chrono::steady_clock::now()-t0).count()<35;tr++){
    memset(wall,0,sizeof wall); int k=7+R(6);
    for(int i=0;i<k;i++){int w=1+R(3),h=1+R(2); if(w==3)h=1; int x=R(W),y=1+R(H); for(int b=0;b<h;b++)for(int a=0;a<w;a++)if(x+a<W&&y+b<=H)wall[(y+b)*W+x+a]=1;}
    int nw=0; for(int i=0;i<N;i++)nw+=wall[i]; if(nw<20||nw>40)continue;
    B g; g.fill(0); vector<int> f; for(int i=0;i<N;i++)if(board(i))f.push_back(i);
    // plates sit together in a small patch so the goal reads at a glance
    int c=f[R(f.size())]; vector<int> near; for(int i:f)if(abs(i%W-c%W)<=2&&abs(i/W-c/W)<=1)near.push_back(i); if((int)near.size()<n)continue; shuffle(near.begin(),near.end(),q); for(int i=0;i<n;i++)g[i]=near[i]; sort(g.begin(),g.begin()+n);
    vector<char> r; fill(g,n,(H+1)*W+6,r); bool ok=r[6]&&r[7]; int un=0; for(int i=0;i<N;i++)if(!wall[i]&&!r[i])un++; if(!ok||un>n)continue; // everything but the plates stays walkable once solved
    unordered_map<S,pair<S,int>,Hs> seen; S s0{g,(unsigned char)top(r)}; vector<S> cur{s0}; seen[s0]={s0,0}; int dep=0;
    while(cur.size()&&dep<goal&&seen.size()<260000){vector<S> nx; for(auto&s:cur){fill(s.b,n,s.p,r); vector<char> bl(N,0); for(int i=0;i<n;i++)bl[s.b[i]]=1;
        for(int i=0;i<n;i++)for(int e=0;e<4;e++){int a,b2; if(!step(s.b[i],e,a)||!r[a]||!step(a,e,b2)||wall[b2]||bl[b2]||!board(a))continue; // pull: hunter stands at a, ends at b2, boulder comes to a
          S t=s; t.b[i]=a; sort(t.b.begin(),t.b.begin()+n); vector<char> r2; fill(t.b,n,b2,r2); t.p=top(r2); if(seen.count(t))continue; seen[t]={s,dep+1}; nx.push_back(t);} }
      cur.swap(nx); dep++; }
    if(dep<goal||cur.empty())continue;
    shuffle(cur.begin(),cur.end(),q);
    for(int z=0;z<min<int>(cur.size(),60);z++){S s=cur[z]; fill(s.b,n,s.p,r); if(!r[(H+1)*W+6])continue; bool on=false; for(int i=0;i<n;i++)for(int j=0;j<n;j++)on|=s.b[i]==g[j]; if(on)continue;
      // follow the answer: how often does the hunter switch boulders?
      int sw=0,last=-1; S t=s; vector<int> ps; while(seen[t].second){S u=seen[t].first; int fr=-1,to=-1; for(int i=0;i<n;i++){if(!count(u.b.begin(),u.b.begin()+n,t.b[i]))fr=t.b[i]; if(!count(t.b.begin(),t.b.begin()+n,u.b[i]))to=u.b[i];} if(fr!=last)sw++; last=to; ps.push_back(fr);ps.push_back(to); t=u;}
      int adj=0; for(int i=0;i<n;i++)for(int j=0;j<i;j++)adj+=abs(s.b[i]%W-s.b[j]%W)+abs(s.b[i]/W-s.b[j]/W)<2;
      double sc=sw-2*adj+R(100)*.004-(which<2?abs(sw-n)*3:0); if(which>=2&&sw>n+which/2+1)sc=(n+which/2+1)-(sw-n)*.2-2*adj;
      if(sc>best){best=sc; ostringstream o; o<<"{\"walls\":\""; for(int i=0;i<N;i++)o<<(wall[i]?'#':'.'); o<<"\",\"boulders\":["; for(int i=0;i<n;i++)o<<(i?",":"")<<(int)s.b[i]; o<<"],\"plates\":["; for(int i=0;i<n;i++)o<<(i?",":"")<<(int)g[i]; o<<"],\"pushes\":"<<goal<<",\"switches\":"<<sw<<",\"answer\":["; for(size_t i=0;i<ps.size();i++)o<<(i?",":"")<<ps[i]; o<<"]}"; out=o.str();}}
  }
  puts(out.c_str());
}
