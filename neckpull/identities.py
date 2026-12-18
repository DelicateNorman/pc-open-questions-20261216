"""Exact differential identities and rational endpoint margins."""

from math import factorial
from sympy import symbols, diff, cancel, simplify, sqrt, atanh, log, Rational as R

s, a, u, p, f, g, m = symbols("s a u p f g m", positive=True)
r = sqrt(a * a + s * s)
b = s / r**2


def ds(z):
    return diff(z, s) + p * diff(z, u) - (b * p + f) * diff(z, p) + p * g * diff(z, f)


def L(z):
    return -ds(ds(z)) - b * ds(z) - g * z


G = 2 * a * s * p / r**4
assert simplify(L(s * p) - a * G - 2 * f) == 0
assert simplify(ds(a * p / r) + a * f / r + r * G) == 0
assert simplify(diff(b, a) * p + G) == 0
B = atanh(m) / m
V = (
    u * atanh(m * u) / m
    - B
    + log((1 - m * m * u * u) / (1 - m * m)) / (2 * m * m)
    + B * (1 - u * u) / 2
) / (B - 1)
assert simplify(diff(V, u) + (B * u - atanh(m * u) / m) / (B - 1)) == 0
z, y, w, j = symbols("z y w j")
e = p**2 / 2 + z * y


def dt(F):
    return (
        diff(F, p) * w
        + diff(F, w) * j
        + diff(F, y) * (-f * p)
        + diff(F, f) * g * p
        + diff(F, z) * s
        + diff(F, s) * (4 * z - 2 * a * a)
    )


assert (
    cancel(
        dt(dt(e))
        - w * w
        - p * j
        - (4 * z - 2 * a * a) * y
        + 2 * s * f * p
        + z * (g * p * p + f * w)
    )
    == 0
)
print(
    "response, source, two force formulas (local variation), potential and midpoint curvature: exact"
)
lo = sum(R(6**k, factorial(k)) for k in range(22))
hi = lo + R(6**22, factorial(22)) / (1 - R(6, 23))
assert 402 < lo < hi < 404
assert (lo - 1 / lo) / 2 > 200
assert R(3, 2) + hi / 8 < 53
assert 12 * 53 * R(1, 40000) < R(1, 50)
assert R(2, 6) * (R(49, 50)) ** 2 - 4 * 53 * R(1, 40000) > R(1, 6) + R(144 * 4, 40000)
assert R(3, 36) + R(1, 6) * R(2, 3) < R(1, 4)
assert 27 * 9 < 64 * 4
print("strict endpoint margins verified")
