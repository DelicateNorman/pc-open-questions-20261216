"""Cross-check spin formulas and finite graph projections; floating point."""

import numpy as np
from math import comb, sqrt, isqrt
from numpy.polynomial.legendre import legvander


def c(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def modes(j):
    return np.array(
        [
            [
                sqrt(c(2 * j, j + m) / c(2 * j, d))
                * 2 ** (-j)
                * sum((-1) ** k * c(j - m, k) * c(j + m, d - k) for k in range(d + 1))
                for d in range(2 * j + 1)
            ]
            for m in range(-j, j + 1)
        ]
    )


def main(j, d):
    x = np.arange(-j, j + 1)
    V = modes(j)
    assert np.linalg.norm(V.T @ V - np.eye(2 * j + 1)) < 1e-11
    # Check against the angular momentum matrix, not the polynomial formula.
    a = np.sqrt((j - x[:-1]) * (j + x[:-1] + 1)) / 2
    assert np.linalg.norm((np.diag(a, 1) + np.diag(a, -1)) @ V + V * x) < 1e-10
    R = (V * 19.0 ** (-np.arange(2 * j + 1))) @ V.T
    R /= np.trace(R)
    b = 1
    span = isqrt(j)
    boundary = b - d
    i0 = j + boundary - span
    i1 = j + boundary + 1
    assert i0 >= 0 and d <= span + 1
    L = np.zeros((d, i1))
    vals = np.arange(span + 1) * 2 / span - 1
    for s in range(d):
        h = b - s
        basis = V[i0:i1, [0]] * legvander(vals, s)
        val = V[j + h, 0] * legvander(1 + 2 * (h - boundary) / span, s)[0]
        row = np.linalg.lstsq(basis.T, val, rcond=None)[0]
        L[d - 1 - s, i0:] = row
        assert np.max(abs(row @ V[i0:i1, : s + 1] - V[j + h, : s + 1])) < 5e-10
    W = np.vstack([np.eye(i1), L, np.zeros((j - b, i1))])
    Z = np.linalg.qr(W)[0]
    M = Z @ Z.T
    assert np.linalg.norm(M @ M - M) < 1e-10
    assert np.all(np.diag(M)[i1 : i1 + d] <= np.linalg.norm(L, axis=1) ** 2 + 1e-11)
    loss = np.diag(R)[: i1 + d].sum() - (R * M).sum()
    diff = V[i1 : i1 + d] - L @ V[:i1]
    q = 19.0 ** (-np.arange(2 * j + 1))
    err = ((diff**2) @ q).sum() / q.sum()
    assert -1e-11 <= loss <= err + 1e-10
    print(j, d, "projected power", (R * M).sum(), "loss", loss, "trial bound", err)


for j, d in [(8, 2), (16, 3), (28, 3), (48, 4), (72, 5), (120, 5)]:
    main(j, d)
