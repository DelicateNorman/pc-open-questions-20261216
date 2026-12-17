"""Verify a proposed strict product-prefix violation over Gaussian integers."""

from itertools import product
from math import comb
from pathlib import Path
import json
import sys
import sympy as s


def unique(items):
    if len(dict(items)) != len(items):
        raise ValueError("duplicate")
    return dict(items)


def channel(d, n, p, v):
    # Apply the channel site by site in lexicographic order.
    a = v * v.H / (v.H * v)[0]
    words = list(product(range(d), repeat=n))
    for h in range(n):
        jump = d ** (n - 1 - h)

        def at(i, j):
            i, j = int(i), int(j)
            z = (1 - p) * a[i, j]
            if words[i][h] == words[j][h]:
                offsets = [(r - words[i][h]) * jump for r in range(d)]
                z += p / d * sum(a[i + t, j + t] for t in offsets)
            return s.expand_complex(z)

        a = s.Matrix(len(words), len(words), at)
    return a


def prefix(d, n, p, k):
    low, high = p / d, 1 - p + p / d
    value = 0
    for h in range(n + 1) if p <= 1 else reversed(range(n + 1)):
        take = min(k, comb(n, h) * (d - 1) ** h)
        value += take * low**h * high ** (n - h)
        k -= take
        if not k:
            break
    return value


def gap(raw):
    r = json.loads(raw, object_pairs_hook=unique)
    if type(r) is not dict or set(r) != {"d", "n", "p", "state", "span"}:
        raise ValueError("schema")
    d, n = r["d"], r["n"]
    if (
        type(d) is not int
        or type(n) is not int
        or not 2 <= d <= 64
        or not 1 <= n <= 6
        or d**n > 64
    ):
        raise ValueError("size")

    def pair(z):
        if (
            type(z) is not list
            or len(z) != 2
            or any(type(t) is not int or abs(t) > 10**80 for t in z)
        ):
            raise ValueError("pair")
        return z

    num, den = pair(r["p"])
    if den <= 0 or not 0 <= num * (d * d - 1) <= den * d * d:
        raise ValueError("p")
    p = s.Rational(num, den)

    def vector(v):
        if type(v) is not list or len(v) != d**n:
            raise ValueError("shape")
        return s.Matrix([a + s.I * b for a, b in map(pair, v)])

    v = vector(r["state"])
    W = r["span"]
    if v.is_zero_matrix or type(W) is not list or not 1 <= len(W) < d**n:
        raise ValueError("state or rank")
    B = s.Matrix.hstack(*map(vector, W))
    G = (B.H * B).applyfunc(s.expand)
    if G.det() == 0:
        raise ValueError("dependent")
    E = (B * G.inv() * B.H).applyfunc(s.expand)
    o = channel(d, n, p, v)
    return s.simplify(s.trace(E * o) - prefix(d, n, p, len(W)))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: counterexample.py proposed.json")
    try:
        value = gap(Path(sys.argv[1]).read_bytes())
        if not value > 0:
            raise ValueError(f"gap {value} is not positive")
    except (OSError, ValueError, RecursionError) as error:
        sys.exit(f"rejected: {error}")
    print("certified violation; gap at least", value)
