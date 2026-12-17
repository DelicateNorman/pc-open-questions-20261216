"""Cross-check the KMS target and both winding branches; floating point, not a proof."""
import numpy as np
from scipy.special import ellipk,ellipe,elliprf,elliprj,ellipj,ellipkm1
from scipy.integrate import quad
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
from math import pi, sqrt, exp

# x=-log(1-m), so the black endpoint is still resolved on a long ring.
def roots(L,x):
    p=exp(-x)
    m=-np.expm1(-x)
    K=ellipkm1(p)
    E=ellipe(m)
    k=2*K/L
    C=1+2*k*E/L
    return m,K,k,C-k*k,C-p*k*k,C
def values(L,x):
    m,K,k,a,b,c=roots(L,x)
    assert a>0
    eta=(a-b)/a
    J=elliprf(0,exp(-x),1)+eta/3*elliprj(0,exp(-x),1,1-eta)
    d=sqrt(a*b*c)
    s=L*d*(J/(K*a)-1)/(2*pi)
    return s,4*pi*s/L+2*d

def target(L,M):
    end=brentq(lambda x:roots(L,x)[3],0,L+10,xtol=2e-14)
    def mom(x):
        if x>=end:return .5
        return values(L,x)[0]
    assert abs(roots(L,end)[3])<1e-11
    vals=[mom(r*end/256) for r in range(257)]
    assert min(np.diff(vals))>0
    X,W=leggauss(M)
    notch=0
    for xi,wi in zip(X,W):
        s=(1+xi)/4
        x=brentq(lambda x:mom(x)-s,0,end,xtol=1e-13)
        notch+=wi*roots(L,x)[3]/2
    q=2*pi/L
    # Independent spatial quadrature using Jacobi amplitudes vs. analytic coefficients.
    for h in (.08,.3,.65,.9):
        x=h*end
        m,K,k,a,b,c=roots(L,x)
        s,u=values(L,x)
        def R(z):return a+m*k*k*ellipj(k*z,m)[0]**2
        def avg(fun):return 2*quad(fun,0,L/2,epsabs=2e-11,epsrel=1e-11)[0]/L
        r=avg(lambda z:1/R(z))
        D=sqrt(a*b*c)
        for winding,vel,current in ((0,u,-2*D),(1,2*q-u,2*D)):
            assert abs(L*(vel+current*r)/(4*pi)-winding)<1e-7
            assert abs(L*(vel+current)/(4*pi)-(s if winding==0 else 1-s))<1e-8
        assert abs(avg(R)-1)<2e-8
        nome=exp(-pi*ellipk(1-m)/K)
        for j in [1,2,4,7]:
            wanted=-(q*q)*j*nome**j/(1-nome**(2*j))
            assert abs(avg(lambda z:R(z)*np.cos(q*j*z))-wanted)<1e-8
    return end,notch
if __name__=='__main__':
    for L in [1,4,10,20]:
        a,b=target(L,96)
        _,c=target(L,192)
        print(L,'black endpoint in x',a,'center',b,c,'difference',abs(b-c))
        if L==20:assert abs(c-.249)<.0005
