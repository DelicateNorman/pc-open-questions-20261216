"""Simultaneous integer tables. Display approximations are not certificates."""

from fractions import Fraction
from math import factorial
from transfer import interpolate, samples
from verify import sign


def bracket(n, coeff):
    scale = 10**15
    lo, hi = 0, scale
    while sign(n, coeff, (hi, scale)) <= 0:
        hi *= 2
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if sign(n, coeff, (mid, scale)) > 0:
            hi = mid
        else:
            lo = mid
    if not sign(n, coeff, (lo, scale)):
        lo -= 1
    return Fraction(lo, scale), Fraction(hi, scale)


if __name__ == "__main__":
    sizes = [2, 4, 8, 16, 24, 32, 48, 64, 80]
    tab = list(samples(max(sizes), 3 * max(sizes) // 2 + 1))
    for n in sizes:
        m = 3 * n // 2
        coef = interpolate([0] + [w[n] for w in tab[:m]])
        assert min(coef) == 0 and sum(coef) == factorial(3 * n) // factorial(m)
        assert coef[-1] == factorial(n) * 12 ** (n // 2) // factorial(n // 2)
        assert sum(c * (m + 1) ** j for j, c in enumerate(coef)) == tab[m][n]
        a, b = bracket(n, coef)
        print(n, a, b, "scaled approx", round(float(a) / n ** (2 / 3), 8))
