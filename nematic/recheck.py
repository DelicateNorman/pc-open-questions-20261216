"""Independent block calculation: staggered basis, tensor slices, no rounding."""
from fractions import Fraction as Q
import numpy as np


def flip(a,i):
    return np.flip(a,axis=i)


def hops(a):
    # Exchange 01 with 10, not 00 with 11, in these coordinates.
    out = np.zeros_like(a)
    for i in range(a.ndim-1):
        pair = np.moveaxis(a,(i,i+1),(0,1))
        dest = np.moveaxis(out,(i,i+1),(0,1))
        dest[0,1] += pair[1,0]
        dest[1,0] += pair[0,1]
    return out


def act(a,left,right):
    b = left*flip(a,0)+right*flip(a,-1)+2*hops(a)
    for i in range(1,a.ndim-1):
        b += 2*flip(a,i)
    return b


def witness(r,k):
    a = np.ones((2,)*r,dtype=object)
    for _ in range(65):
        a = act(a,k,k)
    return a


def form(a,b):
    return int(np.sum(a*b))


def test(r):
    z = witness(r,1)
    if z.min()<=0:
        raise ValueError("not positive")
    # Compare componentwise to 4*(R-1)*773/1000.
    if not np.all(1000*act(z,1,1) < 3092*(r-1)*z):
        raise ValueError("upper")
    a = witness(r,3)
    if not np.array_equal(a,np.flip(a,axis=tuple(range(r)))):
        raise ValueError("complement symmetry")
    norm = form(a,a)
    left = form(a,flip(a,0))
    right = form(a,flip(a,-1))
    # 2*chain with unit physical field at all sites, and a product link.
    lo = Q(form(a,act(a,2,2))*norm+left*right,4*r*norm*norm)
    if lo<=Q(769,1000):
        raise ValueError("lower")
    print("staggered calculation:",z.size,"strict entry inequalities;",
          "lower",float(lo),"upper < 0.773")


if __name__=="__main__":
    test(12)
