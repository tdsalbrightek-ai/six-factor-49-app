// V21-M: constraint-guided four-field repartitioning by backtracking.
// Search scores are screening-only; candidates must pass exhaustive 6/49 enumeration.
// Preserves the 24-slot multiset of four source fields and all 44 untouched fields.
// Every inserted field is checked against the already-used pair set immediately.
#include <algorithm>
#include <array>
#include <bitset>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <iomanip>
#include <numeric>
#include <random>
#include <sstream>
#include <set>
#include <map>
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
static bool sameSlots(const Portfolio&base,const Portfolio&cand,const array<int,4>&ix){array<int,50>a{},b{};for(int id:ix){for(int x:base[id])a[x]++;for(int x:cand[id])b[x]++;}return a==b;}
static int score(const Portfolio&p,const vector<uint64_t>&draws){int s=0;for(uint64_t m:draws){int best=0;for(const auto&f:p){int h=0;for(int x:f)h+=(m>>(x-1))&1;best=max(best,h);}s+=(best>=3);}return s;}
static uint64_t drawMask(mt19937_64&r){array<int,49>a;iota(a.begin(),a.end(),1);for(int i=0;i<6;i++){uniform_int_distribution<int>d(i,48);swap(a[i],a[d(r)]);}uint64_t m=0;for(int i=0;i<6;i++)m|=1ULL<<(a[i]-1);return m;}



