"""Noncrossing matching method. Integer permanent polynomials by interpolation."""

from flint import fmpz_mat, fmpq_mat
from functools import cache


@cache
def match(n):
    if not n:
        return [()]
    return [
        ((1, 2 * j),)
        + tuple((a + 1, b + 1) for a, b in left)
        + tuple((a + 2 * j, b + 2 * j) for a, b in right)
        for j in range(1, n + 1)
        for left in match(j - 1)
        for right in match(n - j)
    ]


def rowpair(x, y):
    return [
        [
            ((i == a) + (j == b) - (i == b) - (j == a), max(0, min(j, b) - max(i, a)))
            for a, b in y
        ]
        for i, j in x
    ]


def permanent(matrix):
    n = len(matrix)
    m = [0] * (1 << n)
    m[0] = 1
    for i in range(1, (1 << n)):
        row = matrix[i.bit_count() - 1]
        s = i
        while s:
            bit = s & -s
            m[i] += m[i - bit] * row[bit.bit_length() - 1]
            s -= bit
    return m[-1]


def values(m):
    pats = match(m)
    n = len(pats)
    mats = [fmpz_mat(n, n) for d in range(m + 1)]
    for i, x in enumerate(pats):
        for j in range(i + 1):
            y = pats[j]
            pairs = rowpair(x, y)
            for d, A in enumerate(mats):
                A[i, j] = A[j, i] = permanent(
                    [[u + d * w for u, w in col] for col in pairs]
                )
    return mats


def basis(m):
    # Evaluate coefficient functionals via an exact Vandermonde inverse.
    V = fmpq_mat([[s**j for j in range(m + 1)] for s in range(m + 1)]).inv()
    return V


def dot(a, b):
    return (a.transpose() * b)[0, 0]


def combine(mats, c):
    total = mats[0] * 0
    for A, k in zip(mats, c):
        total += A * k
    return total


def results(m, points):
    V = basis(m)
    matrices = list(map(fmpq_mat, values(m)))
    g = [combine(matrices, [V[j, i] for i in range(m + 1)]) for j in range(m + 1)]
    nesting = tuple((i, 2 * m + 1 - i) for i in range(1, m + 1))
    idx = match(m).index(nesting)
    w = fmpq_mat([[int(i == idx)] for i in range(len(match(m)))])
    v = g[0] * w
    z = g[1] * w
    second = dot(z, g[0].solve(z))
    if m >= 2:
        second -= dot(w, g[2] * w)
    series = [-dot(w, z) / 2**m, second / 2**m]
    probs = []
    for d in points:
        A = combine(g, [d**j for j in range(m + 1)])
        probs.append(dot(v, A.solve(v)) / 2**m)
    return series, probs
