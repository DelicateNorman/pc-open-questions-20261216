"""Independent replay via exact polynomial remainders and Newton sums."""
from math import factorial, gcd
from flint import fmpq_poly
import numpy as np


def hyperbolic(f):
    # Sturm: if all roots are real, each nonzero negative remainder
    # drops the degree by one and has positive leading coefficient.
    h=f.derivative()
    while True:
        z=-(f%h)
        if not z:
            return True
        if z.degree()!=h.degree()-1 or z[z.degree()]<=0:
            return False
        f,h=h,fmpq_poly(z.numer())


def powers(e):
    p=[16]
    for k in range(1,len(e)):
        p.append(-k*e[k]-sum(e[k-j]*p[j] for j in range(1,k)))
    return p


def children(e):
    k=len(e)
    q=2**(k//2+3+(k%4==0))
    res=powers(e+[0])[-1]
    step=q//gcd(q,k)
    start=next((j for j in range(step) if (res-k*j)%q==0),None)
    if start is None:
        return
    # Build F^(16-k)/(16-k)! from the full zero-padded polynomial.
    f=fmpq_poly((e+[0]*(17-k))[::-1])
    for _ in range(16-k):
        f=f.derivative()
    f=f/factorial(16-k)
    g=f.derivative()
    h=g.derivative()
    common=g.gcd(h)
    if common.degree():
        r=f%common
        if r.degree()>0 or r[0].denominator!=1:
            return
        low=high=-int(r[0])
    else:
        # Necessary Newton inequality (k-1)g^2 >= k(f+j)h at
        # every rational. Sample near each stationary point.
        scale=2**24
        low,high=-(1<<120),1<<120
        nums=[int(n) for n in g.numer().coeffs()[::-1]]
        F,G,H=(t.numer() for t in (f,g,h))
        from flint import fmpq
        for z in np.polynomial.polynomial.polyroots(nums[::-1]):
            t=fmpq(int(z.real*scale),scale)
            a,b,c=F(t),G(t),H(t)
            if not c:
                continue
            bound=(k-1)*b*b/(k*c)-a
            top,bot=int(bound.numerator),int(bound.denominator)
            if c>0:
                high=min(high,top//bot)
            else:
                low=max(low,-((-top)//bot))
        if high-low>10**6:
            raise ArithmeticError("refine stationary point sampling")
    j=start+step*((low-start+step-1)//step)
    while j<=high:
        if hyperbolic(f+j):
            yield e+[j]
        j+=step


def replay(d):
    a=7 if d&1 else 5
    mom=[16,0,16*495,96*(19635-2*d)]
    shifted=[16,8*a,(mom[2]+16*a*a)//4,
             (mom[3]+3*a*mom[2]+16*a**3)//8]
    e=[1]
    for i in range(1,4):
        num=-sum(shifted[i-j]*e[j] for j in range(i))
        assert num%i==0
        e.append(num//i)
    choices=[e]
    sizes=[]
    for _ in range(13):
        choices=[w for v in choices for w in children(v)]
        sizes.append(len(choices))
        if not choices:
            break
    survivors=0
    for w in choices:
        p=powers(w)
        if any(w[8:]) or (p[4]%128==0 and p[5]%128==0 and p[6]%256==0):
            survivors+=1
    print(d, sizes, "after rank", survivors,flush=True)
    if d<6528 and survivors:
        raise AssertionError((d,choices))
    if d==6528 and not survivors:
        raise AssertionError("lost boundary control")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("run without -O")
    import sys
    for d in range(int(sys.argv[1]),int(sys.argv[2])+1):
        replay(d)
