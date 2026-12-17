// C++17. Exact signed integer check on oriented 7-by-7 window classes.
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <unordered_map>
using namespace std;
using I = int64_t;
using U = uint64_t;
using Table = unordered_map<U, pair<I,I>>;

constexpr U bit(int r, int c) { return U(1) << (8*r+c); }
U square=0, border=0, odd=0, strip=0, rim=0;
U perm[4][48]{};
Table cuts, cache;

void setup() {
    for(int r=0; r<7; ++r) for(int c=0; c<7; ++c) {
        U z=bit(r,c);
        square |= z;
        if((r+c)%2) odd |= z;
        if(!r || r==6 || !c || c==6) border |= z;
        if(r==6) continue;
        strip |= z;
        if(!r || r==5 || !c || c==6) rim |= z;
    }
    for(int f=0; f<4; ++f) {
        int j=0;
        for(int r=0; r<6; ++r) for(int c=0; c<7; ++c) {
            if(bit(r,c)&rim) {
                int pos = 8*((f&2)?5-r:r)+((f&1)?6-c:c);
                perm[f][pos] = U(1)<<j++;
            }
        }
    }
}

void read_table(const char* name) {
    ifstream in(name);
    if(!in) throw runtime_error("open failed");
    string line;
    while(getline(in,line)) {
        istringstream ss(line);
        I x, y, l, h;
        string more;
        if(!(ss>>x>>y>>l>>h) || (ss>>more) ||
           x<0 || y<0 || x>=(1<<22) || y>=(1<<22) || (x&y) ||
           l < -30000 || l > 30000 || h < -30000 || h > 30000)
            throw runtime_error("bad record");
        U key = (U(x)<<22) + y;
        if(!cuts.emplace(key,make_pair(l,h)).second)
            throw runtime_error("duplicate pair");
    }
    if(in.bad()) throw runtime_error("read error");
}

U near_sites(U v) {
    // Bit 7 is an unused spacer in every row. Intersect with the board after shifting.
    return (v<<8)|(v>>8)|(v<<1)|(v>>1);
}

U pack(U v,int f) {
    U answer=0;
    for(;v;v&=v-1) answer |= perm[f][__builtin_ctzll(v)];
    return answer;
}

pair<I,I> score(U v) {
    U x=v&rim;
    U y=rim&~(v|near_sites(v));
    auto encode=[&](int f) {return (pack(x,f)<<22)|pack(y,f);};
    U raw=encode(0);
    auto q=cache.find(raw);
    if(q!=cache.end()) return q->second;
    U a=min(raw,encode(1)), b=min(encode(2),encode(3));
    pair<I,I> vout{0,0};
    auto it=cuts.find(min(a,b));
    if(a!=b && it!=cuts.end()) {
        I s=(a<b?1:-1);
        vout={s*it->second.first,s*it->second.second};
    }
    cache.emplace(raw,vout);
    return vout;
}

struct Sum {
    I number=0, mass=0, low=0, high=0;
};
unordered_map<U,Sum> groups;

U transpose(U z) {
    U ans=0;
    for(;z;z&=z-1) {
        int k=__builtin_ctzll(z);
        ans |= bit(k%8,k/8);
    }
    return ans;
}

bool forced_collision(U y) {
    // Noncorners on a side each have only one possible outside neighbor.
    for(int i=1; i<=4; ++i) for(int j:{0,6}) {
        if((y&bit(i,j)) && (y&bit(i+1,j))) return true;
        if((y&bit(j,i)) && (y&bit(j,i+1))) return true;
    }
    return false;
}

U signature(U state, U need) {
    U code=0;
    for(U b=border;b;b&=b-1) {
        U z=b&-b;
        code=3*code+((state&z)?1:((need&z)?2:0));
    }
    return code;
}

void count() {
    U even=square^odd;
    for(U a=odd;;a=(a-1)&odd) {
        U free_even=even&~near_sites(a);
        if(!(odd&~(border|a|near_sites(free_even)))) {
            U optional=free_even&border;
            U base=a|(free_even&~border);
            for(U b=optional;;b=(b-1)&optional) {
                U state=base|b;
                U need=square&~(state|near_sites(state));
                if(!(need&~border) && !forced_collision(need)) {
                    Sum& s=groups[signature(state,need)];
                    ++s.number;
                    s.mass+=__builtin_popcountll(state);
                    for(U v:{state,transpose(state)}) {
                        auto t=score(v&strip);
                        auto u=score(v>>8);
                        s.low+=t.first-u.first;
                        s.high+=t.second-u.second;
                    }
                }
                if(!b) break;
            }
        }
        if(!a) break;
    }
}

int main(int argc,char** argv) {
    try {
        if(argc!=2) throw runtime_error("supply cuts.txt");
        setup();
        read_table(argv[1]);
        count();
        I total=0, ml=INT64_MAX, mh=INT64_MAX, largest=0;
        for(auto& item:groups) {
            Sum s=item.second;
            total+=s.number;
            largest=max(largest,s.number);
            I m=200000*s.mass;
            ml=min(ml,m+49*s.low-49*63580*s.number);
            mh=min(mh,49*66220*s.number-m+49*s.high);
        }
        cout<<total<<" states, "<<groups.size()<<" oriented classes\n"
            <<"minimum strict slacks "<<ml<<" "<<mh<<", largest class "<<largest<<"\n";
        if(total!=4208078 || groups.size()!=373204 || min(ml,mh)<=largest)
            throw runtime_error("not certified");
        cout<<"3179/10000 < density < 3311/10000\n";
    } catch(const exception& e) {
        cerr<<e.what()<<"\n";
        return 1;
    }
}
