"""Recompute angular factors via endpoint powers; audit the bump by local Taylor series."""
from math import comb, factorial
import sympy as s
from verify import x,r,h,kernels,parameters


def check(ok):
    if not ok:
        raise ArithmeticError("independent comparison failed")


def moment(j):
    return ((1+r)**(j+1)-(1-r)**(j+1))/(j+1)


def via_distance(k):
    return sum(comb(k,j)*r**(k-j)*(moment(j)+
               h*((1+r*r)*moment(j)-moment(j+2))/(4*r))
               for j in range(k+1))/2


if __name__=="__main__":
    for k,T in enumerate(kernels()):
        check(s.cancel(T-via_distance(k))==0)
        check(s.degree(T,r)<=k+2)
    check(s.expand(via_distance(4)).coeff(r,6)==8*h/21)
    # Expand exp(-1/(1-(x+t)^2)+1/(1-x^2)) in t by
    # convolution and exponential series, with no differentiation.
    w=1-x*x
    inv=[1/w]
    coeff=[s.S.One]
    L=1
    for n in range(1,8):
        inv.append(s.cancel((2*x*inv[-1]+(inv[-2] if n>1 else 0))/w))
        coeff.append(s.cancel(-sum(j*inv[j]*coeff[n-j] for j in range(1,n+1))/n))
        P=s.Poly(s.cancel(factorial(n)*coeff[n]*w**(2*n)),x)
        check(P.eval(1)==(-2)**n and P.eval(-1)==2**n)
        if n in (6,7):
            L+=2*6**n*factorial(2*n)*sum(abs(int(a)) for a in P.all_coeffs())
            print("derivative order, polynomial:",n,P.as_expr())
    check(L==parameters()[0])
    print("five distance moments and seven derivative polynomials checked; L =",L)
