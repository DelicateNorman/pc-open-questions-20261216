"""Figure 5(a,b): exact interpolation and subdivision. No floating point."""
from itertools import product
from math import comb, lcm

import numpy as np
from sympy import Matrix, QQ

from verify import a, b, f, mid, normal, check

degrees = (8, 6, 6)


def cleared(u, v, d, x, y, r):
    """Returns N,D with z=N/(2D), and the inner fraction F."""
    F = (1-d)*u+d*v
    du, dv = x+u*(y-x), x+v*(y-x)
    U = (1-d)*x*y+d*(y+v*(x-y))*du
    V = (1-d)*(y+u*(x-y))*dv+d*x*y
    T = r*y*dv+(F-r)*V
    D = F*du*T
    N = (r*U+(F-r)*y*du)*T + F**2*y*V*du
    return N, D, F


def sample(points, params, h):
    N, D, F = cleared(*points, *params)
    L = 2*(mid+h*normal)*D-N
    R = normal*D
    return L.x*R.x+L.y*R.y, F-params[2]


def to_net(data):
    """Invert Bernstein collocation matrices, up to positive factors."""
    for j, n in enumerate(degrees):
        mat = Matrix([[comb(n,k)*i**k*(n-i)**(n-k) for k in range(n+1)]
                      for i in range(n+1)]).inv()
        den = lcm(*(int(c.q) for c in mat))
        coeff = np.array([[int(c*den) for c in row] for row in mat.tolist()], dtype=object)
        view = np.moveaxis(data, j, 0)
        new = coeff @ view.reshape(n+1, -1)
        data = np.moveaxis(new.reshape(view.shape), 0, j)
    return data


def initial(params, h):
    data = np.empty(tuple(n+1 for n in degrees)+(2,), dtype=object)
    for ix in np.ndindex(data.shape[:3]):
        pts = tuple(QQ(k,n) for k,n in zip(ix,degrees))
        data[ix] = sample(pts, params, h)
    den = lcm(*(int(v.denominator) for v in data.flat))
    return to_net(np.vectorize(lambda x: int(x*den), otypes=[object])(data))


def bisect(data, j):
    t = np.moveaxis(data, j, 0)
    sides = [], []
    while len(t):
        for dest, row in zip(sides, (t[0], t[-1])):
            dest.append(row*(1 << (len(t)-1)))
        t = t[:-1]+t[1:]
    for s in (sides[0], sides[1][::-1]):
        yield np.moveaxis(np.stack(s), 0, j)


def prove(params, h=QQ(63,250)):
    pending = [(initial(params,h), 0)]
    proved = outside = depth = 0
    while pending:
        t, k = pending.pop()
        depth = max(depth,k)
        if t[...,0].min() >= 0:
            proved += 1
        elif t[...,1].max() < 0:
            outside += 1
        else:
            for c in product((0,-1), repeat=3):
                if t[c][1] >= 0 and t[c][0] < 0:
                    raise ValueError("false at an admissible corner")
            check(k < 60)
            pending.extend((s,k+1) for s in bisect(t,k%3))
    return proved, outside, depth


if __name__ == "__main__":
    for case in [(a,b,f), (b,a,1-f)]:
        print(case, "proved, excluded, max depth:", prove(case), flush=True)
    print("Figure 5(a) at 0.251611:", prove((a,b,f), QQ(251611,1000000)))
