"""Rebuild full position-space replica kernels, without Fourier reduction."""
from itertools import product
from random import Random
import sympy as s
from verify import measure


def squared(sizes, W, single=None):
    labels = [i for i, n in enumerate(sizes) for _ in range(n)]
    n = W.rows
    reps = list(product(range(3), repeat=2 if single is None else 1))
    ids = []
    for ix in reps:
        for k, group in enumerate(labels):
            t = list(ix)
            if single is None and group < 2:
                t[group] = (t[group]+1) % 3
            if single == group:
                t[0] = (t[0]+1) % 3
            ids.append(n*reps.index(tuple(t))+k)
    K = s.kronecker_product(s.eye(len(reps)), W)
    M = (K + K.conjugate().extract(ids, ids))/2
    return s.cancel(W.as_real_imag()[0].det()**len(reps)/M.det(method="domain-ge"))


def raw(sizes, W):
    z = squared(sizes, W)
    cuts = s.prod(squared(sizes, W, i) for i in range(3))
    return s.cancel(cuts**3/z**2)


def covariance(sizes, W):
    R, J = W.as_real_imag()
    C = R.inv()
    V = C.row_join(-C*J).col_join((-J*C).row_join(R+J*C*J))
    n = W.rows
    order = [k for i in range(n) for k in (i, i+n)]
    return measure([2*k for k in sizes], V.extract(order,order))


def check(sizes, W):
    r = raw(sizes, W)
    rv, triangle = covariance(sizes, W)
    assert rv == r and (rv == 1) == triangle
    if all(v.is_real for v in W):
        u, b = measure(sizes, W)
        assert u**2 == r and b == triangle
    return r


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    base = check([1,1,1], s.eye(3)+s.ones(3))
    assert base == s.Rational(1250,1331)**2
    print("literature example, exp(24 GM):", base)
    rng = Random(1115)
    count = 0
    for sizes in [[1,1,1], [2,1,1], [1,2,2], [2,2,2]]:
        n = sum(sizes)
        for scale in (0,1):
            L, H = [s.Matrix(n,n,lambda i,j: rng.randrange(-2,3)) for _ in range(2)]
            W = s.eye(n)+L.T*L+s.I*scale*(H+H.T)
            assert check(sizes,W) < 1
            count += 1
    print(count, "real and complex kernels matched")
