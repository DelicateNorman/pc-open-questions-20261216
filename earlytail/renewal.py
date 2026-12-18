"""Exact passage moments from a one-level renewal equation."""

from fractions import Fraction as Q
from math import factorial


def renewal(u, w, R):
    u, w = list(map(Q, u)), list(map(Q, w))
    n = len(u)
    assert n == len(w)
    a = [[Q(1)] for _ in u]
    # Ordinary Taylor coefficients in the MGF variable z.
    for k in range(1, R + 1):
        scale = Q(1)
        offset = Q(0)
        for i in range(n):
            slope = Q(w[i - 1], u[i])
            rhs = a[i][k - 1] / u[i] + slope * sum(
                a[i - 1][j] * a[i][k - j] for j in range(1, k)
            )
            scale *= slope
            offset = slope * offset + rhs
        assert scale < 1
        last = offset / (1 - scale)
        value = last
        for i in range(n):
            slope = Q(w[i - 1], u[i])
            rhs = a[i][k - 1] / u[i] + slope * sum(
                a[i - 1][j] * a[i][k - j] for j in range(1, k)
            )
            value = slope * value + rhs
            a[i].append(value)
        assert value == last
    cumulants = [Q(0)] * (R + 1)
    for row in a:
        log = [Q(0)]
        for k in range(1, R + 1):
            log.append(
                row[k] - sum((j * log[j] * row[k - j] for j in range(1, k)), Q(0)) / k
            )
            cumulants[k] += factorial(k) * log[k]
    mean = cumulants[1]
    return [v / mean**j for j, v in enumerate(cumulants)]
