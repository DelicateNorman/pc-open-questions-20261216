"""Enumerate necessary hyperbolic polynomials. No floating-point rejection."""
from math import comb
import sys
import numpy as np
from flint import fmpz_poly, fmpz_mat

N=16


def prefix(d):
    a=5+2*(d%2)
    t=8*a
    u=4*(495+a*a)
    v=2*(6*(19635-2*d)+3*a*495+a**3)
    return (1,-t,(t*t-u)//2,-(t**3-3*t*u+2*v)//6)


def real(p):
    # Coefficients in descending order, leading coefficient positive.
    n=len(p)-1
    # The Bezout matrix of p,p' for (p(x)p'(y)-p(y)p'(x))/(x-y).
    P=p[::-1]
    Q=[(j+1)*P[j+1] for j in range(n)]+[0]
    B=[[0]*n for _ in range(n)]
    for i in range(1,n+1):
        for j in range(i):
            a=P[i]*Q[j]-P[j]*Q[i]
            for k in range(i-j):
                B[i-1-k][j+k]+=a
    # Symmetric; det(tI+B) has no positive zero iff B is PSD.
    return all(x>=0 for x in (-fmpz_mat(B)).charpoly().coeffs())


def limits(p):
    # p is the divided derivative with last coefficient still zero.
    n=len(p)-1
    u=[(n-j)*a for j,a in enumerate(p[:-1])]
    # A repeated critical point has to be a root.
    f=fmpz_poly(u[::-1])
    g=f.gcd(f.derivative())
    if g.degree()>0:
        from flint import fmpq_poly
        z=fmpq_poly(p[::-1])%fmpq_poly(g)
        if z.degree()>0 or z[0].denominator!=1:
            return 1,0
        v=-int(z[0])
        return v,v
    radius=comb(N,n)*48**n
    lo,hi=-radius,radius
    m=10**7
    q=m**n
    for a in np.roots(u):
        x=round(float(a.real)*m)
        F=p[0]
        H=K=0
        power=1
        for b in p[1:]:
            power*=m
            K=K*x+2*H
            H=H*x+F
            F=F*x+b*power
        # F=m^n p(x/m), H=m^(n-1) p', K=m^(n-2) p''
        if K>0:
            hi=min(hi,(H*H-F*K)//(q*K))
        if K<0:
            lo=max(lo,-((F*K-H*H)//(q*K)))
    return lo,hi


def grid(c):
    k=len(c)
    p=[N]
    for i in range(1,k):
        p.append(-sum(c[j]*p[i-j] for j in range(1,i))-i*c[i])
    r=-sum(c[j]*p[k-j] for j in range(1,k))
    modulus=2**(k//2+3+(k%4==0))
    g=k&-k
    if r%g:return 0,0
    step=modulus//g
    return step,(r//g*pow(k//g,-1,step))%step


def sieve(d):
    states=[prefix(d)]
    sizes=[]
    for n in range(4,17):
        keep=[]
        for c in states:
            step,res=grid(c)
            if not step:continue
            p=[v*comb(N-i,n-i) for i,v in enumerate(c)]+[0]
            l,h=limits(p)
            if h-l>10**6:
                raise RuntimeError((p,l,h))
            for j in range(l+(res-l)%step,h+1,step):
                p[-1]=j
                if real(p):
                    keep.append(c+(j,))
        states=keep
        sizes.append(len(states))
        if not states:break
    passed=[]
    for c in states:
        u=[16]
        for k in range(1,7):
            u.append(-sum(c[j]*u[k-j] for j in range(1,k))-k*c[k])
        rank=max(k for k in range(17) if c[k])
        if rank>=8 or (u[4]%128==u[5]%128==u[6]%256==0):
            passed.append(c)
    print(d,sizes,"after rank",len(passed),flush=True)
    return passed


if __name__=="__main__":
    for d in range(int(sys.argv[1]),int(sys.argv[2])+1):
        passed=sieve(d)
        if d<6528 and passed:
            raise AssertionError((d,passed))
        if d==6528 and not passed:
            raise AssertionError("missing control")
