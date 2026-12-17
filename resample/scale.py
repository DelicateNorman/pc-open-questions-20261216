"""Independent numerical checks of the entrance constants. Requires mpmath."""
import mpmath as mp

mp.mp.dps = 110
p, q = mp.mpf(1), mp.mpf(3)
t = mp.mpf("1e-38")


def quotient(y, s):
    v = s*mp.exp(y)
    return (mp.expm1(-v)+v)/s**2


def test(b):
    # Use c=1. Integrate the original difference with x=exp(y).
    nu = (b+1)/2
    if b < 2:
        d = (mp.power(2,2*b-1)*mp.gamma(nu)*mp.gamma(2-b) /
             (b*(b+1)*mp.gamma(2-nu)))
        def integrand(y):
            return (quotient(y,p)-quotient(y,q))*mp.exp(-(1+b)*y)
        K = mp.quad(integrand,[-140,-50,-12,0,12,50,140])
    else:
        K = (q-p)/6
        d = mp.mpf(2)/3

    # Decaying solution in modified Bessel functions; differentiate numerically.
    def right(s):
        def phi(time):
            r = s*time/2
            return mp.power(2,1-nu)*r**nu*mp.besselk(nu,r)/mp.gamma(nu)
        return -4*d*t**(-b)*mp.diff(phi,t)/s**2

    discrepancy = abs(right(p)-right(q)-2*K)
    if discrepancy > mp.mpf("1e-27"):
        raise ArithmeticError((b,d,discrepancy))
    print("b",mp.nstr(b,4),"d/c",mp.nstr(d,15),
          "absolute residual",mp.nstr(discrepancy,4))


if __name__ == "__main__":
    for value in ("0.5","1","1.5","2"):
        test(mp.mpf(value))
