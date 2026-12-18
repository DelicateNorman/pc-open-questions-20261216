"""Test polarization polynomial on every nine-dimensional representative."""

from catalog import contractions, rank, kernel, rows
from itertools import combinations
import sys


def wedge(x, y, n):
    return sum(
        1 << b
        for b, (i, j) in enumerate(combinations(range(n), 2))
        if ((x >> i & y >> j) ^ (x >> j & y >> i)) & 1
    )


def monomials(a, b, N):
    # The coefficient vector of a(z)+b(z)+a(z)b(z) in the Boolean algebra.
    # A separate N by N bit block records off-diagonal terms (symmetric).
    out = a ^ b ^ (a & b)
    for j in range(N):
        v = (a if b >> j & 1 else 0) ^ (b if a >> j & 1 else 0)
        out ^= v << ((j + 1) * N)
    return out


def total(B):
    n = len(B[0])
    value = 0
    active = 0
    for x in range(1, len(B)):
        if rank(B[x]) != n - 3:
            continue
        R = kernel(B[x])
        assert len(R) == 7 and x in R
        a, b, c = sorted({wedge(x, y, n) for y in R} - {0})
        assert a ^ b == c
        value ^= monomials(a, b, n * (n - 1) // 2)
        active += 1
    return value, active


if __name__ == "__main__":
    path = sys.argv[1]
    tested = 0
    for i, z in enumerate(rows(path), 1):
        value, count = total(contractions(z))
        assert value == 0
        tested += count
    print("zero polynomials for all 348 rows;", tested, "individual contributions")
