"""Eighth moment by the squared polynomial matrix on ordered subsets."""

from collections import Counter
from fractions import Fraction as Q
from math import prod
import numpy as np


def solve(k, root, n=4):
    eye = np.eye(2**k, dtype=np.int64)
    inds = np.arange(2**k)
    x = [eye[inds ^ (1 << j)] for j in range(k)]
    z = [np.diag(1 - 2 * ((inds >> j) & 1)) for j in range(k)]
    zero = (0,) * (k - 1)
    terms = [(0, zero, 2 * sum(x))]
    for i in range(k):
        for j in range(i):
            terms.append(
                (
                    (1 << i) | (1 << j),
                    tuple(int(j <= t < i) for t in range(k - 1)),
                    -z[i] @ x[j] - z[j] @ x[i],
                )
            )
    cur = {(1 << root, zero): x[root]}
    for _ in range(n):
        new = {}
        for (mask, deg), D in cur.items():
            for used, power, A in terms:
                if used and not mask & used:
                    continue
                y = A @ D - D @ A
                if not y.any():
                    continue
                key = (mask | used, tuple(p + q for p, q in zip(deg, power)))
                if key in new:
                    new[key] += y
                else:
                    new[key] = y
        cur = {k0: v for k0, v in new.items() if v.any()}
    keys = list(cur)
    V = np.stack([cur[t].ravel() for t in keys])
    # Upper bound on every partial dot product; see checks.md.
    assert 1 <= n <= 4 and 2 <= k <= 5 and 2**k * (2 * k * (k + 1)) ** (2 * n) < 2**63
    gram = V @ V.T
    poly = Counter()
    for i, j in zip(*np.nonzero(gram)):
        a, u = keys[i]
        b, v = keys[j]
        if a | b == (1 << k) - 1:
            power = tuple(r + t for r, t in zip(u, v))
            assert all(power)
            poly[power] += int(gram[i, j])
    return sum(Q(int(c), prod(2**r - 1 for r in w)) for w, c in poly.items()) / 2 ** (
        2 * n + k
    )


if __name__ == "__main__":
    m = Q()
    for k in range(2, 6):
        vals = [solve(k, r) for r in range(k)]
        assert vals == vals[::-1]
        print(k, "sites", sum(vals), flush=True)
        m += sum(vals)
    print("mu8", m)
