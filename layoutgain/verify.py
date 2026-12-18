"""Verify a positive asymptotic relative-gain bound from a pair of tile profiles."""

from fractions import Fraction
from math import comb
import json
import sys


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def frac(q):
    need(
        type(q) is list and len(q) == 2 and all(type(t) is int for t in q) and q[1] > 0,
        "rational",
    )
    return Fraction(*q)


def unpack(runs):
    need(type(runs) is list and len(runs) > 0, "run list")
    out = []
    for row in runs:
        need(type(row) is list and len(row) == 2, "run format")
        s, n = row
        need(
            type(s) is type(n) is int and abs(s) <= 1 and 1 <= n <= 20000 - len(out),
            "run data",
        )
        out.extend([s] * n)
    need(len(out) >= 5 and out[:2] == out[-2:] == [0, 0], "end margin")
    need(sum(out) == 0, "area")
    return out


def crossing(s):
    # The displacement s[i] is the last column in the left tile at row i.
    e = {("across", i, j) for i, j in enumerate(s)}
    for i, (a, b) in enumerate(zip(s, s[1:])):
        for col in range(min(a, b) + 1, max(a, b) + 1):
            e.add(("along", i, col))
    return e


def certify(case):
    need(
        type(case) is dict and set(case) == {"delta", "gain", "first", "second"},
        "schema",
    )
    delta, goal = frac(case["delta"]), frac(case["gain"])
    need(0 < delta <= 1 and 0 < goal <= delta, "range")
    x, y = unpack(case["first"]), unpack(case["second"])
    k = len(x)
    need(len(y) == k, "side lengths")
    a, b = crossing(x), crossing(y)
    need(len(a) == len(b), "unequal cut lengths")
    d = len(a ^ b)
    need(d > 0 and d % 2 == 0, "no difference")
    emean = Fraction(d * comb(d, d // 2), 1 << d)
    bound = 1 - (len(a) - delta * emean / 2) / k
    need(bound >= goal, "gain not certified")
    return k, d, bound


def unique(items):
    need(len(items) == len(dict(items)), "duplicate key")
    return dict(items)


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf8") as f:
        data = json.load(f, object_pairs_hook=unique)
    need(type(data) is list and data, "cases")
    for case in data:
        k, d, g = certify(case)
        print(
            "delta",
            case["delta"],
            "side",
            k,
            "different edges",
            d,
            "verified",
            case["gain"],
            "bound (rounded)",
            float(g),
        )
