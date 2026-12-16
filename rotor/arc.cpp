// Dyadic proof of an exit alternative for all outgoing half-turns.
// Use the build flags in README.md. Optional --boxes prints accepted leaves.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
using namespace std;
using Z=int64_t;
using W=__int128_t;
using V=array<Z,3>;
constexpr Z S=1LL<<42;
constexpr Z tiny=S/100000000;
constexpr Z local=2*S/1000000+1;
constexpr Z turn=62832*S/10000+1;
constexpr int N=11;
Z mul(Z a,Z b) {return Z((W(a)*b)>>42);}
Z root(Z a) {
    if(a<0)abort();
    Z r=Z(sqrt(double(a)*double(S)))+1;
    if(W(r)*r<W(a)*S || W(r-2)*(r-2)>W(a)*S+4)abort();
    return r;
}
void trig(Z x,Z &s,Z &c){
    if(abs(x)>16*S)abort();
    x/=16;
    Z term=S;
    c=S;s=0;
    for(int i=1;i<=16;i++){
        term=mul(x,term)/i;
        (i%2?s:c)+=(i&2)?-term:term;
    }
    for(int i=0;i<4;i++){
        Z t=mul(s,c)*2;
        c=mul(c,c)-mul(s,s);s=t;
    }
}
struct State{V z,v;};
struct Pair{V s,c;};
Pair evaluate(V z){
    Pair p;
    for(int i=0;i<3;i++)trig(z[i],p.s[i],p.c[i]);
    return p;
}

Z eigen(V r) {
    Z a=r[0]-r[1], b=r[1]-r[2], c=r[2]-r[0];
    Z gap=root((mul(a,a)+mul(b,b)+mul(c,c)+4)/2);
    return r[0]+r[1]+r[2]-gap-4*tiny;
}

// Given S-scaled angles and velocities, step by 1/8.
bool advance(State &r, Pair &tr, Z &err){
    V z[N+1],s[N-1],c[N-1];
    s[0]=tr.s;c[0]=tr.c;
    for(int i=0;i<3;i++){
        if(abs(r.v[i])>S*11/2)return false;
        z[1][i]=r.v[i]/8;
    }
    for(int k=0;k<=N-2;k++){
        if(k)for(int i=0;i<3;i++){
            Z a=0,b=0;
            for(int j=1;j<=k;j++){
                Z t=j*z[j][i];
                a+=mul(t,c[k-j][i]);
                b-=mul(t,s[k-j][i]);
            }
            s[k][i]=a/k;c[k][i]=b/k;
        }
        Z sum=s[k][0]+s[k][1]+s[k][2];
        for(int i=0;i<3;i++)
            z[k+2][i]=(sum-3*s[k][i])/(64*(k+1)*(k+2));
    }
    for(int i=0;i<2;i++){
        r.v[i]=0;
        for(int k=1;k<=N;k++){
            r.z[i]+=z[k][i];
            r.v[i]+=8*k*z[k][i];
        }
    }
    r.z[2]=-r.z[0]-r.z[1];r.v[2]=-r.v[0]-r.v[1];
    Pair t=evaluate(r.z);
    // Lambda is a lower bound on the average minimum eigenvalue.
    Z lambda=(eigen(tr.c)+eigen(t.c))/2-3*(54*S/1000+1+3*err/2)-8;
    lambda=max(-3*S,min(lambda,3*S));
    Z u=(3*S-lambda)*100/2771+1;
    err=mul(err,S+u+3*mul(u,u)/5+5)+local+4;
    tr=t;
    return true;
}

Z Y(V x){return (x[1]-x[2])/2;}
bool half(Z y,Z a,Z dy,Z da,int &steps){
    Z s0,c0,s1,c1;
    trig(y,s0,c0);
    trig(a,s1,c1);
    Z w=root(7*S/2+2*c0);
    Z p=mul(w,c1),q=mul(root(3*S),mul(w,s1));
    Z de=83*dy/100+mul(w+tiny,da)+16;
    Z e=root(mul(dy,dy)+mul(de,de)+4)+16*tiny;
    State r={{0,y,-y},{2*p,q-p,-q-p}};
    Pair tr=evaluate(r.z);
    for(int k=1;k<=48;k++){
        V prev=r.z;
        Z old=e;
        if(!advance(r,tr,e))return false;
        if(k>=15){
            // A zero at x=0 with y<=0 must be excluded throughout the step.
            Z pad=116*max(e,old)/100+S/128+8;
            if(min(prev[0],r.z[0])<=pad && min(Y(prev),Y(r.z))<=pad)return false;
        }
        Z m=max({abs(r.z[0]),abs(r.z[1]),abs(r.z[2])});
        if(m>turn+116*e/100+5){
            steps=k;
            return true;
        }
        if(e>S)return false;
    }
    return false;
}

bool boxes=false;
int64_t leaves[18],countSteps[49];
void prove(Z y,Z a,Z dy,Z da,int level){
    int k=0;
    if(half(y,a,dy,da,k)){
        if(boxes)printf("box %lld %lld %lld %lld %d\n",(long long)y,(long long)a,(long long)dy,(long long)da,k);
        leaves[level]++;countSteps[k]++;
    }else{
        if(level>=15 || dy%2 || da%2){
            printf("unresolved box: %lld %lld %d\n",(long long)y,(long long)a,level);
            exit(1);
        }
        for(int i:{-1,1})for(int j:{-1,1})
            prove(y+i*dy/2,a+j*da/2,dy/2,da/2,level+1);
    }
}
int main(int argc, char **argv){
    if(argc==2 && strcmp(argv[1],"--boxes")==0)boxes=true;
    else if(argc!=1)return 2;
    Z width=1609*S/256;
    Z dy=width/32, da=width/64;
    for(int j=0;j<16;j++)for(int i=0;i<8;i++)
        prove(dy*(2*j+1),da*(2*i+1),dy,da,0);
    for(int j=0;j<18;j++)if(leaves[j])printf("depth %d: %lld\n",j,(long long)leaves[j]);
    for(int j=1;j<=48;j++)if(countSteps[j])printf("step %d: %lld\n",j,(long long)countSteps[j]);
}
