"""Independent real-space tests. No Fourier inversion or ridge polynomials used."""
from fractions import Fraction as Q
from math import comb, prod
from functools import cache


@cache
def integr(i,j,k):
    # S^2 monomial, input exponents divided by two
    def df(n):
        return prod(range(1, 2*n+1, 2))
    return Q(df(i)*df(j)*df(k),df(i+j+k+1))


@cache
def expand(n, power):
    # Taylor coefficient X^n of (1-2sX+X^2)^power as a polynomial in s.
    b = Q(1)
    out = {}
    for i in range(n+1):
        if 2*i>=n:
            out[2*i-n] = b*comb(i,n-i)*(-2)**(2*i-n)
        b *= (power-i)/(i+1)
    return out


def response(L):
    # Transverse observation on the x axis; h = Re (x+iy)^L.
    # N kernel = 1/r; P kernel = (1-z^2/r^2)/(2r), up to 1/(4 pi).
    def average(power,z_pairs):
        return sum(c*(-1)**k*comb(L,2*k)*integr((L-2*k+i)//2,k,z_pairs)
                   for i,c in expand(L,power).items() for k in range(L//2+1))
    n = average(Q(-1,2),0)
    p = (n-average(Q(-3,2),1))/2
    if n!=Q(1,2*L+1) or p/n!=Q(1,2*L+3):
        raise ArithmeticError("transverse coefficient")
    return p/n


def integ(a, b):
    return sum(x*y/(i+j+1) for i,x in a.items() for j,y in b.items()
               if (i+j)%2==0)


def fields(n,t):
    # Axial observation. The transverse numerator of P does not depend on X.
    N = expand(n,Q(-1,2))
    W = {i:-t*c for i,c in N.items()}
    for i,c in expand(n,Q(-3,2)).items():
        W[i] = W.get(i,0)+c/2
        W[i+2] = W.get(i+2,0)-c/2
    return N,W


def mismatch(L,t):
    # Fit the higher zonal correction by one axial N equation.
    # Then fit the next lower one by a second N equation.
    # Test the remaining W equation without fitting anything else.
    k = 2*L
    square = {2*i: Q((-1)**i*comb(L,i),2) for i in range(L+1)}
    upper = fields(k,t)[0]
    lower,W = fields(k-2,t)
    top = Q(k-1,2)*integ(upper,square)/integ(upper,upper)
    low = Q(k-3,2)*integ(lower,square)/integ(lower,lower)
    left = top*integ(W,upper)+low*integ(W,lower)
    right = Q(k-3,2)*integ(W,square)
    return (left-right)/integ(W,upper)


if __name__ == "__main__":
    for L in range(3,33):
        t = response(L)
        gap = mismatch(L,t)
        # Leading term of the azimuthal mean divided by the leading
        # term of the zonal polynomial of degree 2L.
        expected = Q((-1)**L * 2**(2*L-1),comb(4*L,2*L))
        if not gap or gap != expected:
            raise ArithmeticError((L,t,gap,expected))
        if L in (3,4,12,24,32):
            print(L, t, gap)
    print("real-space shell fit L=3..32: incompatible at second order")
