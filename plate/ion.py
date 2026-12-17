"""Exact Temple certificate for the two-electron ion in Hartree units."""
from functools import lru_cache
import sympy as S

s,t,u=S.symbols('s t u')
r=(s+t)/2
q=(s-t)/2
w=r*q*u
poly=1+2*u/5+s/8+t**2/9


def apply_H(p):
    # After factoring out exp(-3s), return w times the Hamiltonian.
    dr=lambda f:f.diff(s)+f.diff(t)-3*f
    dq=lambda f:f.diff(s)-f.diff(t)-3*f
    H=-w*(dr(dr(p))+dq(dq(p))+2*p.diff(u,2))/2
    H-=q*u*dr(p)+r*u*dq(p)+2*r*q*p.diff(u)
    H-=((r*r-q*q+u*u)*q*dr(p).diff(u)+(q*q-r*r+u*u)*r*dq(p).diff(u))/2
    return S.expand(H+(r*q-3*s*u)*p)


def need(ok):
    if not ok:
        raise ArithmeticError("ion certificate failed")


@lru_cache(None)
def angular(j,k):
    need(j%2==0)
    if k==0:
        return S.pi**2/8-sum(S.Rational(1,h*h) for h in range(1,j,2))
    def finite(m):
        return (-S.log(2) if m%2 else 0)-sum(S.Rational(1,h) for h in range(1+m%2,m,2))
    return (finite(j)-finite(j+k))/k


def ip(P,Q):
    total=0
    for (i,j,k),c in S.Poly(P*Q,s,t,u).terms():
        n=i+j+k-1
        need(n>=0)
        total+=4*c*S.factorial(n)/6**(n+1)*angular(j,k)
    return S.expand(total)


if __name__=="__main__":
    F=w*poly
    G=apply_H(poly)
    N=ip(F,F)
    mu=ip(F,G)/N
    var=S.expand(ip(G,G)/N-mu**2)
    need(N==S.Rational(4907567,13604889600))
    need(mu==-S.Rational(285502295,39260536))
    need(var.coeff(S.pi**2)>0 and var.coeff(S.log(2))<0)
    # pi < 22/7 and the first two terms of log(2) = 2 atanh(1/3).
    var_hi=var.subs({S.pi:S.Rational(22,7),S.log(2):S.Rational(56,81)})
    gap=-S.Rational(45,8)-mu
    need(gap>0 and var_hi.is_Rational)
    lower=mu-var_hi/gap
    need(lower>-S.Rational(737,100))
    print("mean, variance, variance bound, energy lower bound:",mu,var,var_hi,lower)
    print("ion energy > -7.37")
