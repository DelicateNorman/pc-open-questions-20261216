"""Second proof using material amounts and coefficients on the positive orthant."""
from itertools import product
from math import comb, lcm

import numpy as np
from sympy import QQ_I as G
from sympy.polys.rings import ring

R, x, y, q = ring("x,y,q", G)
M, C = G(-22,46)/13, G(244,3071)/485
center, direction = (M+C)/2, G(0,1)*(C-M)


def chart(flip, reverse, first, h):
    a, b = G(-4,1), G(4,3)
    P, Q = 4, 6
    if flip:
        a, b, P, Q = b, a, Q, P
    j, k = (x,x*y) if first else (x*y,x)
    p, s = j*(P//2), k*Q
    m, n = P-p, (Q-s)*q
    if reverse:
        p, m, s, n = m, p, n, s
    t = Q-s-n
    # Weighted harmonic sums have denominators d,e.
    d, e = b*p+a*s, b*m+a*n
    U = a*b*(p+s)**2 + d*(a*m+b*(n+t))
    V = (a*p+b*s)*e + a*b*(m+n)**2
    W = (10-t)**2*b*e+t*V
    N = (U*W+100*b*V*d).exquo(x)
    D = (20*d*W).exquo(x)
    L, B = (center+direction*h)*D-N, direction*D
    conj = R.from_dict({key:G(z.x,-z.y) for key,z in B.items()})
    poly = L*conj
    deg = tuple(int(poly.degree(i)) for i in range(3))
    t = np.zeros(tuple(n+1 for n in deg), dtype=object)
    den = lcm(*(int(z.x.denominator) for z in poly.values()))
    for key, z in poly.items():
        t[key] = int(z.x*den)
    return t


def transform(t, j, mode):
    u = np.moveaxis(t,j,0)
    n = len(u)-1
    # Coefficients after substitution r/(1+r), r/2, or (1+r)/2.
    if mode == "orthant":
        op = [[comb(n-k,i-k) if k <= i else 0 for k in range(n+1)] for i in range(n+1)]
    elif mode == "left":
        op = [[(1 << (n-k)) if k == i else 0 for k in range(n+1)] for i in range(n+1)]
    elif mode == "right":
        op = [[comb(k,i) << (n-k) for k in range(n+1)] for i in range(n+1)]
    else:
        raise ValueError(mode)
    v = np.array(op,dtype=object) @ u.reshape(n+1,-1)
    return np.moveaxis(v.reshape(u.shape),0,j)


def certify(t, level=0):
    b = t
    for j in range(3):
        b = transform(b,j,"orthant")
    if b.min() >= 0:
        return 1, level
    if level >= 48:
        raise ValueError("certificate failed")
    j = (level+2)%3
    a, i = certify(transform(t,j,"left"),level+1)
    c, k = certify(transform(t,j,"right"),level+1)
    return a+c, max(i,k)


if __name__ == "__main__":
    for flip in [False,True]:
        for h in ([G(63)/250] if flip else [G(63)/250,G(251611)/1000000]):
            for reverse, first in product([False,True],repeat=2):
                t = chart(flip,reverse,first,h)
                print(flip,h,reverse,first,t.shape,certify(t))
