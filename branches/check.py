"""Two-end obstruction: exact checks from the original eight terms."""
from fractions import Fraction as Q
from itertools import product,combinations
from math import prod
from collections import defaultdict

def s3(P,ps):
    v=0
    for e in product([-1,1],repeat=3):
        z=[(a*x,a*y) for a,(x,y) in zip(e,ps)]
        t=P(*map(sum,zip(*z)))
        for i,j in combinations(range(3),2):
            t*=e[i]*e[j]*P(z[i][0]-z[j][0],z[i][1]-z[j][1])
        v+=t
    return v

def test(h,c,t,H):
    F={(2,2):1,(1,1):2*h-2,(0,0):h*h,(2,0):-1,(0,2):-1}
    W=defaultdict(int)
    for (a,b),p in H.items():
        assert (a+b)%2==0
        for (i,j),q in F.items(): W[a+i,b+j]+=p*q
    W={k:v for k,v in W.items() if v}
    m=max(i for i,j in W);n=max(j for i,j in W);d=max(i+j for i,j in W)
    x,y=t-1,(1-h)/t-1
    top=lambda z:sum(w*z**j for (i,j),w in W.items() if i+j==d)
    A=lambda z:sum(w*z**j for (i,j),w in W.items() if i==m)
    B=lambda z:sum(w*z**i for (i,j),w in W.items() if j==n)
    pred=2*c**n*top(c)*top(-c)*(A(-1-y)+A(-1+y))*(B(-1-x)+B(-1+x))
    def P(a,b):return ((a+1)*(b+1)+h-1)*((1-a)*(1-b)+h-1)*sum(v*a**i*b**j for (i,j),v in H.items())
    # Clear all possible denominators, even in factors missing one of p and q.
    power=2*d+m+n+4*m+4*n
    values=[]
    for T in range(1,power+3):
        p=(T,(1-h)/(1+T)-1)
        q=((1-h)/(1+c*T)-1,c*T)
        ps=(p,q,(x,y))
        assert all((a+1)*(b+1)==1-h for a,b in ps)
        values.append(s3(P,ps)*(T+1)**(4*n)*(1+c*T)**(4*m))
    for i in range(1,power+1):
        values=[(b-a)/i for a,b in zip(values,values[1:])]
    assert values==[pred*c**(4*m)]*2
    return pred!=0

if __name__=='__main__':
    cases=[{(0,0):1},{(3,3):1},{(4,2):1,(4,0):-9,(0,6):1},{(4,0):1,(0,4):-1},
           {(1,5):1,(2,2):1,(5,1):-1},{(2,0):1,(0,2):3,(2,2):1,(1,1):-5},
           {(6,6):1,(4,2):3,(0,10):1}]
    n=success=0
    for h in map(Q,[0,-1,2,Q(5,7)]):
        for H in cases:
            found=False
            for c,t in [(1,2),(2,3),(3,5),(5,7)]:
                ok=test(h,Q(c),Q(t),H)
                success+=ok
                found|=ok
                n+=1
            assert found
    print(n,'exact leading coefficients;',success,'nonzero,',n-success,'cancellations; every shape detected')
    centre=lambda a,b:a*b*(a*b-1)*(a*b-2)
    shallow=lambda a,b:a*((a*a+1)*b+a)
    for ts in combinations(map(Q,range(1,11)),3):
        assert s3(centre,[(t,1/t) for t in ts])==0
        assert s3(shallow,[(t,-t/(1+t*t)) for t in ts])==0
    print('120 triples each: centered hyperbola and shallow-water controls passed')
