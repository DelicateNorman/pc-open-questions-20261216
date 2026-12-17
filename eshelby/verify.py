"""Exact finite witnesses for the ridge norm and the axial obstruction. Python 3."""
from fractions import Fraction as Q
from functools import cache
from math import comb, factorial as fac


@cache
def leg(n, d=0):
    # Arbitrary derivative from Rodrigues' formula, ascending monomials.
    return {n - 2*k - d: Q((-1)**k * fac(2*n-2*k),
                            2**n * fac(k)*fac(n-k)*fac(n-2*k-d))
            for k in range((n-d)//2+1)}


def ev(poly, t):
    return sum(c*t**i for i, c in poly.items())


def moment(n, poly):  # uniform probability on [-1,1]
    return sum(v/(m+n+1) for m, v in poly.items() if (m+n) % 2 == 0)


@cache
def sphere7(i, j):
    if i % 2 or j % 2:
        return Q(0)
    if i:
        return (i-1)*sphere7(i-2, j)/(i+j+5)
    if j:
        return (j-1)*sphere7(i, j-2)/(j+5)
    return Q(1)


def cross(i, j, a, b):
    # Integrate Z_i''(X) Z_j''(a X + b Y) over S^6 directly.
    return sum(u*v*comb(k,r)*a**(k-r)*b**r*sphere7(m+k-r,r)
               for m,u in leg(i,2).items() for k,v in leg(j,2).items()
               for r in range(0,k+1,2))


def axial(p, k, power):
    # Taylor derivative on a zonal density of degree k (omit common sign).
    return leg(k,p+2).get(0,Q(0))*moment(p+power,leg(k))


def square(L, k):
    # Azimuthal mean of Re(x+iy)^L squared, projected onto Legendre k.
    return Q(2*k+1,2)*sum((-1)**r*comb(L,r)*moment(2*r,leg(k))
                           for r in range(L+1))


def require(cond, msg):
    if not cond:
        raise ValueError(msg)


def check(L, t, gap, norm_factor, lowering_shift):
    j = L
    for k in range(j+1):
        value = sum(c*moment(r,leg(k)) for r,c in leg(j,2).items())
        expected = Q((j-k)*(j+k+1),2) if (j-k)%2==0 else 0
        require(value == expected, "wrong zonal multiplier")
    for m in range(j+1):
        # Ratios of L2 norms of the associated Legendre factors.
        a2 = Q((j-m)*(j+m), (2*j+1)*(2*j-1))
        b2 = Q((j+1-m)*(j+1+m), (2*j+1)*(2*j+3))
        require(b2 == t + Q(2*j-1,2*j+3)*a2, "wrong resonance")
        require((a2 == 0 and a2+b2 == t) == (m == j), "kernel")
    require(cross(j,j,Q(3,5),Q(4,5)) ==
            norm_factor*ev(leg(j,2),Q(3,5)), "wrong ridge factor")
    k = 2*L
    y = square(L,k)
    require(y != 0, "missing quadratic obstruction")
    for p in [k-4,k-2]:
        c11,c12 = axial(p,p+2,2), axial(p,p+4,2)
        c21,c22 = [axial(p,i,4)-t*axial(p,i,2) for i in [p+2,p+4]]
        require(c11*c22-c12*c21 != 0 and c12==0, "rank loss")
        for n in range(k+6):
            if n not in [p+2,p+4]:
                require(axial(p,n,2)==axial(p,n,4)==0, "leakage")
    # The r^(-p-1) Taylor laws require *different* degree-k corrections.
    upper = Q(k-1,2)*y
    lower = Q(k-3,2)*y*lowering_shift
    require(upper-lower == gap*y and upper != lower, "wrong shell gap")
    return y


def run():
    num = 0
    for a,b in [(Q(1),Q(0)), (Q(0),Q(1)), (Q(5,13),Q(12,13))]:
        for i in range(2,15):
            for j in range(i,15):
                target = Q(15,2*j+1)*ev(leg(j,2),a) if i==j else 0
                require(cross(i,j,a,b)==target,"weighted ridge integral")
                num += 1
    print(num, "exact ridge integrals on S^6 including cross degrees")
    for L in range(3,25):
        y = check(L,Q(1,2*L+3),1,Q(15,2*L+1),1)
        if L in (3,4,12,24):
            print("L", L, "resonance", Q(1,2*L+3), "forced gap", y)
    print("L=3..24: zonal weights, kernel, paired axial projections and gap OK")
    for bad in [(Q(1,8),1,Q(15,7),1), (Q(1,9),0,Q(15,7),1),
                (Q(1,9),1,Q(14,7),1), (Q(1,9),1,Q(15,7),-1)]:
        try:
            check(3,*bad)
        except ValueError as ex:
            print("rejected:", ex)
        else:
            raise RuntimeError("negative control accepted")


if __name__ == "__main__":
    run()
