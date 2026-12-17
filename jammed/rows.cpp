// Second enumeration for the checker and optional coefficient search.
// Use seven-bit rows. Identify square patterns under the dihedral group.
#include <cstdint>
#include <iostream>
#include <vector>
#include <map>
#include <tuple>
#include <algorithm>
using namespace std;
using U=uint64_t;
using P=pair<U,U>;
int n;
U rowmask, full, top, frame, small, inner, shortinner, sides;
U E(U b){return b|(b<<n)|(b>>n)|((b&~sides)<<1)|((b&~(sides>>(n-1)))>>1);}
vector<U> rows;
map<P,int> id;
vector<long long> cnt,occ;
// Keys are pairs (boundary occupancy, uncovered sites) in row-major order.
map<P,int> eq;
vector<tuple<int,int,int>> cells;
U flip(U b,int h){
 U out=0;
 for(int i=0;i<h;i++){out=(out<<n)|(b&rowmask);b>>=n;}
 return out;
}
U mirror(U b){
 U out=0;
 for(int i=0;i<n;i++)out|=(((b>>i)&(sides>>(n-1)))<<(n-1-i));
 return out;
}
U tr(U b){
 U r=0;
 while(b){
    int i=__builtin_ctzll(b);
    r|=1ULL<<((i%n)*n+(i/n));
    b&=b-1;
 }
 return r;
}
P canon(P p){
 P a{mirror(p.first),mirror(p.second)};
 return min(a,p);
}
bool bad(U y){
 // side interiors requiring two adjacent exterior sites
 U mask=rowmask&~(1ULL|(1ULL<<(n-1)));
 mask|=mask<<((n-1)*n);
 y&=mask;
 return y&(y<<1);
}
void add(U a){
 U b=tr(a),c=flip(a,n),d=flip(b,n);
 U O[8]={a,b,c,d,mirror(a),mirror(b),mirror(c),mirror(d)};
 if(*min_element(O,O+8)!=a)return;
 U need=full&~E(a);
 if(bad(need)||bad(tr(need)))return;
 // D4 class of the boundary pair, without identifying internal states.
 P key{full,0};
 for(U x:O)key=min(key,P{x&frame,full&~E(x)});
 int col=id.emplace(key,id.size()).first->second;
 if(col==(int)cnt.size()){cnt.push_back(0);occ.push_back(0);}
 sort(O,O+8);
 U* end=unique(O,O+8);
 for(U* it=O;it<end;it++){
    U x=*it;
    cnt[col]++;
    occ[col]+=__builtin_popcountll(x);
    // Difference of the same antisymmetric function on opposite strips.
    int q=1;
    for(U y:{x&small,x>>n}){
        P u=canon({y&(small^shortinner),small&~E(y)});
        P v=canon({flip(u.first,n-1),flip(u.second,n-1)});
        if(u!=v){
           int i=eq.emplace(min(u,v),eq.size()).first->second;
           cells.emplace_back(i,col,u<v?q:-q);
        }
        q=-1;
    }
 }
}
// Appending a row finishes all coverage tests on the previous interior row.
void extend(U prefix,int h){
 if(h==n){add(prefix);return;}
 U prev=(prefix>>((h-1)*n))&rowmask;
 for(U r:rows){
    if(prev&r)continue;
    U x=prefix|(r<<(h*n));
    if(h>1 && (inner & (rowmask<<((h-1)*n)) & ~E(x)))continue;
    extend(x,h+1);
 }
}
int main(){
 n=7;
 rowmask=(1ULL<<n)-1; full=(1ULL<<(n*n))-1;
 small=full>>n;top=rowmask<<((n-1)*n);
 for(int i=0;i<n;i++)sides|=1ULL<<(n*i+n-1);
 inner=full&~(sides|(sides>>(n-1))|top|rowmask);frame=full^inner;
 shortinner=inner&~(top>>n);
 for(U x=0;x<=rowmask;x++)if(!(x&(x<<1)))rows.push_back(x);
 for(U x:rows)extend(x,1);
 cerr<<eq.size()<<" rows "<<id.size()<<" cols "<<cells.size()<<" terms\n";
 cout<<eq.size()<<" "<<id.size()<<"\n";
 for(auto [p,col]:id)cout<<col<<" "<<p.first<<" "<<p.second<<" "<<cnt[col]<<" "<<occ[col]<<"\n";
 for(auto [p,i]:eq)cout<<i<<" "<<p.first<<" "<<p.second<<"\n";
 sort(cells.begin(),cells.end());
 for(size_t k=0;k<cells.size();){
   auto [a,b,v]=cells[k++];
   while(k<cells.size()&&get<0>(cells[k])==a&&get<1>(cells[k])==b)
      v+=get<2>(cells[k++]);
   if(v)cout<<a<<" "<<b<<" "<<v<<"\n";
 }
}
