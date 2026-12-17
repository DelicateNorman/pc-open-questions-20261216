"""Symbolic fixed points and two exact treatments of the seven-edge example."""
from itertools import product
from math import prod, comb
import sympy as sp


def check(ok):
    if not ok:
        raise ArithmeticError("identity failed")


x=sp.Symbol('x')
p=(1+x)/2
c=sp.Rational(4096,363)
poly=x*(4*x*x-1)*(16*x**4+148*x*x-43)
fixed=(1-p)*(1+c*p**6)-p*(1+c*(1-p)**6)
check(sp.factor(fixed/poly)==-sp.Rational(1,363))
check(sp.Poly(fixed,x).count_roots(-1,1)==5)
b=(1+c*(p**7+(1-p)**7))**2/(p*p+(1-p)**2)**7
top=sp.Rational(23338112,131769)
y=x*x
Q=3721*y**6+21951*y**5+37181*y**4+3259*y**3-453*y**2+2237*y+2623
check(sp.factor(1-b/top-y*Q/(3721*(1+y)**7))==0)
print("five fixed points, strict maximum:",top)


def brute(n,swaps):
    # Matrix elements on the first group of vertices determine both strings
    # on the other group. Integer entries here are scaled by 363.
    def entries(u):
        yield u,363+4096*(u in (0,127))
        if u in (0,127):
            yield 127-u,(1 if u==0 else -1)*726*sp.I
    def remap(us):
        if n==1:return us
        u,v=us
        delta=(u^v)&((1<<swaps)-1)
        return (u^delta,v^delta)
    cache=[dict(entries(u)) for u in range(128)]
    total=0
    for rows in product(range(128),repeat=n):
        other=remap(rows)
        for chosen in product(*(cache[u].items() for u in rows)):
            cols,values=zip(*chosen)
            total+=prod(values)*prod(cache[u].get(v,0) for u,v in zip(other,remap(cols)))
    return sp.Rational(total,363**(2*n))


def expansion(n,swaps):
    # For each subset of constrained vertices count independent edge bits
    # by joining the incident edge variables at each constrained vertex.
    bits=[set(range(7*i,7*i+7)) for i in range(n)]
    bits.extend([{7*((i+int(e<swaps))%n)+e for e in range(7)} for i in range(n)])
    total=0
    for choice in product(range(2),repeat=2*n):
        groups=[{i} for i in range(7*n)]
        for use,incident in zip(choice,bits):
            if use:
                merged=set.union(*(s for s in groups if s&incident))
                groups=[s for s in groups if not s&incident]+[merged]
        total+=2**len(groups)*c**sum(choice)
    # On any connected component, a changed bit forces a change on all
    # edges, with both constant row choices. For two components factorize.
    if n==1:
        return total-8
    if 0<swaps<7:
        return total+32
    check(total==(126+2*(1+c)**2)**2)
    return (126+2*(1+c)**2-8)**2


for n in (1,2):
    result=0
    for swaps in range(1 if n==1 else 8):
        value=brute(n,swaps)
        check(value==expansion(n,swaps) and value>0)
        result+=comb(7,swaps)*value
    print("copies, exact cover average:",n,result/2**(7*(n-1)))
