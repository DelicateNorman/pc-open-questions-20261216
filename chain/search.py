"""Optional discovery, not part of the rational check. Save stdout to JSON."""

import sys
import json
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh


def operators(b):
    codes = np.arange(1, 2**b)
    z = (codes >> np.arange(b)[:, None]) & 1
    D = np.abs(np.arange(b)[:, None] - np.arange(b))
    J = 0.5**D - np.eye(b)
    dst = codes ^ (1 << np.arange(b)[:, None])

    def ham(scale):
        w = (J * scale) @ z
        ii, jj = np.nonzero(w)
        return coo_matrix(
            (w[ii, jj], (dst[ii, jj], codes[jj])), shape=(1 << b, 1 << b)
        ).tocsr()

    pr = np.arange(b)
    cross = 2.0 ** (pr[:, None] - pr) / (2**b - 1)
    P = [
        coo_matrix((z[i], (codes, codes)), shape=(1 << b, 1 << b)).tocsr()
        for i in range(b)
    ]
    X = [
        coo_matrix(
            (np.ones(1 << b), (np.arange(1 << b), np.arange(1 << b) ^ (1 << i))),
            shape=(1 << b, 1 << b),
        ).tocsr()
        for i in range(b)
    ]
    return ham(1.0), ham(1.0 / (b - D)), cross + cross.T, P, X


def pf(A):
    return abs(eigsh(A, which="LA", k=1, v0=np.ones(A.shape[0]))[1][:, 0])


def find(b):
    h, a, c, p, x = operators(b)
    v = pf(h)
    u = pf(a)
    u[0] = 0
    for i in range(20):
        X = np.array([v @ (z @ v) for z in x])
        P = np.array([v @ (z @ v) for z in p])
        B = (
            h
            + sum(t * z for t, z in zip(c @ X, p))
            + sum(t * z for t, z in zip(c @ P, x))
        )
        v = pf(B)
    print(
        b,
        (v @ (h @ v) + P @ c @ X) / b,
        u @ (a @ u) + np.sqrt(2) * 2 ** (1 - b),
        min(u[1:]),
        file=sys.stderr,
    )
    return v, u


v, u = find(10)
w = {
    "size": 10,
    "left": [1307, 1000],
    "right": [131, 100],
    "block": [round(t * 10**13) for t in v],
    "majorant": [round(t * 10**13) for t in u[1:]],
}
print(json.dumps(w, indent=1))
