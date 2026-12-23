// V21-M5: constraint-guided five-field repartitioning by backtracking.
// Search scores are screening-only; candidates must pass exhaustive 6/49 enumeration.
// Preserves the 30-slot multiset of five source fields and all 43 untouched fields.
// Every inserted field is checked against the already-used pair set immediately.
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
static int pairId(int a,int b){if(a>b)swap(a,b);return a*49+b;}
static bool readP(const string&fn,Portfolio&p){
 ifstream in(fn);string s;if(!in||!getline(in,s))return false;
 for(int i=0;i<48;i++){if(!getline(in,s))return false;replace(s.begin(),s.end(),';',',');stringstream q(s);string z;getline(q,z,',');for(int j=0;j<6;j++){if(!getline(q,z,','))return false;p[i][j]=stoi(z);}}
 return true;
}
static bool valid(const Portfolio&p){
 bitset<2402> seen;array<int,50>u{};
 for(auto f:p){for(int i=0;i<6;i++){if(f[i]<1||f[i]>49)return false;for(int j=0;j<i;j++)if(f[i]==f[j])return false;u[f[i]]++;}
  for(int i=0;i<6;i++)for(int j=0;j<i;j++){int k=pairId(f[i],f[j]);if(seen[k])return false;seen[k]=1;}}
 for(int n=1;n<=49;n++)if(u[n]<5||u[n]>6)return false;return true;
}
static bool sameSlots(const Portfolio&base,const Portfolio&cand,const array<int,5>&ix){array<int,50>a{},b{};for(int id:ix){for(int x:base[id])a[x]++;for(int x:cand[id])b[x]++;}return a==b;}
static int score(const Portfolio&p,const vector<uint64_t>&draws){int s=0;for(uint64_t m:draws){int best=0;for(const auto&f:p){int h=0;for(int x:f)h+=(m>>(x-1))&1;best=max(best,h);}s+=(best>=3);}return s;}
static uint64_t drawMask(mt19937_64&r){array<int,49>a;iota(a.begin(),a.end(),1);for(int i=0;i<6;i++){uniform_int_distribution<int>d(i,48);swap(a[i],a[d(r)]);}uint64_t m=0;for(int i=0;i<6;i++)m|=1ULL<<(a[i]-1);return m;}

struct Solver {
 array<int,30> slots{}; array<int,5> target{}; Portfolio candidate{};
 bitset<2402> pairs; bitset<30> usedSlots; long long nodes=0; long long nodeLimit=0; bool found=false;
 bool dfs(int group,int start,vector<int>&chosen){
  if(found||nodes++>=nodeLimit)return found;
  if(group==5){found=true;return true;}
  if(chosen.size()==6){
   Field f{};for(int i=0;i<6;i++)f[i]=chosen[i];sort(f.begin(),f.end());
   candidate[target[group]]=f;
   vector<int> next;if(dfs(group+1,0,next))return true;
   for(int i=0;i<6;i++)for(int j=0;j<i;j++)pairs.reset(pairId(f[i],f[j]));
   return false;
  }
  int need=6-(int)chosen.size();
  // Enumerate distinct slot-index combinations; equal values are skipped at each depth.
  int prev=-1;
  for(int i=start;i<=30-need;i++){
   if(usedSlots[i])continue;int v=slots[i];if(v==prev)continue;prev=v;
   bool duplicate=false;for(int x:chosen)if(x==v){duplicate=true;break;}if(duplicate)continue;
   vector<int> added;
   bool ok=true;
   for(int x:chosen){int k=pairId(x,v);if(pairs[k]){ok=false;break;}added.push_back(k);}
   if(!ok)continue;
   for(int k:added)pairs.set(k);
   usedSlots.set(i);chosen.push_back(v);
   if(dfs(group,i+1,chosen))return true;
   chosen.pop_back();usedSlots.reset(i);for(int k:added)pairs.reset(k);
  }
  return false;
 }
 bool solve(){
  vector<int> chosen;return dfs(0,0,chosen);
 }
};
int main(int argc,char**argv){
 if(argc<3){cerr<<"usage: sf49_repair5 portfolio-v21m.csv restarts [sample=30000] [seed=20261223] [node_limit=2000000]\n";return 2;}
 Portfolio base;if(!readP(argv[1],base)||!valid(base)){cerr<<"invalid input portfolio\n";return 2;}
 int rest=stoi(argv[2]),ns=argc>3?stoi(argv[3]):30000;uint64_t seed=argc>4?stoull(argv[4]):20261223;long long limit=argc>5?stoll(argv[5]):2000000;
 mt19937_64 rng(seed),dr(seed^0x9e3779b97f4a7c15ULL);vector<uint64_t>draws;draws.reserve(ns);for(int i=0;i<ns;i++)draws.push_back(drawMask(dr));
 int baseline=score(base,draws),candidateBest=-1,validCount=0,solutions=0;Portfolio bestP=base;long long totalNodes=0;
 uniform_int_distribution<int>pick(0,47);
 for(int t=0;t<rest;t++){
  array<int,5>ix;for(int j=0;j<5;j++){do{ix[j]=pick(rng);}while(find(ix.begin(),ix.begin()+j,ix[j])!=ix.begin()+j);}
  Solver s;s.target=ix;s.nodeLimit=limit;
  // Copy the five source fields' 30 values into a flat multiset, then sort for duplicate pruning.
  int pos=0;for(int j=0;j<5;j++)for(int x:base[ix[j]])s.slots[pos++]=x;
  // Randomize the value order per restart while keeping equal values adjacent.
  // This changes the first feasible partition explored without changing the 30-slot multiset.
  array<int,49> valueOrder{};iota(valueOrder.begin(),valueOrder.end(),1);shuffle(valueOrder.begin(),valueOrder.end(),rng);
  array<int,50> rank{};for(int i=0;i<49;i++)rank[valueOrder[i]]=i;
  sort(s.slots.begin(),s.slots.end(),[&](int a,int b){return rank[a]<rank[b];});
  s.candidate=base;
  for(int i=0;i<48;i++)if(find(ix.begin(),ix.end(),i)==ix.end())for(int a=0;a<6;a++)for(int b=0;b<a;b++)s.pairs.set(pairId(base[i][a],base[i][b]));
  if(!s.solve()){totalNodes+=s.nodes;continue;}
  totalNodes+=s.nodes;solutions++;Portfolio cand=s.candidate;if(!valid(cand)||!sameSlots(base,cand,ix))continue;validCount++;
  int sc=score(cand,draws);if(sc>candidateBest){candidateBest=sc;bestP=cand;ofstream out("sf49-repair-candidate.csv");out<<"Field;Zahl1;Zahl2;Zahl3;Zahl4;Zahl5;Zahl6\n";for(int i=0;i<48;i++){out<<i+1;for(int x:bestP[i])out<<';'<<x;out<<'\n';}}
 }
 cout<<"seed="<<seed<<" restarts="<<rest<<" sample="<<ns<<" node_limit="<<limit<<" baseline_ge3="<<baseline<<" solutions="<<solutions<<" valid_candidates="<<validCount<<" best_candidate_ge3="<<candidateBest<<" candidate_delta="<<(candidateBest-baseline)<<" total_nodes="<<totalNodes<<"\n";
 cout<<"Screening only; exact enumeration is mandatory for every candidate.\n";
}
