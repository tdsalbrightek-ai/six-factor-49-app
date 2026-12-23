#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <set>
#include <sstream>
#include <string>
#include <vector>
#include <cmath>
using namespace std;
static vector<string> split(const string& s,char d){ vector<string> v; string x; stringstream ss(s); while(getline(ss,x,d))v.push_back(x); return v; }
static int col(const vector<string>& h,const string& n){ for(int i=0;i<(int)h.size();++i)if(h[i]==n)return i; throw runtime_error("Missing column: "+n); }
static uint64_t mask6(const vector<string>& f,const vector<int>& ix){ uint64_t m=0; for(int i:ix){int n=stoi(f.at(i)); if(n<1||n>49)throw runtime_error("number out of range"); m|=1ULL<<(n-1);} if(__builtin_popcountll(m)!=6)throw runtime_error("field must contain six distinct numbers"); return m; }
int main(int argc,char**argv){
 if(argc<4){cerr<<"usage: mc draws.csv portfolio.csv simulations [seed]\n";return 2;}
 int sims=stoi(argv[3]); unsigned long long seed=argc>4?stoull(argv[4]):490049ULL;
 if(sims<1||sims>1000000)throw runtime_error("simulations out of range");
 ifstream df(argv[1]),pf(argv[2]); if(!df||!pf)throw runtime_error("cannot open input");
 string line; getline(df,line); auto dh=split(line,';'); vector<int> di; for(int i=1;i<=6;i++)di.push_back(col(dh,"Zahl_"+to_string(i)));
 vector<uint64_t> draws; while(getline(df,line)){if(line.empty())continue; auto f=split(line,';'); draws.push_back(mask6(f,di));}
 getline(pf,line); auto ph=split(line,';'); vector<int> pi; for(int i=1;i<=6;i++)pi.push_back(col(ph,"Zahl"+to_string(i)));
 vector<uint64_t> base; while(getline(pf,line)){if(line.empty())continue;auto f=split(line,';');base.push_back(mask6(f,pi));}
 if(draws.empty()||base.empty())throw runtime_error("empty input");
 vector<int> observed(7); long long observed_total=0;
 for(auto d:draws){int best=0;for(auto t:base)best=max(best,__builtin_popcountll(d&t));observed[best]++;observed_total+=best;}
 mt19937_64 rng(seed); uniform_int_distribution<int> pick(1,49);
 vector<long long> aggregate(7); vector<double> means; means.reserve(sims);
 for(int s=0;s<sims;s++){
   vector<uint64_t> tips; set<uint64_t> used; tips.reserve(base.size());
   while(tips.size()<base.size()){
     array<int,6>a; for(int i=0;i<6;i++){bool ok; do{a[i]=pick(rng);ok=true;for(int j=0;j<i;j++)if(a[j]==a[i])ok=false;}while(!ok);}
     sort(a.begin(),a.end()); uint64_t m=0;for(int n:a)m|=1ULL<<(n-1);
     if(used.insert(m).second)tips.push_back(m);
   }
   long long total=0; vector<int> dist(7);
   for(auto d:draws){int best=0;for(auto t:tips)best=max(best,__builtin_popcountll(d&t));dist[best]++;total+=best;}
   for(int k=0;k<7;k++)aggregate[k]+=dist[k];
   means.push_back((double)total/draws.size());
 }
 double mean=accumulate(means.begin(),means.end(),0.0)/means.size(), var=0; int ge=0;
 for(double x:means){var+=(x-mean)*(x-mean);if(x>=(double)observed_total/draws.size())ge++;}
 double sd=sqrt(var/means.size());
 cout<<"{\n  \"draws\": "<<draws.size()<<",\n  \"fields\": "<<base.size()<<",\n  \"simulations\": "<<sims<<",\n  \"seed\": "<<seed<<",\n  \"v17_best_hit_counts\": [";
 for(int k=0;k<7;k++)cout<<(k?", ":"")<<observed[k];
 cout<<"],\n  \"random_mean_best_hit_counts\": [";
 for(int k=0;k<7;k++)cout<<(k?", ":"")<<(double)aggregate[k]/sims;
 cout<<"],\n  \"v17_mean_best_hits\": "<<(double)observed_total/draws.size()<<",\n  \"random_mean_best_hits\": "<<mean<<",\n  \"random_sd\": "<<sd<<",\n  \"random_portfolios_ge_v17\": "<<ge<<",\n  \"empirical_upper_tail_fraction\": "<<(double)ge/sims<<",\n  \"warning\": \"Historical conditional comparison only; not prospective evidence if V17 was tuned on these draws.\"\n}\n";
}