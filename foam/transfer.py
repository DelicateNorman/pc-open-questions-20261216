"""Exact integer GOE evaluations of the twisted-triangle partition polynomials."""

from math import comb, factorial
from functools import lru_cache


def samples(n, d):
    """Yield rows E[Tr(G^3)^p], 0<=p<=n, for dimensions 1,...,d."""

    def blank():
        return [[0] * (n + 1) for _ in range(n + 1)]

    gauss = [1, 0]
    for j in range(2, 3 * n + 1):
        gauss.append(2 * (j - 1) * gauss[j - 2])
    choose = [[comb(i, h) for h in range(i + 1)] for i in range(n + 1)]
    f = blank()
    f[0][0] = 1
    for j in range(1, d + 1):
        # Multiply by exp(t a^3). Row p is scaled by p!.
        g = blank()
        for p in range(n + 1):
            v = [0] * (3 * p + 1)
            for q in range(p + 1):
                for h in range(q % 2, q + 1, 2):
                    v[h + 3 * (p - q)] += f[q][h] * choose[p][q]
            # Integrate against a^k for every needed k.
            for k in range(p % 2, n - p + 1, 2):
                g[p][k] = sum(v[h] * gauss[h + k] for h in range(p % 2, 3 * p + 1, 2))
        yield [row[0] for row in g]
        # Bond j with chi-square j multiplies 3t(a+x).
        f = blank()
        bond = 1
        for ell in range(n + 1):
            for h in range(ell + 1):
                w = bond * choose[ell][h]
                for p in range((ell - h) % 2, n - ell + 1, 2):
                    f[p + ell][h] += w * choose[p + ell][ell] * g[p][ell - h]
            bond *= 3 * (j + 2 * ell)


def interpolate(v):
    """Integer monomial coefficients via the falling-factorial basis."""
    ans = [0] * len(v)
    basis = [1]
    for k in range(len(v)):
        scale, rem = divmod(v[0], factorial(k))
        if rem:
            raise ArithmeticError("nonintegral Newton coefficient")
        for i, c in enumerate(basis):
            ans[i] += c * scale
        basis = [a - k * b for a, b in zip([0] + basis, basis + [0])]
        v = [b - a for a, b in zip(v, v[1:])]
    return tuple(ans)


@lru_cache(maxsize=4)
def counts(n):
    if type(n) is not int or n < 2 or n % 2:
        raise ValueError("positive even size required")
    degree = 3 * n // 2
    v = [0] + [row[n] for row in samples(n, degree)]
    out = interpolate(v)
    if min(out) < 0 or out[0] or sum(out) != factorial(3 * n) // factorial(degree):
        raise ArithmeticError("failed count or mass")
    return out
