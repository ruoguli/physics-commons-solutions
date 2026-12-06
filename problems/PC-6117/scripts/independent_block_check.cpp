// Independent check of the finite sweep lemmas: partner arrays and dimer rewiring.
// No cycle list, edge-bit encoding, or generator implementation is imported.
#include <array>
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <functional>
#include <iostream>
#include <string>
#include <unordered_set>
#include <vector>
using State=std::array<uint8_t,48>;
struct Hash{size_t operator()(State const&s)const{uint64_t h=1469598103934665603ULL;for(int i=0;i<48;i+=8){uint64_t x=0;for(int j=0;j<8;j++)x|=uint64_t(s[i+j])<<(8*j);h^=x;h*=1099511628211ULL;}return h;}};
int main(int argc,char**argv){
 if(argc<3)return 2;std::string mode=argv[1],output=argv[2];
 int w=mode=="middle"?8:6,h=6,N=w*h,prepared=mode=="start"?0:4,targetcols=mode=="start"?4:6;
 bool left=mode!="start",right=mode!="end";
 std::array<std::array<bool,48>,48>adj{};std::array<std::vector<int>,48>neigh;
 for(int a=0;a<N;a++)for(int b=0;b<N;b++){
  int x=a%w,y=a/w,xx=b%w,yy=b/w,dx=xx-x,dy=yy-y;
  bool ok=(dx==0&&(dy==1||dy==-1))||(dy==0&&(dx==1||dx==-1))||(dx==1&&dy==-1)||(dx==-1&&dy==1);
  adj[a][b]=ok;if(ok)neigh[a].push_back(b);
 }
 std::vector<std::pair<int,int>>initial,target;
 for(int y=0;y<2;y++)for(int x=0;x<targetcols;x+=2){int a=y*w+x,b=a+1;target.push_back({a,b});if(x<prepared)initial.push_back({a,b});}
 std::vector<int>boundary;
 for(int a=0;a<N;a++){int x=a%w,y=a/w;if(y<2&&x<prepared)continue;if(y==h-1||(left&&x==0)||(right&&x==w-1))boundary.push_back(a);}
 auto is_target=[&](State const&s){for(auto[a,b]:target)if(s[a]!=b)return false;return true;};
 auto start=std::chrono::steady_clock::now();uint64_t cases=0,starts=0,visited=0,max_search=0;bool passed=true;
 State bad{};uint64_t bad_ports=0;
 for(uint64_t ports=0;ports<(1ULL<<boundary.size())&&passed;ports++){
  if(__builtin_popcountll(ports)%2)continue;cases++;
  State s;s.fill(255);uint64_t available=(1ULL<<N)-1;
  for(size_t i=0;i<boundary.size();i++)if(ports>>i&1)available^=1ULL<<boundary[i];
  for(auto[a,b]:initial){if(!(available>>a&1)||!(available>>b&1))return 3;s[a]=b;s[b]=a;available^=(1ULL<<a)|(1ULL<<b);}
  std::unordered_set<State,Hash>good;good.reserve(1<<15);
  auto verify=[&](State const&m){
   starts++;if(is_target(m)||good.count(m))return;
   std::unordered_set<State,Hash>seen;seen.reserve(1<<10);std::vector<State>queue{m};seen.insert(m);bool hit=false;
   for(size_t pos=0;pos<queue.size()&&!hit;pos++){
    State q=queue[pos];
    for(int a=0;a<N&&!hit;a++){
     int b=q[a];if(b==255||b<a)continue;
     for(int c:neigh[a]){
      int d=q[c];if(c==b||d==255||d==a||!adj[b][d])continue;
      State r=q;r[a]=c;r[c]=a;r[b]=d;r[d]=b;
      if(is_target(r)||good.count(r)){hit=true;break;}
      if(seen.insert(r).second)queue.push_back(r);
     }
    }
   }
   visited+=seen.size();max_search=std::max(max_search,(uint64_t)seen.size());
   if(!hit){passed=false;bad=m;bad_ports=ports;return;}
   good.insert(seen.begin(),seen.end());
  };
  std::function<void(uint64_t)>enumerate=[&](uint64_t rem){
   if(!passed)return;if(!rem){verify(s);return;}
   // Highest free vertex: a deliberately different enumeration order.
   int a=63-__builtin_clzll(rem);
   for(int b:neigh[a])if(rem>>b&1){s[a]=b;s[b]=a;enumerate(rem^(1ULL<<a)^(1ULL<<b));s[a]=s[b]=255;}
  };
  enumerate(available);
  if(cases%2048==0)std::cout<<"cases="<<cases<<" initial="<<starts<<" searches="<<visited<<std::endl;
 }
 double seconds=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
 std::string text="{\"implementation\":\"independent-partner-rewiring\",\"mode\":\""+mode+"\",\"passed\":"+(passed?"true":"false")+",\"boundary_cases\":"+std::to_string(cases)+",\"initial_states\":"+std::to_string(starts)+",\"search_states\":"+std::to_string(visited)+",\"largest_search\":"+std::to_string(max_search)+",\"seconds\":"+std::to_string(seconds)+"}";
 std::ofstream(output)<<text<<'\n';std::cout<<text<<std::endl;return passed?0:1;
}
