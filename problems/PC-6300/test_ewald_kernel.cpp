#include <cmath>
#include <vector>
#include <iostream>
#include <iomanip>
#include <random>
#include <chrono>
#include <algorithm>
#include <cstdlib>
const double pi=std::acos(-1.0);
struct Parameters {
 int N_tot=14,dim=2,k_index=3,r_index=10,n_boxes=1;
 double epsilon=1,kappa_int=std::sqrt(pi),length=1,madelung=0;
 double vq=0,vq2=0,vq3=0;
 int pq_x=0,pq_y=0,pq_x2=0,pq_y2=0,pq_x3=0,pq_y3=0;
};
struct Bead { double x=0,y=0; double get_coord(int i){return i==0?x:y;} };
#include "vendor/ishtar/src/interactions/perturbed_2D_ewald_HEG.hpp"
int main(){
 std::mt19937_64 g(6300);std::uniform_real_distribution<double>u(0,1);
 Parameters p; perturbed_2D_ewald_HEG pot; double maxerr=0,maxrel=0; long count=0;
 for(double alpha:{0.7,1.0,std::sqrt(pi),3.0})for(int k:{2,3,4,6}){
  p.kappa_int=alpha;p.k_index=k;pot.init(&p);
  for(int i=0;i<10000;i++){
   Bead a{u(g),u(g)},b{u(g),u(g)};
   double ref=pot.pair_interaction_reference(&a,&b),fast=pot.pair_interaction(&a,&b);
   maxerr=std::max(maxerr,std::abs(ref-fast));
   maxrel=std::max(maxrel,std::abs(ref-fast)/(1+std::abs(ref)));count++;
  }
 }
 double maxcut=0,meanbias=0;
 Parameters pc=p;pc.kappa_int=std::sqrt(pi);pc.k_index=3;pc.r_index=10;
 Parameters pr=pc;pr.k_index=6;pr.r_index=19; // no interpolation table needed
 perturbed_2D_ewald_HEG small,large;small.init(&pc);large.init(&pr);
 for(int i=0;i<10000;i++){
  Bead a{u(g),u(g)},b{u(g),u(g)};
  double finite=small.pair_interaction_reference(&a,&b);
  double converged=large.pair_interaction_reference(&a,&b);
  maxcut=std::max(maxcut,std::abs(finite-converged));meanbias+=finite-converged;
 }
 std::cerr<<std::setprecision(17)<<"cutoff pairs=10000 max_error_L_times_V="<<maxcut<<" mean_bias="<<meanbias/10000<<"\n";
 p.r_index=10;
 p.kappa_int=std::sqrt(pi);p.k_index=3;pot.init(&p);
 std::vector<Bead>data;for(int i=0;i<100000;i++)data.push_back(Bead{u(g),u(g)});
 Bead b{0.5,0.5};volatile double sink=0;
 auto t0=std::chrono::steady_clock::now();for(auto &a:data)sink+=pot.pair_interaction_reference(&a,&b);
 auto t1=std::chrono::steady_clock::now();for(auto &a:data)sink+=pot.pair_interaction(&a,&b);
 auto t2=std::chrono::steady_clock::now();
 double oldtime=std::chrono::duration<double>(t1-t0).count(),newtime=std::chrono::duration<double>(t2-t1).count();
 std::cout<<std::setprecision(17)<<"{\"pairs\":"<<count<<",\"max_absolute_error\":"<<maxerr<<",\"max_scaled_error\":"<<maxrel<<",\"reference_seconds\":"<<oldtime<<",\"regrouped_seconds\":"<<newtime<<",\"speedup\":"<<oldtime/newtime<<"}\n";
 return maxrel<1e-13?0:1;
}
