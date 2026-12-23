#include <algorithm>
#include <array>
#include <bitset>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <random>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
using Field=array<int,6>; using Portfolio=array<Field,48>;
static int pairId(int a,int b){ if(a>b) swap(a,b); return a*49+b; }
static bool valid(const Portfolio&p){
 bitset<2402> pairs; array<int,50> use{};
 for(auto f:p){
  for(int i=0;i<6;i++){if(f[i]<1||f[i]>49)return false;for(int j=0;j<i;j++)if(f[i]==f[j])return false;use[f[i]]++;}
  for(int i=0;i<6;i++)for(int j=0;j<i;j++){int k=pairId(f[i],f[j]);if(pairs[k])return false;pairs[k]=1;}
 }
 for(int n=1;n<=49;n++)if(use[n]<5||use[n]>6)return false;
 return true;
}
static bool validRelaxed(const Portfolio&p,int&distinctPairs){
 bitset<2402> pairs;array<int,50> use{};
 for(auto f:p){
  for(int i=0;i<6;i++){if(f[i]<1||f[i]>49)return false;for(int j=0;j<i;j++)if(f[i]==f[j])return false;use[f[i]]++;}
  for(int i=0;i<6;i++)for(int j=0;j<i;j++)pairs.set(pairId(f[i],f[j]));
 }
 for(int n=1;n<=49;n++)if(use[n]<5||use[n]>6)return false;
 distinctPairs=(int)pairs.count();return true;
}
static bool readCsv(const string&path,Portfolio&p){
 ifstream in(path);if(!in)return false;string line;getline(in,line);
 for(int i=0;i<48;i++){if(!getline(in,line))return false;replace(line.begin(),line.end(),';',',');stringstream ss(line);string x;getline(ss,x,',');for(int j=0;j<6;j++){if(!getline(ss,x,','))return false;p[i][j]=stoi(x);}}
 return true;
}
static int hits(const Field&a,const Field&b){int h=0;for(int x:a)for(int y:b)h+=(x==y);return h;}
int main(int argc,char**argv){
 if(argc<2){cerr<<"usage: sf49_audit validate|exact|validate-relaxed|exact-relaxed|search portfolio.csv [restarts] [sample] [seed]\n";return 2;}
 string mode=argv[1];Portfolio p;
 if(mode=="validate"||mode=="exact"||mode=="validate-relaxed"||mode=="exact-relaxed"){
  if(argc<3||!readCsv(argv[2],p)){cerr<<"cannot read portfolio\n";return 2;}
  bool relaxed=(mode=="validate-relaxed"||mode=="exact-relaxed");
  int distinctPairs=0;
  if(relaxed){if(!validRelaxed(p,distinctPairs)){cerr<<"portfolio violates relaxed field or number-balance constraints\n";return 1;}}
  else if(!valid(p)){cerr<<"portfolio violates structure constraints\n";return 1;}
  if(mode=="validate"){cout<<"valid=true fields=48 numbers_per_field=6 distinct_pairs=720 balanced_usage=true\n";return 0;}
  if(mode=="validate-relaxed"){cout<<"valid=true fields=48 numbers_per_field=6 distinct_pairs="<<distinctPairs<<" duplicate_pair_occurrences="<<(720-distinctPairs)<<" balanced_usage=true relaxed_pair_uniqueness=true\n";return 0;}
  array<uint64_t,7> hist{};
  for(int a=1;a<=44;a++)for(int b=a+1;b<=45;b++)for(int c=b+1;c<=46;c++)for(int d=c+1;d<=47;d++)for(int e=d+1;e<=48;e++)for(int f=e+1;f<=49;f++){
   Field draw={a,b,c,d,e,f};int best=0;for(auto q:p){int h=hits(draw,q);if(h>best)best=h;if(best==6)break;}hist[best]++;
  }
  uint64_t total=0;for(int i=0;i<=6;i++){total+=hist[i];cout<<i<<":"<<hist[i]<<"\n";}
  cout<<"total="<<total<<" ge3="<<(hist[3]+hist[4]+hist[5]+hist[6])<<" ge4="<<(hist[4]+hist[5]+hist[6])<<" ge5="<<(hist[5]+hist[6])<<" six="<<hist[6];
  if(relaxed)cout<<" distinct_pairs="<<distinctPairs<<" duplicate_pair_occurrences="<<(720-distinctPairs);
  cout<<"\\n";
  return total==13983816?0:1;
 }
 if(mode=="search"){
  int rest=argc>2?stoi(argv[2]):100;int ns=argc>3?stoi(argv[3]):50000;uint64_t seed=argc>4?stoull(argv[4]):20261223;
  mt19937_64 rng(seed);int structurally_valid=0;
  // Randomized greedy construction prototype. It is intentionally not treated as an optimizer
  // unless it finds a complete portfolio that passes the validator.
  for(int trial=0;trial<rest;trial++){
   Portfolio cand{};bitset<2402> pairs;array<int,50> use{};bool ok=true;
   for(int fi=0;fi<48&&ok;fi++){bool placed=false;
    for(int attempt=0;attempt<20000&&!placed;attempt++){vector<int> pool;for(int n=1;n<=49;n++)if(use[n]<6)pool.push_back(n);shuffle(pool.begin(),pool.end(),rng);if(pool.size()<6)break;Field f;copy_n(pool.begin(),6,f.begin());sort(f.begin(),f.end());bool good=true;for(int i=0;i<6&&good;i++)for(int j=0;j<i;j++)if(pairs[pairId(f[i],f[j])])good=false;if(!good)continue;for(int n:f)use[n]++;for(int i=0;i<6;i++)for(int j=0;j<i;j++)pairs[pairId(f[i],f[j])]=1;cand[fi]=f;placed=true;
    }if(!placed)ok=false;
   }
   if(ok&&valid(cand)){structurally_valid++;ofstream out("candidate.csv");out<<"Field;Zahl1;Zahl2;Zahl3;Zahl4;Zahl5;Zahl6\n";for(int i=0;i<48;i++){out<<i+1;for(int x:cand[i])out<<';'<<x;out<<'\n';}}
  }
  cout<<"trials="<<rest<<" complete_valid_portfolios="<<structurally_valid<<" seed="<<seed<<"\n";
  cout<<"This mode is a greedy construction prototype, not a proven optimizer. Every result requires exact mode.\n";
  return structurally_valid?0:1;
 }
 return 2;
}
