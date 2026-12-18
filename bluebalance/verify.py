"""Exact rational checker of the cavity contraction in certificate.md."""

import json
from fractions import Fraction as F
from pathlib import Path
from math import factorial
import sys

T = F(12, 7)
BOUND = F(999, 1000)
TARGET = 618


def require(p, why):
    if not p:
        raise ValueError(why)


def expup(x):
    require(0 <= x <= 3, "exponential domain")
    return sum(x**j / factorial(j) for j in range(21)) + 2 * x**21 / factorial(21)


def cf(a, r, lo, hi, depth, upper):
    # hi = 0 denotes an unbounded interval of degrees.
    v = F(1) if depth % 2 else a
    for j in range(depth, 0, -1):
        d = lo if (j % 2 == 1) == upper else hi
        coeff = 1 if d == 0 else F(max(0, d - j - 1), d)
        v = (a if j % 2 else F(1)) + r * j * coeff / v
    return 1 / v


def row(box, depth):
    i, j, lo, hi = box
    r, s = F(i, 1000), F(j, 1000)
    upper = cf(F(1, 2), r, lo, hi, depth, True)
    lower = cf(F(5, 2), r, lo, hi, depth - 1, False)
    M = 1 / T + 3 * (upper - lower) / (2 * T**2)
    require(M >= 1 / T, "bad resolvent")
    q = min(F(1), T - 1 / M)
    z = F(1, hi) if hi else F(0)
    E = expup(s)
    A = s * E / (1 + 2 * r * z / 3)
    rest = E * ((E - 1 / E) / 2 - s) * (1 - z) * (1 - 2 * z)
    return q * A + T * rest


def elementary():
    # x <= .54 by the total mass; D=2 by a separate cosh bound.
    require((expup(F(108, 100)) - 1) / 2 < BOUND, "small x")
    y = 8 * F(TARGET, 1000)  # (4 beta)^2 for degree two at the endpoint
    require(
        (
            sum(y**j / factorial(2 * j) for j in range(13))
            + 2 * y**13 / factorial(26)
            - 1
        )
        / 4
        < BOUND,
        "two",
    )


def certify(data, quiet=False):
    require(type(data) is dict and set(data) == {"depth", "leaves"}, "schema")
    depth = data["depth"]
    require(type(depth) is int and depth in range(2, 82, 2), "even depth")
    leaves = data["leaves"]
    require(type(leaves) is list and 1 <= len(leaves) <= 5000, "list")
    coverage = {i: [] for i in range(540, TARGET)}
    top = F(0)
    worst = None
    elementary()
    for box in leaves:
        require(
            type(box) is list and len(box) == 4 and all(type(x) is int for x in box),
            "box",
        )
        i, j, lo, hi = box
        require(
            540 <= i < j <= TARGET
            and 3 <= lo <= 10**7
            and (hi == 0 or lo <= hi <= 10**7),
            "range",
        )
        for pos in range(i, j):
            coverage[pos].append((lo, hi))
        bound = row(box, depth)
        require(bound < BOUND, "upper bound")
        if bound > top:
            top, worst = bound, box
    for intervals in coverage.values():
        want = 3
        for lo, hi in sorted(intervals):
            require(lo == want, "gap or overlap")
            want = hi + 1 if hi else None
        require(want is None, "missing tail")
    if not quiet:
        print(
            "verified",
            len(leaves),
            "boxes; max upper below",
            int(top * 10**10) + 1,
            "/10^10 at",
            worst,
        )
    return top


def only(pairs):
    require(len(dict(pairs)) == len(pairs), "duplicate key")
    return dict(pairs)


if __name__ == "__main__":
    with Path(sys.argv[1]).open(encoding="utf-8") as f:
        certify(json.load(f, object_pairs_hook=only))
