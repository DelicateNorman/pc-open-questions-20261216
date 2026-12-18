"""Rational enclosure of the full, one-period variance for sinh^2(2s)=1."""

from fractions import Fraction as F
from functools import cache
from math import comb


@cache
def seed(r, ell):
    # E[(1+u)^r (1-u)^ell]; u is the square of a uniform variable.
    if r:
        return 2 * seed(r - 1, ell) - seed(r - 1, ell + 1)
    if ell:
        return F(2 * ell, 2 * ell + 1) * seed(0, ell - 1)
    return F(1)


@cache
def pair(j, ell):
    return sum((-1) ** (j - r) * comb(j, r) * seed(r, ell) ** 2 for r in range(j + 1))


def raw(m):
    # E[(T + det(B_active B_active^*))^m]
    total = F(0)
    for j in range(m + 1):
        n = m - j
        avg = sum(
            comb(n, 2 * ell) * F(comb(2 * ell, ell), 4**ell) * pair(j, ell)
            for ell in range(n // 2 + 1)
        )
        total += F(comb(m, j) * 2**n, (2 * m + 1) * comb(2 * m, n)) * avg
    return total


def enclosure(order=36):
    # Approximate -log(1-h)/2, which differs from -S2 by a constant.
    r = F(3, 5)
    moments = [raw(m) for m in range(2 * order + 1)]
    h = [
        sum(comb(m, j) * 3 ** (m - j) * (-2) ** j * moments[j] for j in range(m + 1))
        / 5**m
        for m in range(2 * order + 1)
    ]
    mean = sum(h[m] / (2 * m) for m in range(1, order + 1))
    second = sum(
        h[i + j] / (4 * i * j) for i in range(1, order + 1) for j in range(1, order + 1)
    )
    var = second - mean**2
    error = r ** (order + 1) / (2 * (order + 1) * (1 - r))
    assert r / (2 * (1 - r)) < 1
    return var - 2 * error, var + 2 * error


if __name__ == "__main__":
    lo, hi = enclosure()
    scale = 10**11
    print(lo * scale // 1, -((-hi * scale) // 1), "in units of 1e-11")
