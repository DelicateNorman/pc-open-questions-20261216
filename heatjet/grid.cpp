// Direct differentiation of heat flow over a finite field, in swapped axes.
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
using V=vector<int>;
constexpr int n=512, size2=n*n;
int p;
int mul(int a,int b){return int(int64_t(a)*b%p);}
int add(int a,int b){return (a+b>=p ? a+b-p : a+b);}
int sub(int a,int b){return (a<b ? a+p-b : a-b);}
int power(int a,int b){
    int x=1;
    for(;b;b>>=1,a=mul(a,a))if(b&1)x=mul(x,a);
    return x;
}
int mod(int64_t a){return int((a%p+p)%p);}

void row(int* a,const V& roots){
    for(int j=0,i=1;i<n;i++){
        int b=n/2;
        while(j&b){j^=b;b>>=1;}
        j|=b;
        if(i<j)swap(a[i],a[j]);
    }
    for(int m=1;m<n;m*=2)
        for(int i=0;i<n;i+=2*m)
            for(int j=0;j<m;j++){
                int s=a[i+j],t=mul(a[i+j+m],roots[j*(n/(2*m))]);
                a[i+j]=add(s,t);
                a[i+j+m]=sub(s,t);
            }
}

void transform(V& a,int w,bool undo=false){
    V roots(n,1);
    if(undo)w=power(w,p-2);
    for(int i=1;i<n;i++)roots[i]=mul(roots[i-1],w);
    for(int k=0;k<2;k++){
        for(int i=0;i<n;i++)row(&a[i*n],roots);
        for(int i=0;i<n;i++)
            for(int j=0;j<i;j++)swap(a[i*n+j],a[j*n+i]);
    }
    if(undo){
        int scale=power(size2,p-2);
        for(int& v:a)v=mul(v,scale);
    }
}

int main(){
    int w,count;
    while(cin>>p>>w>>count){
        assert(p>size2 && p<(1<<30) && power(w,n)==1 && power(w,n/2)==p-1);
        V f(size2);
        for(int i=0;i<count;i++){
            int a,b; int64_t v;
            cin>>a>>b>>v;
            assert(abs(a)<=32 && abs(b)<=32);
            f[((a+n)%n)*n+((b+n)%n)]=mod(v);
        }
        transform(f,w);
        if(find(f.begin(),f.end(),0)!=f.end()){cout<<"skip\n";continue;}
        for(int& x:f)x=power(x,6);
        transform(f,w,true);
        V a[3],x[3],y[3];
        for(int t=0;t<=2;t++){
            a[t]=f;
            x[t]=f;y[t]=f;
            for(int i=0;i<size2;i++){
                int r=i/n,s=i%n;
                if(r>=n/2)r-=n;
                if(s>=n/2)s-=n;
                x[t][i]=mul(f[i],mod(2*s-r));
                y[t][i]=mul(f[i],mod(r));
                f[i]=mul(f[i],mod(-2*(r*r-r*s+s*s)));
            }
            transform(a[t],w);
            transform(x[t],w);
            transform(y[t],w);
        }
        int I=0,J=0,D=0;
        for(int i=0;i<size2;i++){
            auto dot=[&](int s,int t){
                return sub(0,add(mul(x[s][i],x[t][i]),mul(3,mul(y[s][i],y[t][i]))));
            };
            int b=power(a[0][i],p-2);
            int v=mul(a[1][i],b),u=mul(a[2][i],b);
            int y0=mul(dot(0,0),b);
            int y1=mul(2,mul(dot(0,1),b));
            int y2=mul(2,mul(add(dot(0,2),dot(1,1)),b));
            I=add(I,y0);
            J=add(J,sub(mul(v,y0),y1));
            D=add(D,add(sub(y2,mul(2,mul(v,y1))),mul(sub(mul(2,mul(v,v)),u),y0)));
        }
        int norm=power(36*size2,p-2);
        cout<<mul(I,norm)<<' '<<mul(J,norm)<<' '<<mul(D,norm)<<'\n';
    }
}
