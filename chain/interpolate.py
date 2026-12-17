"""Independent low moments with exact polynomial interpolation on site subsets."""

from math import prod
from fractions import Fraction as Q
from itertools import product
import numpy as np
import sympy as s


def switches(k):
    x = []
    z = []
    for j in range(k):
        e = np.arange(1 << k)
        x.append(np.eye(1 << k, dtype=object)[e ^ (1 << j)])
        z.append(np.diag(1 - 2 * ((e >> j) & 1)).astype(object))
    return x, z


def tests(k):
    x, z = switches(k)
    terms = [
        (i, j, z[i] @ x[j] + x[i] @ z[j]) for i in range(k) for j in range(i + 1, k)
    ]
    # Specifying an index subset restricts bonds. All single fields stay at bulk value.
    for mask in range(1, 1 << k):
        nodes = [j for j in range(k) if mask >> j & 1]
        if len(nodes) < 2:
            continue
        yield (
            (-1) ** (k - len(nodes)),
            [x[j] for j in nodes],
            [(i, j, a) for i, j, a in terms if i in nodes and j in nodes],
        )


def gap_weights(n):
    grid = range(1, 2 * n + 1)
    V = s.Matrix([[t**h for t in grid] for h in grid])
    rhs = s.Matrix([s.Rational(1, 2**h - 1) for h in grid])
    return [(t, Q(w)) for t, w in zip(grid, V.inv() * rhs)]


def value(n, k):
    total = Q()
    ops = list(tests(k))
    for datum in product(gap_weights(n), repeat=k - 1):
        grid, wts = zip(*datum)
        a = 0
        for sign, roots, pairs in ops:
            H = 2 * sum(roots)
            for i, j, b in pairs:
                H -= prod(grid[i:j]) * b
            for obs in roots:
                for _ in range(n):
                    obs = H @ obs - obs @ H
                a += sign * int((obs * obs).sum())
        total += a * prod(wts)
    return total / (2 ** (2 * n + k))


if __name__ == "__main__":
    for n in range(1, 4):
        ans = sum(value(n, k) for k in range(2, n + 2))
        print(n, ans, flush=True)
