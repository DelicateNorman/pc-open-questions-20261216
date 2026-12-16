"""Ring probabilities from priority orders vs direct master equation."""
from itertools import permutations
from collections import Counter
from math import factorial, prod
from fractions import Fraction as Q
import sympy as S
from flint import arb,ctx

ctx.prec=160


def check(b):
    if not b:
        raise ValueError("unverified")


def law(n):
    # Count cycle descent patterns, then pass through independent bit flips.
    a=Counter(sum((p[i]<p[i-1])<<i for i in range(n)) for p in permutations(range(n)))
    z=[a[i] for i in range(1<<n)]
    for i in range(n):
        m=1<<i
        for x in range(1<<n):
            if x&m==0:
                u,v=z[x],z[x+m]
                z[x],z[x+m]=3*u+v,u+3*v
    check(min(z)>0 and sum(z)==factorial(n)*4**n)
    return z


def residual(z,n,left=3):
    out=[-16*n*t for t in z]
    for j in range(n):
        l,r=1<<j,1<<((j+1)%n)
        for x,count in enumerate(z):
            y=x&~(l|r)
            for a in [0,1]:
                for b in [0,1]:
                    out[y+a*l+b*r]+=count*(left if a else 4-left)*(1 if b else 3)
    return max(map(abs,out))


def moments(z,n):
    # F(0)=-1/2, F(1)=3/2. The wrap-around full product is different.
    for k in range(n+1):
        m=(1<<k)-1
        v=sum(t*(-1)**(k-(x&m).bit_count())*3**((x&m).bit_count()) for x,t in enumerate(z))
        check(Q(v,sum(z)*2**k)==(Q(1,factorial(k+1)) if k<n else 0))


def minors():
    for d in range(1,15):
        H=S.Matrix(d,d,lambda i,j:1/S.factorial(i+j+1))
        det=Q((-1)**(d*(d-1)//2))*prod(Q(factorial(i),factorial(i+d)) for i in range(d))
        check(Q(H.det())==det and det!=0)
    print("weighted Hankel determinants, sizes 1 to 14 passed")


def block_entropy(z,k):
    counts=[0]*(1<<k)
    for x,t in enumerate(z):
        counts[x%len(counts)]+=t
    check(min(counts)>0)
    return sum(-p*p.log() for t in counts if (p:=arb(t)/sum(z))>0)


if __name__=="__main__":
    minors()
    for n in range(3,10):
        z=law(n)
        err=residual(z,n)
        check(err==0 and residual(z,n,left=2)>0)
        moments(z,n)
        # n-1 consecutive bits have their infinite-line marginal.
        ell=n-3
        cmi=2*block_entropy(z,ell+1)-block_entropy(z,ell)-block_entropy(z,ell+2)
        check(0<cmi<arb(2).log()*(arb(2)/3)**ell)
        print("n",n,"integer residual",err,"single endpoints, ell",ell,cmi.str(7))
    print("seven perturbed clock laws rejected")
