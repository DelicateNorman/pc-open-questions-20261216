"""Independent checks of the rotation code, defects and triangle branches."""
from fractions import Fraction as F
from itertools import product
from math import isqrt
from rotation import floor_mul, near, forbidden


def compare(R):
    allowed=set()
    for j in range(1,R//4+2):
        k=2*j+isqrt(8*j*j)
        allowed.update([k,k+1])
    # Strict rational bracket, independent of the integer square root routine.
    a=F("0.20710678118654752440084436210484903928")
    b=a+F(1,10**38)
    assert (2*a+1)**2 < 2 < (2*b+1)**2
    for r in range(1,R+1):
        assert (not forbidden(r))==(r in allowed)
        for k in (r,-r):
            lo,hi=sorted([k*a,k*b])
            assert lo//1==floor_mul(k)==hi//1
            assert (lo+F(1,2))//1==near(k)==(hi+F(1,2))//1
    print(R,"Beatty comparisons and both signs of every floor and nearest integer")


def cell(w):
    for i,x in enumerate(w[::-1]):
        if x:
            return i,False
    return 0,True


def local():
    for w in product((0,1),repeat=6):
        a,x=cell(w[:5])
        b,y=cell(w[1:])
        g=1+a-b
        assert 0<=g<=5
        bad = x or y or (g>0 and forbidden(g))
        assert abs(near(g)-w[-1]) <= int(bad)
    n=0
    for i,j in product(range(129),repeat=2):
        carry=near(i+j)-near(i)-near(j)
        bad=any(k and forbidden(k) for k in (i,j,i+j))
        assert abs(carry)<=int(bad)
        n+=1
    print("64 adjacent windows and",n,"triangle tests")


def split():
    # Average over all split points through n=20 (Catalan average is NOT used).
    # Compute expected interval counts by recursing on the first cut.
    counts=[{},{}]
    fact=1
    for n in range(2,21):
        fact*=n-1
        exp={(0,n):F(1)}
        for j in range(1,n):
            for offset,size in [(0,j),(j,n-j)]:
                for (a,b),p in counts[size].items():
                    pair=offset+a,offset+b
                    exp[pair]=exp.get(pair,0)+p/(n-1)
        for a in range(n):
            for b in range(a+2,n+1):
                r=b-a
                target=F(1) if r==n else F(1,r) if a==0 or b==n else F(2,r*(r+1))
                assert exp[a,b]==target and (target*fact).denominator==1
        counts.append(exp)
    print("uniform split recurrence checked through length 20")


if __name__=="__main__":
    compare(20000)
    local()
    split()
