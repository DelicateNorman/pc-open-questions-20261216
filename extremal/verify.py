"""Rational sufficiency check for the finite-order gluing estimates.

All sums of log-lengths and exponents are integers. Common powers of sigma
are cancelled on paper; never allocate numbers of size 2**(2**B).
This checks analytic inequalities, NOT a particular Borsuk-Ulam zero.
"""
from dataclasses import dataclass
from fractions import Fraction as R


def need(condition, message):
    if not condition:
        raise ValueError(message)


@dataclass(frozen=True)
class Plan:
    e: R  # dimensionless scalar coupling
    m: R  # dimensionless scalar mass
    k: int
    lam: R
    A: int  # a = 2^-A
    B: int  # L = 2^B
    spacing: int
    count: int
    H: R
    # X=late*sigma, b=start*a*sigma, u=delta*X
    late: R
    start: R
    rate: R  # omega=rate*u
    length: R  # T=length/u^2


def verify(p):
    for name, val in vars(p).items():
        if name in ('k','A','B','spacing','count'):
            need(type(val) is int, 'integer required')
        else:
            need(type(val) in (R,int), 'exact rational required')
    e,m,l=map(R,(p.e,p.m,p.lam))
    A,B,H=p.A,p.B,R(p.H)
    K=e*e+R(1,4)
    delta=e*e-m*m-R(1,4)
    W=9+8*e*e+m*m
    need(e>0 and m>=0 and delta>0,'not strictly above threshold')
    need(p.k>=0 and p.count==2*p.k+1,'wrong sphere')
    need(0<l<e and 2*e*l>K,'phase frequency')
    need(A>=1 and B>=1,'positive log cutoffs required')
    need(l*(e-l)*A > delta+3+2*l*l+2*K+m*m,'left transition')
    # 2^B >= B; one strict comparison suffices for both tail tests.
    need(delta*B > 4*W,'short terminal tail')
    need(H>=12+(A+5)*e*e+m*m,'understated pulse norm')
    need(p.spacing>=A+B+4,'overlapping supports')
    X,b,c,d=map(R,(p.late,p.start,p.rate,p.length))
    need(0<b<R(1,4) and 5*H*b<=delta/20,'late start')
    need(0<X and H*X < R(1,100),'large late perturbation')
    need(20*H**2*X < delta/16,'late nonlinear error')
    need(3*H**2*X < delta/40,'inadequate matching gap')
    need(delta*X<1,'invalid early scale')
    need(c>0 and d>0,'early parameters')
    # Upper bounds for P/u and sup(m^2 |phi|^2)/u using u<=1.
    need((c+16/(c*d*d))/e < R(1,200),'excess early focusing')
    need(8*m*m/(e*c*d) < R(1,100),'excess early mass')
    return p.spacing*p.count  # -log2(sigma)


def plan(e,m,k):
    e,m=R(e),R(m)
    delta=e*e-m*m-R(1,4)
    need(e>0 and m>=0 and delta>0, 'no construction at/below threshold')
    K=e*e+R(1,4)
    W=9+8*e*e+m*m
    l=(2*e*e+K)/(4*e)
    A=1+(delta+3+2*l*l+2*K+m*m)//(l*(e-l))
    B=1+(4*W)//delta
    H=12+(A+5)*e*e+m*m
    return Plan(e,m,k,l,A,B,A+B+4,2*k+1,H,delta/(1024*H**2),
                delta/(100*H),e/1024,2**22*H/e**2)


if __name__=='__main__':
    import sys
    if len(sys.argv)==4:
        cases=[(R(sys.argv[1]),R(sys.argv[2]),int(sys.argv[3]))]
    elif len(sys.argv)==1:
        cases=[(R(3,4),R(1,4),3),(R(501,1000),0,10),
               (R(5,8)+R(1,10**12),R(3,8),50),(1,0,1),(100,99,0)]
    else:
        sys.exit("usage: python verify.py [e m k]  (e,m exact fractions)")
    for e,m,k in cases:
        p=plan(e,m,k)
        exponent=verify(p)
        print(f"e={e} m={m} k={k}: A={p.A} B={p.B} N={p.count} -log2(sigma)={exponent}")
