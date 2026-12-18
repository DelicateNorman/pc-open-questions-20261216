"""Certify an upper bound on the mean square of the limiting quadrupole."""

import json
import sys
from fractions import Fraction as Q
from collections import defaultdict

from polys import basis, groups, column, orbit, cross, inner


def require(ok):
    if not ok:
        raise ValueError("invalid witness or claimed threshold")


def fields(d):
    require(type(d) is dict and set(d) == {"b", "scale", "phase", "orbit_coeffs"})
    b, s, a, c = (d[k] for k in ("b", "scale", "phase", "orbit_coeffs"))
    require(type(b) is int and 0 <= b <= 10 and type(s) is int and s > 0)
    require(type(a) is int and type(c) is list and all(type(x) is int for x in c))
    require(len(c) == len(list(basis(2, b))))
    return b, s, a, c


def check(d, threshold):
    b, s, a, c = fields(d)
    target = groups({v: 1 for v in orbit((2, 0, 0, 0, 0, 0))})
    poly = defaultdict(int)
    for factor, v in zip(c, basis(2, b), strict=True):
        for u, r in column(v).items():
            poly[u] += factor * r
    poly = {u: r for u, r in poly.items() if r}
    g = groups(poly)
    base = inner(target, target) - 2 * Q(a, s)
    if g:
        base += (
            Q(inner(g, g), s * s)
            - Q(2 * inner(g, target), s)
            + Q(2 * a * cross(poly), s * s)
        )
    phase_sq = Q(a * a, s * s)
    log_upper = -sum(Q(1, i * 4**i) for i in range(1, 19))
    upper = base + phase_sq * (Q(15, 2) + 18 * log_upper)
    require(0 <= upper < threshold)
    return base, phase_sq, upper


def unique(pairs):
    data = dict(pairs)
    require(len(data) == len(pairs))
    return data


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf8") as f:
        data = json.load(f, object_pairs_hook=unique)
    bound = Q(sys.argv[2])
    base, phase, upper = check(data, bound)
    print("base", base, "phase squared", phase)
    print("mean-square <=", upper, "<", bound)
