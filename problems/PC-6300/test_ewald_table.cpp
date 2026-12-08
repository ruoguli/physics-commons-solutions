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
 std::mt19937_64 g(630009);std::uniform_real_distribution<double>u(0,1);
 Parameters p;p.r_index=20;p.k_index=6;
 perturbed_2D_ewald_HEG pot;
 auto t0=std::chrono::steady_clock::now();pot.init(&p);auto t1=std::chrono::steady_clock::now();
 double maxabs=0,maxscaled=0;int count=0;
 for(int i=0;i<100000;i++){
  Bead a{u(g),u(g)},b{u(g),u(g)};
  double exact=pot.pair_interaction_regrouped(&a,&b),table=pot.pair_interaction(&a,&b);
  maxabs=std::max(maxabs,std::abs(table-exact));maxscaled=std::max(maxscaled,std::abs(table-exact)/(1+std::abs(exact)));count++;
 }
 for(double x:{1e-8,1e-6,0.0001,0.1,0.49,0.5,0.99999})for(double y:{0.0,1e-8,0.1,0.5,0.99}){
  Bead a{x,y},b{0,0};
  double exact=pot.pair_interaction_regrouped(&a,&b),table=pot.pair_interaction(&a,&b);
  maxscaled=std::max(maxscaled,std::abs(table-exact)/(1+std::abs(exact)));
 }
 auto t2=std::chrono::steady_clock::now();volatile double sink=0;
 for(int i=0;i<1000000;i++){Bead a{u(g),u(g)},b{u(g),u(g)};sink+=pot.pair_interaction(&a,&b);}
 auto t3=std::chrono::steady_clock::now();
 std::cout<<std::setprecision(17)<<"{\"pairs\":"<<count<<",\"max_absolute_error\":"<<maxabs<<",\"max_scaled_error\":"<<maxscaled<<",\"build_seconds\":"<<std::chrono::duration<double>(t1-t0).count()<<",\"million_calls_seconds\":"<<std::chrono::duration<double>(t3-t2).count()<<"}\n";
 return maxabs<1e-9 && maxscaled<1e-9?0:1;
}
