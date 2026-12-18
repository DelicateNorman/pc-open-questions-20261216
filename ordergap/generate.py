"""Construct rational brackets for the illustrative cases."""

import json
from math import isqrt
from verify import isolate, u, verify


def split(N):
    # 19*N*sqrt(6) is irrational; exact floor for N*x_star.
    m = (54 * N - isqrt(6 * (19 * N) ** 2) - 1) // 100
    return m, N - m


def build(m, n):
    lo, hi = isolate(m, n)
    r = (lo + hi) / 2
    a = u(m, r)
    beta = n * r - (m + 2) * a
    L = n * (n + 2 - m * r) - m * beta
    # Independent expression via tr D.
    z = (m + n) * (2 * beta + 6 * n * (a + r)) / L
    scale = 10**10
    near = int(scale * z)

    def pair(f):
        return [f.numerator, f.denominator]

    case = {
        "m": m,
        "n": n,
        "r": [pair(lo), pair(hi)],
        "scaled_gap": [[near - 1, scale], [near + 2, scale]],
    }
    verify(case)
    return case


if __name__ == "__main__":
    print(
        json.dumps(
            [build(1, n) for n in [18, 33, 100, 300, 10**6]]
            + [build(*split(N)) for N in [100, 1000, 10**4, 10**6, 10**10, 10**15]],
            indent=1,
        )
    )
