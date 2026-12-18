"""Independent four-vortex certificate reconstruction; no imports from the verifier."""

import json
from functools import cache
from itertools import product
from math import factorial
from fractions import Fraction as Q
from pathlib import Path
from sympy.polys.rings import ring
from sympy.polys.domains import ZZ

R, x, y, z, u, v, w = ring("x,y,z,u,v,w", ZZ)
X = (x, y, z)
Y = (u, v, w)


def build(d):
    b = d["b"]
    indices = set()
    for i, j, k, lbar in product(
        range(b + 3), range(b + 3), range(b + 1), range(b + 1)
    ):
        pairs = sorted([(i, k), (j, lbar), (b + 2 - i - j, b - k - lbar)])
        if all(min(f, g) >= 0 and (f + g) % 2 == 0 for f, g in pairs):
            indices.add(tuple(a for a, _ in pairs) + tuple(c for _, c in pairs))
    lookup = dict(zip(sorted(indices), d["orbit_coeffs"], strict=True))
    p = R.zero
    for key, coef in lookup.items():
        pairs = list(zip(key[:3], key[3:]))
        for ijk in set(
            (pairs[i], pairs[j], pairs[3 - i - j])
            for i in range(3)
            for j in range(3)
            if i != j
        ):
            term = R.one
            for a, (n, m) in enumerate(ijk):
                term *= X[a] ** n * Y[a] ** m
            p += coef * term
    edges = [(i, j, t) for i in range(3) for j in range(i + 1, 3) for t in [-1, 1]]
    B = R.one
    for i, j, t in edges:
        B *= (X[i] + t * X[j]) * (Y[i] + t * Y[j])
    derivative = R.zero
    for i, j, t in edges:
        for r, s, sgn in [(X, Y, 1), (Y, X, -1)]:
            q, rem = B.div(s[i] + t * s[j])
            assert not rem
            derivative += sgn * q * (p.diff(r[i]) + t * p.diff(r[j]))
    f = (x * x + y * y + z * z) * (x * u + y * v + z * w) ** (b + 5)
    return d["scale"] * f - derivative


@cache
def moment(a, b, d, e):
    # Coefficients in s of the two-coordinate complex Gaussian moment
    # with covariance entries 1+s,1-s (diagonal, off-diagonal).
    if min(a, b, d, e) < 0 or a + b != d + e:
        return ()
    if a + b == 0:
        return (1,)
    i, j = (a - 1, b) if a else (0, b - 1)
    out = [0] * (a + b + 1)
    for factor, p, sign in [
        (d, moment(i, j, d - 1, e), 1 if a else -1),
        (e, moment(i, j, d, e - 1), -1 if a else 1),
    ]:
        for k, c in enumerate(p):
            out[k] += factor * c
            out[k + 1] += sign * factor * c
    return tuple(out)


def tilted(key):
    a, b, c, d, e, f = key
    if c != f:
        return 0
    val = 0
    for factor, i, j in [
        (a * (a - 1), a - 2, b),
        (-2 * a * b, a - 1, b - 1),
        (b * (b - 1), a, b - 2),
    ]:
        val += factor * sum(Q(h, k + 2) for k, h in enumerate(moment(i, j, d, e)))
    return val * Q(factorial(c), 2 ** (1 + d + e))


def verify(d):
    res = build(d)
    a = d["phase"]
    s = d["scale"]
    b = d["b"]
    n, m = b + 7, b + 5
    assert all(sum(k[:3]) == n and sum(k[3:]) == m for k in res)
    norm = 0
    for k, c in res.items():
        for lkey, h in res.items():
            if all(k[i] + lkey[i + 3] == k[i + 3] + lkey[i] for i in range(3)):
                i, j, r = (k[i] + lkey[i + 3] for i in range(3))
                norm += int(c * h) * factorial(i) * factorial(j) * factorial(r)
    quadratic = Q(2 * norm, factorial(n + m + 2))
    linear = Q(6, factorial(n + 1)) * sum(
        int(c) * tilted(key) for key, c in res.items()
    )
    return (quadratic - 2 * a * linear) / (s * s), Q(a * a, s * s)


if __name__ == "__main__":
    base, phase = verify(
        json.loads(Path(__file__).with_name("witness.json").read_text())
    )
    print("base", base, "phase squared", phase)
    upper = -2 * sum(Q(1, j * 7**j) for j in range(1, 23, 2))
    lower = upper - Q(2, 23 * 7**23) * Q(49, 48)
    lo, hi = [base + phase * (Q(15, 2) + 18 * q) for q in (lower, upper)]
    print("trial residual", float(lo), float(hi))
    assert Q(23675, 10**6) < lo < hi < Q(23676, 10**6)
