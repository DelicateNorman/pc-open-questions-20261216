// Uniform fully packed 4^3 torus. First-empty-site exact cover.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <vector>
using Mask = std::uint64_t;
using Triple = std::array<int,3>;
struct Plate { Mask bits; Triple sign; };
std::vector<Plate> at[64];
std::map<Triple,long long> hist;

void visit(Mask free, Triple p) {
    if (!free) {
        for (auto& v:p) v=std::abs(v);
        std::sort(p.begin(),p.end());
        hist[p]+=12; // 3 orientations times 4 corners at 0
        return;
    }
    int k=std::countr_zero(free);
    for (const auto& a:at[k]) if ((free & a.bits)==a.bits)
        visit(free^a.bits,{p[0]+a.sign[0],p[1]+a.sign[1],p[2]+a.sign[2]});
}
int main() {
    for(int h=0;h<64;h++) for(int n=0;n<3;n++) {
        Triple xyz{h%4,h/4%4,h/16}, sign{};
        for (int i=0;i<3;i++) sign[i]=1-2*(xyz[i]%2);
        Mask m=0;
        for (int j=0;j<4;j++) {
            auto a=xyz;
            a[(n+1)%3]+=j%2;
            a[(n+2)%3]+=j/2;
            int b=a[0]%4+4*(a[1]%4)+16*(a[2]%4);
            m|=Mask{1}<<b;
        }
        assert(std::popcount(m)==4);
        for(int t=0;t<64;t++) if ((m>>t)&1) at[t].push_back({m,sign});
    }
    for (auto& v:at) assert(v.size()==12);
    auto q=at[0].front();
    visit(~q.bits,q.sign);
    for(auto& [k,c]:hist) std::cout<<k[0]<<' '<<k[1]<<' '<<k[2]<<' '<<c<<'\n';
}
