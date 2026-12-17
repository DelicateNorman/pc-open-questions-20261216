"""Check a rational packet bound, with outward-rounded Arb balls."""
from fractions import Fraction
from flint import arb, ctx
import sys


def real(q):
    return arb(q.numerator)/q.denominator


def bounds(a,t):
    if not (a>0 and a<2 and t>=0 and t.is_finite()):
        raise ValueError("outside the open exponent range or negative mixing")
    pi=arb.pi()
    g=arb.gamma
    pair=2**(4+a)*(g(2+a/4)/g((2-a)/4))**2
    gas=a*(3+a)*(4+a)*pi.sqrt()*g((3+a)/2)/(4*g(1-a/2))
    T=3/(6+a)
    V=T/gas
    f=3/(32*pi)
    C=2*pi*pi/((1+a)*g(1+a)*(pi*a/2).sin())
    M=C*a*3**(a-2)/(6*pi)**3
    u=1/(1+t*t)
    denominator=V*u*u+2*f*M*t*u
    if not (denominator>0 and T>0 and V>0 and M>0):
        raise ArithmeticError("positive denominator or prefactor not certified")
    R=(T+2*f*2**(3+a)*t*t*u)/denominator
    return pair,gas,R


def certify(lo,hi,t,gap,n):
    if not (0<lo<=hi<2 and t>=0 and gap>=0 and 1<=n<=10000):
        raise ValueError("invalid certificate")
    width=(hi-lo)/n
    for k in range(n):
        a=real(lo+k*width).union(real(lo+(k+1)*width))
        P,F,R=bounds(a,real(t))
        if not (R+real(gap)<P and R+real(gap)<F):
            raise ArithmeticError(f"strict improvement not certified in cell {k}")
    return n


if __name__=='__main__':
    ctx.prec=220
    params=sys.argv[1:] or ["0.74854895974","0.74854896","0.000026","0.000000007","32"]
    if len(params)!=5:
        sys.exit("usage: verify.py LO HI T GAP CELLS (first four rational, last integer)")
    try:
        n=certify(*(Fraction(z) for z in params[:4]),int(params[4]))
    except (ValueError,ArithmeticError) as e:
        sys.exit(str(e))
    print("Certified R+gap < min(P,F) in all",n,"cells:",*params[:4])
