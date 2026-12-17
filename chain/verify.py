"""Rigorous energy-density enclosure from a repeated state and a sliding window."""

import json
from fractions import Fraction as Q
from math import lcm
from pathlib import Path
import sys


def unique(items):
    z = dict(items)
    if len(z) != len(items):
        raise ValueError("duplicate key")
    return z


def check(raw):
    z = json.loads(raw, object_pairs_hook=unique)
    if type(z) is not dict or set(z) != {"size", "block", "majorant", "left", "right"}:
        raise ValueError("schema")
    b = z["size"]
    if type(b) is not int or not 2 <= b <= 13:
        raise ValueError("size")
    N = 1 << b

    def data(k, n):
        a = z[k]
        if (
            type(a) is not list
            or len(a) != n
            or any(type(x) is not int or abs(x) > 10**60 for x in a)
        ):
            raise ValueError(k)
        return a

    def endpoint(k):
        x, y = data(k, 2)
        if y <= 0:
            raise ValueError("denominator")
        return Q(x, y)

    lo, hi = endpoint("left"), endpoint("right")
    v = data("block", N)
    u = [0] + data("majorant", N - 1)
    norm = sum(x * x for x in v)
    if norm == 0 or min(u[1:]) <= 0 or lo >= hi:
        raise ValueError("range")
    scale = 2 ** (b - 1)
    den = scale * lcm(*range(1, b))
    bulk = 0
    p = [0] * b
    x = [0] * b
    top = Q(0)
    for s in range(N):
        row = 0
        for i in range(b):
            t = s ^ (1 << i)
            x[i] += v[s] * v[t]
            if not (s >> i) & 1:
                continue
            p[i] += v[s] ** 2
            for j in range(b):
                if j == i:
                    continue
                d = abs(j - i)
                w = s ^ (1 << j)
                bulk += v[s] * v[w] * (scale >> d)
                row += u[w] * (den // ((1 << d) * (b - d)))
        if s:
            top = max(top, Q(row, den * u[s]))
    tail = sum(
        (1 << (b - 1 + i - j)) * (p[i] * x[j] + x[i] * p[j])
        for i in range(b)
        for j in range(b)
    )
    trial = (Q(bulk, scale * norm) + Q(tail, scale * (N - 1) * norm**2)) / b
    if trial <= lo:
        raise ValueError("lower")
    if hi <= top or (hi - top) ** 2 <= Q(2, scale**2):
        raise ValueError("upper")
    return lo, hi, trial, top


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: verify.py energy.json")
    try:
        lo, hi, trial, top = check(Path(sys.argv[1]).read_bytes())
    except (ValueError, RecursionError, OSError) as e:
        sys.exit(f"rejected: {e}")
    print(lo, "< E <", hi, "width", hi - lo)
    print("trial", trial)
    print("window maximum ratio", top)
