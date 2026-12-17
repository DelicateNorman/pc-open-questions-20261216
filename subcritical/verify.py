"""Two rational enclosures and exact negative controls. No dependencies."""
from fractions import Fraction as Q
from math import prod


def require(ok, message):
    if not ok:
        raise ValueError(message)


def surface(n):
    # Twice the area divided by pi: 4 int_0^1 sqrt(1-3s^2/4) ds.
    # All terms after the constant have negative sign. Ratio < 3/4.
    acc = term = Q(4)
    for i in range(1,n+2):
        term *= Q(3*(2*i-3),8*i)*Q(2*i-1,2*i+1)
        if i<=n:
            acc+=term
    return acc+4*term,acc+term


def arctan(n):
    # 1 + 4 pi/(3 sqrt(3)), from atan(1/sqrt(3))=pi/6.
    acc = Q(1)
    for k in range(n):
        acc+=Q(8*(-1)**k,3**(k+1)*(2*k+1))
    return sorted([acc,acc+Q(8*(-1)**n,3**(n+1)*(2*n+1))])


def check(direct, twist, scale, lo, hi):
    # Stretch and twist are tested as functions of the normalized normal z.
    require(direct==5-3*Q(1,3), "wrong direct stretch")
    require(twist==1-2*Q(1,3)+Q(1,5), "wrong twist coefficient")
    require(scale==2,"wrong cofactor factor at a=b=1, c=0")
    L,U = surface(120)
    A,B = arctan(48)
    require(lo<L<U<hi and lo<A<B<hi and max(L,A)<min(U,B),
            "wrong optimized excess")
    return max(L,A),min(U,B)


def matrix_check():
    # Independent full grid for the cofactor identity in squared stretches.
    from itertools import product
    n=0
    for a,b,c in product([Q(i,4) for i in range(13)], repeat=3):
        J2=prod([a,b,c])
        adj2=a*b+a*c+b*c
        require((a+b+2*c)**2-4*adj2==(a-b)**2+4*c*c,"deficit")
        require(min(a,b,c)**3<=J2,"volume bound")
        n+=1
    return n


if __name__=='__main__':
    lo=Q(341839915231229046745,10**20)
    hi=lo+Q(2,10**20)
    args=(4,Q(8,15),2,lo,hi)
    L,U=check(*args)
    print("cofactor grids",matrix_check())
    print("normalized optimized excess times 10^20 lies strictly between",
          int(lo*10**20),int(hi*10**20))
    print("two enclosures intersect; intersection width below 1e-24:",
          U-L<Q(1,10**24))
    for i,wrong in [(0,3),(1,Q(2,3)),(2,Q(21,10)),(3,hi),(4,lo)]:
        trial=list(args)
        trial[i]=wrong
        try:
            check(*trial)
        except ValueError as error:
            print("rejected:",error)
        else:
            raise RuntimeError("altered certificate accepted")
