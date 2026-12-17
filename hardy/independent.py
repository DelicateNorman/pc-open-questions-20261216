"""Different formulas and a division-free comparison on the improvement band."""
from flint import arb, ctx
from fractions import Fraction
import sympy as s

ctx.prec=330
u,r=s.symbols("u r",positive=True)
moment=s.integrate(3*r**(2+u)*(1-3*r/4+r**3/16),(r,0,2))
if s.simplify(moment-9*2**(3+u)/((3+u)*(4+u)*(6+u)))!=0:
    raise ArithmeticError("distance integral")
# Frequency normalization from the overlap of shifted unit-height boxes.
d=s.Rational(1,2)
norm3=(2*s.integrate((1-r/d)**2,(r,0,d)))**3
if norm3!=s.Rational(1,27):
    raise ArithmeticError("overlap normalization")


def real(q):
    return arb(q.numerator)/q.denominator


def check(a):
    t=real(Fraction(13,500000))
    eps=real(Fraction(7,10**9))
    pi=arb.pi()
    # Heat-kernel evaluation of the 3D cosine integral.
    C=pi*pi.sqrt()*(1-a/2).gamma()/(2**a*(a/2)*((3+a)/2).gamma())
    dist=9*2**(3+a)/((3+a)*(4+a)*(6+a))
    density=(4*pi/3)/(2*pi)**3
    V=density*C*dist/2
    T=3/(6+a)
    h=a/4
    # Reflection, recurrence and duplication for the gamma quotient.
    P=16/pi*((1+h)*(1+2*h).gamma()*(pi*h).cos())**2
    f=(1/(4*pi))**3/density
    M=C*real(Fraction(1,27))/(2*pi)**3*a*3**(a-2)
    if not (f>0 and T>0 and V>0 and P>0 and M>0):
        raise ArithmeticError("nonpositive term")
    x=1+t*t
    kinetic=x*(x*T+2*f*t*t*2**(3+a))
    potential=V+2*f*t*x*M
    if not ((P-eps)*potential>kinetic and (T-eps*V)*potential>kinetic*V):
        raise ArithmeticError("comparison failed")


# Endpoints given by different rational expressions than the main verifier.
for k in range(65):
    left=Fraction(74854896,10**8)-Fraction(26*(65-k),65*10**11)
    right=left+Fraction(26,65*10**11)
    check(real(left).union(real(right)))
print("Distance and support integrals exact; both improvements > 7e-9 on 65 cells")
