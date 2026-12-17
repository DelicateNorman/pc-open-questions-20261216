"""Verify a width 10^(-digits) bracket for the two-copy qubit game."""

from fractions import Fraction as Q
import json
from pathlib import Path
import sys


def unique(pairs):
    d = dict(pairs)
    if len(d) != len(pairs):
        raise ValueError("duplicate")
    return d


def det(m):
    a, b, c = m[0]
    _, d, e = m[1]
    f = m[2][2]
    return a * d * f + 2 * b * c * e - a * e * e - d * c * c - f * b * b


def block(q, x, y2):
    # Compression by e00, e01+e10, e11. Not orthonormal.
    p = 1 - q
    return [
        [q * q, 2 * q * x, x * x - y2],
        [2 * q * x, 2 * (q * p + x * x + y2), 2 * p * x],
        [x * x - y2, 2 * p * x, p * p],
    ]


def check(raw):
    v = json.loads(raw, object_pairs_hook=unique)
    if type(v) is not dict or set(v) != {
        "places",
        "a",
        "b",
        "x",
        "t",
        "digits",
        "floor",
    }:
        raise ValueError("schema")
    if any(type(j) is not int or abs(j) > 10**180 for j in v.values()):
        raise ValueError("integer data required")
    if not 1 <= v["digits"] <= 150 or not 1 <= v["places"] <= 150:
        raise ValueError("precision")
    a, b, x, t = [Q(v[k], 10 ** v["places"]) for k in ["a", "b", "x", "t"]]
    lo = Q(v["floor"], 10 ** v["digits"])
    hi = lo + Q(1, 10 ** v["digits"])

    if not 0 < lo < hi < 1 or not a > 0 or not t > 0:
        raise ValueError("range")
    q = Q(19, 20)
    p = 1 - q
    norm = 1 + a * a + 2 * b * b
    if not 0 <= 2 * (a + b * b) <= norm:
        raise ValueError("effect")

    def f(z, c):
        return (
            (a * z) ** 2
            + (1 - z) ** 2
            + (4 * b * b + 2 * a) * z * (1 - z)
            + 4 * b * (1 - z - z * a) * c
            - 4 * a * c * c
        ) / norm

    if f(Q(1, 2), Q(9, 20)) < Q(1, 2):
        raise ValueError("null power")
    for z in (q, Q(1)):
        if f(z, b * (1 - z - z * a) / (2 * a)) >= hi:
            raise ValueError("upper")
    # Null determinant and q(1-q) both equal 19/400.
    y2 = p * q * (1 - t) - x * x
    if y2 < 0:
        raise ValueError("prior")
    A = block(Q(1, 2), Q(9, 20), Q(0))
    B = block(q, x, y2)
    L = [[t * a0 - b0 for a0, b0 in zip(row, col)] for row, col in zip(A, B)]
    if L[0][0] >= 0 or L[0][0] * L[1][1] <= L[0][1] ** 2:
        raise ValueError("negative subspace")
    u = t / 2 - lo
    M = [
        [(u * [1, 2, 1][i] if i == j else 0) - L[i][j] for j in range(3)]
        for i in range(3)
    ]
    if u <= 0 or det(M) <= 0:
        raise ValueError("lower")
    return lo, hi


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: verify.py witness.json")
    try:
        lo, hi = check(Path(sys.argv[1]).read_bytes())
    except (ValueError, RecursionError, OSError) as error:
        sys.exit(f"rejected: {error}")
    print(lo, "< beta_2 <", hi, "width", hi - lo)
