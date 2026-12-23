// V21-K: randomized four-field repartitioning neighborhood.
// Build: g++ -O3 -std=c++17 -o sf49_repair tools/sf49_repair.cpp
#include <algorithm>
#include <array>
#include <bitset>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
using Field=array<int,6>; using Portfolio=array<Field,48>;
int pid(int a,int b){if(a>b)swap(a,b);return a*49+b;}
bool readP(const string&fn,Portfolio&p){ifstream in(fn);string s;if(!in||!getline(in,s))return false;for(int i=0;i<48;i++){if(!getline(in,s))return false;replace(s.begin(),s.end(),';',',');stringstream q(s);string z;getline(q,z,',');for(int j=0;j<6;j++){if(!getline(q,z,','))return false;p[i][j]=stoi(z);}}return true;}
bool valid(const Portfolio&p){bitset<2401> seen;array<int,50>u{};for(auto f:p){for(int i=0;i<6;i++){if(f[i]<1||f[i]>49)return false;for(int j=0;j<i;j++)if(f[i]==f[j])return false;u[f[i]]++;}for(int i=0;i<6;i++)for(int j=0;j<i;j++){int k=pid(f[i],f[j]);if(seen[k])return false;seen[k]=1;}}for(int n=1;n<=49;n++)if(u[n]<5||u[n]>6)return false;return true;}
int hit(const Field&f,uint64_t m){int h=0;for(int x:f)h+=(m>>(x-1))&1;return h;}
uint64_t drawMask(mt19937_64&r){array<int,49>a; iota(a.begin(),a.end(),1);for(int i=0;i<6;i++){uniform_int_distribution<int>d(i,48);swap(a[i],a[d(r)]);}uint64_t m=0;for(int i=0;i<6;i++)m|=1ULL<<(a[i]-1);return m;}
int score(const Portfolio&p,const vector<uint64_t>&draws){int s=0;for(auto m:draws){int best=0;for(auto&f:p)best=max(best,hit(f,m));s+=(best>=3);}return s;}
int main(int argc,char**argv){
 if(argc<3){cerr<<"usage: sf49_repair portfolio-v17.csv trials [sample=30000] [seed=20261223]\n";return 2;}
 Portfolio base;if(!readP(argv[1],base)||!valid(base)){cerr<<"invalid input portfolio\n";return 2;}
 int trials=stoi(argv[2]),ns=argc>3?stoi(argv[3]):30000;uint64_t seed=argc>4?stoull(argv[4]):20261223;
 mt19937_64 rng(seed),dr(seed^0x9e3779b97f4a7c15ULL);vector<uint64_t>draws;draws.reserve(ns);for(int i=0;i<ns;i++)draws.push_back(drawMask(dr));
 int baseline=score(base,draws),best=baseline,accepted=0,validCount=0;Portfolio bestP=base;
 uniform_int_distribution<int>pick(0,47);
 for(int t=0;t<trials;t++){
  array<int,4>ix;for(int j=0;j<4;j++){do{ix[j]=pick(rng);}while(find(ix.begin(),ix.begin()+j,ix[j])!=ix.begin()+j);}
  vector<int>slots;for(int j=0;j<4;j++)for(int x:base[ix[j]])slots.push_back(x);
  shuffle(slots.begin(),slots.end(),rng);Portfolio cand=base;bool ok=true;
  bitset<2401>used;for(int i=0;i<48;i++)if(find(ix.begin(),ix.end(),i)==ix.end())for(int a=0;a<6;a++)for(int b=0;b<a;b++)used[pid(cand[i][a],cand[i][b])]=1;
  for(int j=0;j<4&&ok;j++){Field f;copy_n(slots.begin()+6*j,6,f.begin());sort(f.begin(),f.end());if(adjacent_find(f.begin(),f.end())!=f.end()){ok=false;break;}for(int a=0;a<6&&ok;a++)for(int b=0;b<a;b++){int k=pid(f[a],f[b]);if(used[k]){ok=false;break;}used[k]=1;}cand[ix[j]]=f;}
  if(!ok||!valid(cand))continue;validCount++;int sc=score(cand,draws);if(sc>best){best=sc;bestP=cand;accepted++;ofstream out("sf49-repair-candidate.csv");out<<"Field;Zahl1;Zahl2;Zahl3;Zahl4;Zahl5;Zahl6\n";for(int i=0;i<48;i++){out<<i+1;for(int x:bestP[i])out<<';'<<x;out<<'\n';}}
 }
 cout<<"seed="<<seed<<" trials="<<trials<<" sample="<<ns<<" baseline_ge3="<<baseline<<" structurally_valid="<<validCount<<" best_ge3="<<best<<" record_candidates="<<accepted<<"\n";
 cout<<"Screening only. Run exact full enumeration before accepting any candidate.\n";
}
