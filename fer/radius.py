"""Outward enclosure of the published one-step scale; python-flint 0.9.0."""
from math import factorial
from fractions import Fraction as F
from flint import arb, acb, ctx

ctx.dps = 62
N = 24


def coeff(k):
    return F((-1)**(k+1)*2**(2*k+1)*(2*k+1), factorial(2*k+2))


def poly(a, y):
    v = a[-1]
    for c in reversed(a[:-1]):
        v = v*y+c
    return v


def derivative(a):
    return [j*v for j, v in enumerate(a) if j]


def demand(test):
    if not test:
        raise ArithmeticError("indeterminate or false comparison")


# Tail majorant for the value, first two derivatives and divided difference.
n = N+1
demand(2*n*n*abs(coeff(n))*5**(n-1) < F(1,10**29))
eps = arb("1e-29")
err = arb(0,"1e-29")
end = arb(5).sqrt()
demand(arb.pi()/2 < end and end < arb.pi() and 1+end.cos()/end.sin()-1/end < 0)
a = [arb(c.numerator)/c.denominator for c in map(coeff, range(1,N+1))]
da = derivative(a)
dda = derivative(da)
for i in range(512):
    y = arb(5*(2*i+1),5)/1024
    p = poly(a,y)+err
    q = poly(da,y)+err
    h = poly(dda,y)+err
    demand(p > 0 and 3*p*q+2*y*p*h-y*q*q < 0)
print("concavity: 512 cells on [0,5] in squared radius")
x = arb("1.987119331163")
y = x*x
m = ((x.sin()**2)+(x.cos()-x.sin()/x)**2).sqrt()
demand(x < arb.pi()/2+1 and y < 5 and m > 1 and poly(a,y)+y*poly(da,y)+6*err > 0)
# D(h) = sum_k c_k y^(k-1) (1+h+...+h^(k-1)).
b = [c*y**i for i,c in enumerate(a)]
for i in reversed(range(N-1)):
    b[i] += b[i+1]
for i in range(256):
    demand(poly(b,arb(2*i+1,1)/512)-eps > 0)


def evaluate(slope, sign):
    def integrand(t, analytic):
        h = (1-t*t)**2
        z = (2-t*t)*(poly(b,h)+sign*eps)
        root = z.sqrt(analytic=analytic)
        if not root.is_finite() or root.contains(0):
            return acb("nan")
        return 2*m/root if slope else 2*y*t*t*root
    v = acb.integral(integrand, 0, 1, abs_tol=1e-25, rel_tol=1e-25)
    demand(v.is_finite() and v.imag.contains(0))
    return v.real


slo, shi = evaluate(True,1), evaluate(True,-1)
rlo, rhi = evaluate(False,-1)/(m-1), evaluate(False,1)/(m-1)
print("L",slo.str(20),shi.str(20))
print("ratio",rlo.str(20),rhi.str(20))
demand(arb("6.210593495582") < slo and shi < rlo and rhi < arb("6.210593495584"))
print("6.210593495582 < rho < 6.210593495584")
