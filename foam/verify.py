"""Check a rational bracket for z_n = n^(2/3) c_n; no floating arithmetic."""

import json
from math import gcd
from pathlib import Path
import sys
from transfer import counts


def sign(n, coeff, v):
    p, q = v
    s = 0
    u = 1
    for f in range(len(coeff) - 1, -1, -1):
        s = p * s + (1 if f >= n else -1) * coeff[f] * u
        u *= q
    return (s > 0) - (s < 0)


def unique(pairs):
    d = dict(pairs)
    if len(d) != len(pairs):
        raise ValueError("duplicate key")
    return d


def check(payload):
    r = json.loads(payload, object_pairs_hook=unique)
    if type(r) != dict or set(r) != {"n", "lo", "hi"}:
        raise ValueError("schema")
    n = r["n"]
    if type(n) != int or not (2 <= n <= 100 and n % 2 == 0):
        raise ValueError("even integer size 2..100 required")
    a, b = r["lo"], r["hi"]
    for x in (a, b):
        if (
            type(x) != list
            or len(x) != 2
            or any(type(y) != int or not 0 < y < 10**80 for y in x)
            or gcd(*x) != 1
        ):
            raise ValueError("positive reduced fraction required")
    if a[0] * b[1] >= a[1] * b[0]:
        raise ValueError("order")
    v = counts(n)
    if sign(n, v, a) != -1 or sign(n, v, b) != 1:
        raise ValueError("not a strict bracket for the fugacity")
    return n, a, b


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python3 -B verify.py example.json")
    try:
        n, a, b = check(Path(sys.argv[1]).read_bytes())
    except (ValueError, OSError, RecursionError) as exc:
        sys.exit(f"rejected: {exc}")
    print(f"n={n}: {a[0]}/{a[1]} < z_n < {b[0]}/{b[1]}")
