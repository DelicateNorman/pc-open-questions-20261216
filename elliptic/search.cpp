// Generate an assignment only. The verifier does not use this search.
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <random>
#include <vector>
#include <algorithm>
using namespace std;

int Y(int a){ return __builtin_popcount(a & (a>>5)); }
struct Line { int a,b,c,bad; };
int main(int argc,char** argv){
    const int runs = argc>1 ? stoi(argv[1]):40;
    const int steps = argc>2 ? stoi(argv[2]):30000;
    int best=19636;
    mt19937 rng(261026465);
    vector<int> P;
    for (int a=1;a<1024;a++)
        if (!((Y(a)^a^(a>>5))&1)) P.push_back(a);
    vector<Line> L;
    vector<int> incident[1024];
    bool belongs[1024]={};
    for(int x:P)belongs[x]=true;
    for(int a:P)for(int b:P)if(a<b && b<(a^b) && belongs[a^b]){
        int c=a^b;
        int e=Y(a)+Y(b)-Y(c)+2*__builtin_popcount((a>>5)&b);
        for(int x:{a,b,c})incident[x].push_back(L.size());
        L.push_back({a,b,c,(e%4!=0)});
    }
    if(P.size()!=495 || L.size()!=19635)return 2;
    for(int run=0;run<runs;run++){
        int bit[1024]={},count[1024]={},blocked[1024]={},cost=0;
        vector<int> wrong;
        for(int a:P)bit[a]=rng()&1;
        for(auto l:L){
            int v=l.bad^bit[l.a]^bit[l.b]^bit[l.c];
            wrong.push_back(v);cost+=v;
            for(int a:{l.a,l.b,l.c})count[a]+=v;
        }
        int hold=4+int(rng()%30);
        for(int it=0;it<steps;it++){
            int pick=0, top=-1, ties=0;
            for(int a:P)if(count[a]>=top && blocked[a]<=it){
                if(count[a]>top){top=count[a];pick=a;ties=1;}
                else if(rng()%(++ties)==0)pick=a;
            }
            bit[pick]^=1;
            blocked[pick]=it+hold+rng()%11;
            cost+=119-2*top;
            for(int j:incident[pick]){
                int d=2*(wrong[j]^=1)-1;
                const auto &l=L[j];
                count[l.a]+=d;count[l.b]+=d;count[l.c]+=d;
            }
            if(cost<best){
                best=cost;
                if(best<=7170){
                    cout<<best<<" "<<run<<" "<<it<<" ";
                    for(int a:P)cout<<bit[a];
                    cout<<endl;
                }
            }
        }
    }
    cerr<<"best "<<best<<endl;
}
