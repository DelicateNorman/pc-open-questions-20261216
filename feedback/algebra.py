"""Exact low-order checks independent of jet transport."""
from itertools import combinations, combinations_with_replacement
from math import factorial
from random import Random

import numpy as np
from sympy import Matrix, symbols

from verify import eliminate, rows


def smallest():
    a, b, c, d, e = v = symbols("a b c d e")
    u, w = a+c+e, b+d+e
    r = u*w - e**2
    x = (a*w + e*b)/r
    y = (b*u + e*a)/r
    X, Y = [Matrix([f.diff(s) for s in v]) for f in (x, y)]
    at = dict(zip(v, range(1, 6)))
    J = X.jacobian(v)
    basis = [X.subs(at).T]
    for i in range(3):
        basis.append(Y.subs(at).T / factorial(i))
        if i < 2:
            Y = Y.jacobian(v)*X - J*Y
    A = Matrix.vstack(*basis)
    assert A * Matrix(range(1, 6)) == Matrix.zeros(4, 1)
    print("n=2 exact scaled minor", A[:, :-1].det())
    for p in (1009, 1013):
        res = A.applyfunc(lambda z: int(z.p)*pow(int(z.q), -1, p) % p)
        assert np.array_equal(np.array(res.tolist()), rows(2, p, list(range(1, 6))))


def samples(n, seed):
    # Columns for independent affine and edge-square weights on grad x_1.
    # Use grouped constraints, allowing no cancellation between degrees.
    rng = Random(seed)
    p = 2003
    edges = list(combinations(range(n), 2))
    m = 2*n + len(edges)
    sym = list(combinations_with_replacement(range(m), 2))
    constraints = [[], [], []]
    for _ in range(len(sym)+14):
        g = [rng.randrange(1, 20) for _ in range(m)]
        K = Matrix.diag(*[g[i]+g[n+i] for i in range(n)])
        for (i, j), t in zip(edges, g[2*n:]):
            K[i, i] += t
            K[j, j] += t
            K[i, j] -= t
            K[j, i] -= t
        if int(K.det()) % p == 0:
            continue
        R = K.inv_mod(p)
        x = list(map(int, R * Matrix(g[:n])))
        z = list(map(int, R[:, 0]))
        grad = [(1-x[i])*z[i] for i in range(n)] + [-x[i]*z[i] for i in range(n)]
        grad += [(x[j]-x[i])*(z[i]-z[j]) for i, j in edges]
        assert sum(a*b for a, b in zip(g, grad)) % p == 0
        constraints[0].append(grad)
        constraints[1].append([grad[i]*g[j]+(grad[j]*g[i] if i != j else 0)
                               for i, j in sym])
        constraints[2].append([a*a*b for a, b in zip(g, grad)])
    ranks = [eliminate(A, p)[0] for A in constraints]
    assert ranks == [m, len(sym)-1, m]
    print("n", n, "constant / symmetric linear / edge-square ranks", ranks)


if __name__ == "__main__":
    smallest()
    for size in range(2, 7):
        samples(size, 3400+size)
