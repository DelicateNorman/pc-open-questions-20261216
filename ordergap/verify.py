"""Exact two-block certificate checker; no third-party packages."""

from fractions import Fraction as F
import json
import sys


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def pair(value):
    require(type(value) is list and len(value) == 2, "rational pair")
    p, q = value
    require(type(p) is type(q) is int and q > 0, "rational integers")
    return F(p, q)


def u(m, r):
    return (m * r * r + 6 + 4 * r) / (m + 2)


def residual(m, n, r):
    a = u(m, r)
    return n * (a - r * r) - 2 * a * (3 * a + 2 * r - 1)


def isolate(m, n, bits=144):
    left, right = F(0), F(3)
    require(residual(m, n, left) > 0 and residual(m, n, right) < 0, "branch")
    for _ in range(bits):
        r = (left + right) / 2
        if residual(m, n, r) > 0:
            left = r
        else:
            right = r
    return left, right


def verify(case):
    require(type(case) is dict and set(case) == {"m", "n", "r", "scaled_gap"}, "schema")
    m, n = case["m"], case["n"]
    require(type(m) is type(n) is int and min(m, n) > 0, "block sizes")

    def interval(name):
        data = case[name]
        require(type(data) is list and len(data) == 2, "interval")
        left, right = map(pair, data)
        require(left < right, "interval order")
        return left, right

    left, right = interval("r")
    g0, g1 = interval("scaled_gap")
    require(0 < left < right < 3, "branch")
    require(residual(m, n, left) >= 0 and residual(m, n, right) <= 0, "no root bracket")
    # Divide beta, L by the same positive b. Use the original Q definition.
    a0, a1 = u(m, left), u(m, right)
    beta0 = n * left - (m + 2) * a1
    beta1 = n * right - (m + 2) * a0
    L0 = n * (n + 2 - m * right) - m * beta1
    L1 = n * (n + 2 - m * left) - m * beta0
    require(beta0 > 0 and L0 > 0, "ordering or trace")
    Q0 = beta0**2 / (a1 * L1)
    Q1 = beta1**2 / (a0 * L0)
    lower = (m + n) * (1 - Q1)
    upper = (m + n) * (1 - Q0)
    require(0 < g0 <= lower <= upper <= g1 < m + n, "scaled gap not certified")
    return lower, upper


def no_duplicates(pairs):
    require(len(pairs) == len(dict(pairs)), "duplicate key")
    return dict(pairs)


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as f:
        data = json.load(f, object_pairs_hook=no_duplicates)
    require(type(data) is list and data, "expected nonempty list")
    for item in data:
        lo, hi = verify(item)
        print(item["m"], item["n"], "certified", item["scaled_gap"])