struct ForcedSolver {
 vector<int> slots,target; Portfolio candidate{}; bitset<2402> pairs; vector<bool> usedSlots;
 int groups=0; long long nodes=0,nodeLimit=0; bool found=false;
 bool dfs(int group,int start,vector<int>&chosen){
  if(found||nodes++>=nodeLimit)return found;
  if(group==groups){found=true;return true;}
  if(chosen.size()==6){
   Field f{};for(int i=0;i<6;i++)f[i]=chosen[i];sort(f.begin(),f.end());
   candidate[target[group]]=f;
   vector<int> next;if(dfs(group+1,0,next))return true;
   for(int i=0;i<6;i++)for(int j=0;j<i;j++)pairs.reset(pairId(f[i],f[j]));
   return false;
  }
  int need=6-(int)chosen.size();int prev=-1;
  for(int i=start;i<=(int)slots.size()-need;i++){
   if(usedSlots[i])continue;
   int v=slots[i];if(v==prev)continue;prev=v;
   bool duplicate=false;for(int x:chosen)if(x==v){duplicate=true;break;}if(duplicate)continue;
   vector<int> added;bool ok=true;
   for(int x:chosen){int k=pairId(x,v);if(pairs[k]){ok=false;break;}added.push_back(k);}
   if(!ok)continue;
   for(int k:added)pairs.set(k);
   usedSlots[i]=true;chosen.push_back(v);
   if(dfs(group,i+1,chosen))return true;
   chosen.pop_back();usedSlots[i]=false;for(int k:added)pairs.reset(k);
  }
  return false;
 }
 bool solve(){usedSlots.assign(slots.size(),false);vector<int> chosen;return dfs(0,0,chosen);}
};
static void writePortfolio(const string&fn,const Portfolio&p){
 ofstream out(fn);out<<"Field;Zahl1;Zahl2;Zahl3;Zahl4;Zahl5;Zahl6\n";
 for(int i=0;i<48;i++){out<<i+1;for(int x:p[i])out<<';'<<x;out<<'\n';}
}
struct HistoricalDraw {string date,type;Field numbers;vector<int> target;int bestHits=0;};
struct CandidateEntry {int sample;Portfolio portfolio;string date,type;Field historical;vector<int> target;int bestHits;};
int main(int argc,char**argv){
 if(argc<3){cerr<<"usage: sf49_historical_sixer_top portfolio.csv complete-draws.csv [restarts_per_draw=50] [sample=40000] [seed=20270320] [node_limit=30000] [top_k=20]\n";return 2;}
 Portfolio base;if(!readP(argv[1],base)||!valid(base)){cerr<<"invalid base portfolio\n";return 2;}
 int restarts=argc>3?stoi(argv[3]):50;int ns=argc>4?stoi(argv[4]):40000;uint64_t seed=argc>5?stoull(argv[5]):20270320;long long nodeLimit=argc>6?stoll(argv[6]):30000;int topK=argc>7?stoi(argv[7]):20;
 if(restarts<1||ns<1||nodeLimit<1||topK<1){cerr<<"search parameters must be positive\n";return 2;}
 array<array<int,50>,50> owner{};for(auto&r:owner)r.fill(-1);
 for(int i=0;i<48;i++)for(int a=0;a<6;a++)for(int b=0;b<a;b++){owner[base[i][a]][base[i][b]]=i;owner[base[i][b]][base[i][a]]=i;}
 vector<HistoricalDraw> historical;
 ifstream in(argv[2]);if(!in){cerr<<"cannot open draw file\n";return 2;}
 string line;getline(in,line);set<Field> seen;map<int,int> ownerDist,bestHitDist;
 while(getline(in,line)){
  vector<string>f;stringstream ss(line);string x;while(getline(ss,x,';'))f.push_back(x);if(f.size()<8)continue;
  HistoricalDraw d;d.date=f[0];d.type=f[1];
  for(int i=0;i<6;i++)d.numbers[i]=stoi(f[i+2]);sort(d.numbers.begin(),d.numbers.end());
  if(!seen.insert(d.numbers).second)continue;
  set<int> owners,present;
  for(int a=0;a<6;a++)for(int b=0;b<a;b++)if(owner[d.numbers[a]][d.numbers[b]]>=0)owners.insert(owner[d.numbers[a]][d.numbers[b]]);
  ownerDist[(int)owners.size()]++;
  for(int idx:owners)for(int n:base[idx])present.insert(n);
  bool allPresent=true;for(int n:d.numbers)if(!present.count(n))allPresent=false;
  for(const auto&field:base){int hits=0;for(int n:field)if(find(d.numbers.begin(),d.numbers.end(),n)!=d.numbers.end())hits++;d.bestHits=max(d.bestHits,hits);}
  if(owners.size()>=4&&owners.size()<=5)bestHitDist[d.bestHits]++;
  if((owners.size()!=4&&owners.size()!=5)||!allPresent||d.bestHits<4)continue;
  d.target.assign(owners.begin(),owners.end());
  historical.push_back(d);
 }
 sort(historical.begin(),historical.end(),[](const auto&a,const auto&b){if(a.bestHits!=b.bestHits)return a.bestHits>b.bestHits;if(a.target.size()!=b.target.size())return a.target.size()<b.target.size();return a.date<b.date;});
 mt19937_64 rng(seed),dr(seed^0x9e3779b97f4a7c15ULL);vector<uint64_t>draws;draws.reserve(ns);for(int i=0;i<ns;i++)draws.push_back(drawMask(dr));
 vector<CandidateEntry> top;int attempts=0,solutions=0,validCount=0;long long totalNodes=0;
 for(const auto&d:historical){
  vector<int> slots;for(int idx:d.target)for(int n:base[idx])slots.push_back(n);
  bool ok=true;for(int n:d.numbers){auto it=find(slots.begin(),slots.end(),n);if(it==slots.end()){ok=false;break;}slots.erase(it);}
  if(!ok||slots.size()!=6*(int)d.target.size()-6)continue;
  vector<int> outputTargets(d.target.begin()+1,d.target.end());
  for(int restart=0;restart<restarts;restart++){
   attempts++;ForcedSolver s;s.target=outputTargets;s.groups=(int)outputTargets.size();s.candidate=base;s.candidate[d.target[0]]=d.numbers;s.slots=slots;s.nodeLimit=nodeLimit;
   for(int i=0;i<48;i++)if(find(d.target.begin(),d.target.end(),i)==d.target.end())for(int a=0;a<6;a++)for(int b=0;b<a;b++)s.pairs.set(pairId(base[i][a],base[i][b]));
   for(int a=0;a<6;a++)for(int b=0;b<a;b++)s.pairs.set(pairId(d.numbers[a],d.numbers[b]));
   array<int,49> order{};iota(order.begin(),order.end(),1);shuffle(order.begin(),order.end(),rng);array<int,50>rank{};for(int i=0;i<49;i++)rank[order[i]]=i;
   sort(s.slots.begin(),s.slots.end(),[&](int a,int b){return rank[a]<rank[b];});
   if(!s.solve()){totalNodes+=s.nodes;continue;}
   totalNodes+=s.nodes;solutions++;
   if(!valid(s.candidate))continue;
   validCount++;if(find_if(top.begin(),top.end(),[&](const auto&e){return e.portfolio==s.candidate;})!=top.end())continue;
   int sc=score(s.candidate,draws);
   top.push_back({sc,s.candidate,d.date,d.type,d.numbers,d.target,d.bestHits});
   sort(top.begin(),top.end(),[](const auto&a,const auto&b){if(a.sample!=b.sample)return a.sample>b.sample;if(a.date!=b.date)return a.date<b.date;return a.portfolio<b.portfolio;});
   if((int)top.size()>topK)top.pop_back();
  }
 }
 ofstream manifest("historical-sixer-top.tsv");manifest<<"rank\tsample_ge3\tdate\ttype\tnumbers\tbest_previous_hits\tsource_fields\tfile\n";
 for(int i=0;i<(int)top.size();i++){
  stringstream name;name<<"historical-sixer-candidate-"<<setw(3)<<setfill('0')<<(i+1)<<".csv";writePortfolio(name.str(),top[i].portfolio);
  manifest<<(i+1)<<"\t"<<top[i].sample<<"\t"<<top[i].date<<"\t"<<top[i].type<<"\t";
  for(int j=0;j<6;j++){if(j)manifest<<',';manifest<<top[i].historical[j];}
  manifest<<"\t"<<top[i].bestHits<<"\t";
  for(size_t j=0;j<top[i].target.size();j++){if(j)manifest<<',';manifest<<top[i].target[j]+1;}
  manifest<<"\t"<<name.str()<<"\n";
 }
 cout<<"unique_historical_draws="<<seen.size()<<" candidate_draws="<<historical.size()<<" restarts_per_draw="<<restarts<<" sample="<<ns<<" node_limit="<<nodeLimit<<" attempts="<<attempts<<" solutions="<<solutions<<" valid_candidates="<<validCount<<" top_candidates="<<top.size()<<" total_nodes="<<totalNodes<<"\n";
 cout<<"owner_size_distribution";for(auto [k,v]:ownerDist)cout<<" "<<k<<":"<<v;cout<<"\n";
 cout<<"owner4or5_best_hit_distribution";for(auto [k,v]:bestHitDist)cout<<" "<<k<<":"<<v;cout<<"\n";
 cout<<"Each saved candidate contains one historical six-number draw as a field and preserves 48 fields, 720 distinct pairs and 5-6 number balance.\n";
 return 0;
}
