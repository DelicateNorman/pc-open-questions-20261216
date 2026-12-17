"""Check a conditional rational lower bound. See certificate.md."""

import json
import re
import sys
from fractions import Fraction as Q
from math import ceil


def require(ok):
    if not ok:
        raise ValueError("invalid certificate")


def parse(x):
    require(type(x) is str and re.fullmatch(r"(0|[1-9]\d*)(/[1-9]\d*)?", x, re.ASCII))
    return Q(x)


def vector(a, n):
    require(type(a) is list and len(a) == n)
    return list(map(parse, a))


def exp_upper(z):
    require(0 < z <= 1)
    t = s = Q(1)
    for i in range(1, 17):
        t *= z / i
        s += t
    return s + t


def verify(d):
    require(
        type(d) is dict
        and d.keys() == {"weight", "error", "slabs", "energy", "test", "claim"}
    )
    k0, k1 = vector(d["energy"], 2)
    v, m, q, p = vector(d["test"], 4)
    w, b, c = map(parse, [d["weight"], d["error"], d["claim"]])
    require(0 < w and 0 < v and k0 <= k1 and type(d["slabs"]) is list and d["slabs"])
    unit = 10**40
    time = Q(0)
    for row in d["slabs"]:
        h, M, R = vector(row, 3)
        require(w * w >= 2 * M)
        b = Q(ceil(unit * (b + R) * exp_upper(w * h)), unit)
        time += h
    a = max(0, p - b * max(q, k1 * m / w)) / v
    require(2 * k0 * k0 + a * a >= c * c)
    return time, b, c


def unique(pairs):
    d = dict(pairs)
    require(len(d) == len(pairs))
    return d


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf8") as f:
        time, b, c = verify(json.load(f, object_pairs_hook=unique))
    print("Conditional on analytic bounds: time", time, "error <=", b, "J >=", c)
