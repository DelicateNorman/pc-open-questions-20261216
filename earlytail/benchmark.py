"""Cross-check normalized cumulants without one-level first-step recursions."""

from fractions import Fraction as Q
from math import prod, factorial, lcm
from random import Random
from sympy import zeros
from renewal import renewal


def square(a, k):
    return sum(
        (a[j] * a[k - j] for j in range(k + 1) if j < len(a) and k - j < len(a)), Q(0)
    )


def by_matrix(u, w, R):
    n = len(u)
    mat = zeros(n)
    for i in range(n):
        j = (i + 1) % n
        mat[i, i] -= u[i]
        mat[i, j] += u[i]
        mat[j, i] += w[i]
        mat[j, j] -= w[i]
    cp = [Q(t) for t in mat.charpoly().all_coeffs()[::-1]] + [Q(0)] * R
    D = prod(u) - prod(w)
    c = Q(prod(u) + prod(w), D)
    f = [cp[j] * (-D / cp[1]) ** j / D for j in range(R + 1)]
    num = [-(i + 1) * f[i + 1] for i in range(R)]
    h = [Q(1)] + [2 * c * f[i] + square(f, i) for i in range(1, R)]
    # h times (W')^2 = F'(-z)^2
    b = [Q(1)]
    for i in range(1, R):
        b.append(
            (square(num, i) - sum(h[j] * square(b, i - j) for j in range(i + 1))) / 2
        )
    return [Q(0)] + [v * factorial(i) for i, v in enumerate(b)]


def standardized_squared(a, j):
    assert a[j] > 0
    return a[j] ** 2 / a[2] ** j


def check():
    rng = Random(101)
    count = 0
    for n in range(1, 10):
        for _ in range(15):
            u = [rng.randint(2, 20) for i in range(n)]
            w = [rng.randint(1, 12) for i in range(n)]
            if prod(w) == prod(u):
                u[0] += 1
            if prod(u) < prod(w):
                u, w = w, u
            assert renewal(u, w, 10) == by_matrix(u, w, 10)
            count += 1
    print(count, "matrix versus one-step series through order 10")

    comparisons = 0
    for n in range(2, 7):
        L = lcm(*range(1, n + 1))
        for z in [Q(21, 20), Q(3, 2), Q(2)]:
            homogeneous = []
            for m in range(1, n + 1):
                one = renewal([z ** (L // m)], [1], 10)
                homogeneous.append(
                    [Q(0)] + [one[j] / m ** (j - 1) for j in range(1, 11)]
                )
            for trial in range(8):
                w = [rng.randint(1, 13) for _ in range(n)]
                u = w[:]
                if trial:
                    rng.shuffle(u)
                u = [x * z ** (L // n) for x in u]
                assert prod(u) / prod(w) == z**L
                a = by_matrix(u, w, 10)
                for j in range(3, 11):
                    assert standardized_squared(a, j) >= min(
                        standardized_squared(b, j) for b in homogeneous
                    )
                    comparisons += 1
    print(comparisons, "exact finite comparisons with homogeneous envelopes")


if __name__ == "__main__":
    check()
