"""Independent floating-point diagnostics; these do NOT certify any bound."""
from math import pi, sin, cos, atan, exp, expm1, log1p, sqrt, gamma
from scipy.integrate import quad
from scipy.special import roots_legendre
import numpy as np


def dimer(a, d, t, r, p, n):
    # Full diagonal d, not an offset to the Laplacian. Two Cauchy angles.
    z = d+1j*(1+t)
    D = abs(z*z-a*a)**2
    b = (abs(z)**2+a*a)/D
    q = abs(z)**2/(abs(z)**2+a*a)
    x, u = roots_legendre(n)
    v = np.tan(pi*x/2)
    y = d+t*v
    e = 1+a*a/(1+y*y)
    f = d-a*a*y/(1+y*y)
    value = e/(b*(e**2+(f+t*v[:,None])**2))
    A = (u[:,None]*u*value**p).sum()/4
    # Sequential Schur pivots; integrate both normal variables on [-9,9].
    h = 2*r*t*b
    w = 2*r*t*t*a*a/D
    y = 9*x
    m = 9*u*np.exp(-y**2/2)/sqrt(2*pi)

    def pivot(z, k):
        g = np.sqrt(z*z+4*k)
        return np.where(z < 0, 2*k/(g-z), (z+g)/2)**2, 1+z/g

    d1, M = pivot(y,h+w)
    h2 = h*(1+w/d1)
    d2, N = pivot(y[:,None],h2)
    s2 = h2/d2
    s1 = (h+w*s2)/d1
    mass = m[:,None]*m*M*N
    S = (mass*(1+t*(q*s1+(1-q)*s2))**p).sum()
    return np.array([A,S,mass.sum(),(mass*s1).sum(),(mass*s2).sum()])


def chi(x):
    return 2/(1+sqrt(1+x))


def check(p, r):
    # T = z^4 and U = z^4 smooth the endpoints for both exponents.
    def U(f):
        return quad(lambda z: 4*z**(3-4*p)*sin(pi*p)/pi*f(z**4)/(1+z**4),
                    0, np.inf, epsabs=1e-12, epsrel=1e-12)[0]

    def T(f):
        return quad(lambda z: 4*z**(3-4*p)*exp(-z**4)*f(z**4)/gamma(1-p),
                    0, 4, epsabs=1e-12, epsrel=1e-12)[0]
    mu = 2-2*gamma(p+.5)/(sqrt(pi)*gamma(p+1))
    assert abs(U(chi)-mu)+abs(T(lambda t: chi(t/r))-mu) < 1e-11
    second = p*(p+1)/2*(U(lambda x: chi(x)**2)-T(lambda t: chi(t/r)**2))
    assert second > 0
    residuals = []
    for x, y in [(1,0),(1,.2),(1,5),(0,2),(.1,0),(.3,.7),(.9,.9),(.6,3)]:
        u = x+y

        def direct(theta):
            c = cos(theta)
            a = (y-x)*c*c
            b = 2*sqrt(x*y)*c*sin(theta)
            return (expm1(p*log1p(a+b))+expm1(p*log1p(a-b)))/(c*c)

        raw = quad(direct, 0, pi/2, points=[atan(sqrt(y))],
                   epsabs=2e-10, epsrel=2e-10)[0]
        first = (raw/(pi*p)+2*x)/u

        def test(z):
            return (y-x-x*y*z)/(1+sqrt((1-x*z)*(1+y*z)))

        alt = 2*(x+U(lambda v: test(v/(1+v))))/u
        assert T(lambda t: chi(u*t/r))-2e-10 <= alt < T(lambda t: chi(u*t))
        residuals.append(abs(first-alt))
    assert max(residuals) < 1e-9
    print("p", p, "8 PV vs beta comparisons; max error", max(residuals),
          "quadratic coefficient at zero", second)


if __name__ == "__main__":
    for power, root in [(.5,.12052713163903786),(.25,.03558366966675624)]:
        check(power,root)
        for a, d, t in [(1.5,0,1),(2,0,1),(3,0,1),(1,1,1),(2,-1,2)]:
            x,y = (dimer(a,d,t,root,power,n) for n in (480,760))
            assert max(abs(x-y)) < 8e-5 and max(abs(y[2:]-1)) < 1e-6
            assert y[0] > y[1]
            print(a,d,t,"A and S",y[:2])
