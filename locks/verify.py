"""Exact certificate of an attracting three-group non-real equilibrium."""

from fractions import Fraction as F
from math import gcd
import json
from pathlib import Path
import sys


def unique(pairs):
    r = dict(pairs)
    if len(r) != len(pairs):
        raise ValueError("duplicate key")
    return r


def pos(x):
    return type(x) == int and 0 < x <= 10**30


def fraction(v):
    if type(v) != list or len(v) != 2 or not all(map(pos, v)) or gcd(*v) != 1:
        raise ValueError("positive reduced fraction")
    return F(*v)


def verify(raw):
    r = json.loads(raw, object_pairs_hook=unique)
    if type(r) != dict or set(r) != {"n", "groups", "p", "q"}:
        raise ValueError("schema")
    v = r["groups"]
    if (
        type(v) != list
        or len(v) != 3
        or not all(map(pos, v))
        or not pos(r["n"])
        or sum(v) != r["n"]
    ):
        raise ValueError("populations")
    a, b, c = map(F, v)
    P, Q = fraction(r["p"]), fraction(r["q"])
    e = P * Q - 1
    if e <= 0:
        raise ValueError("outer cosine")
    H = (P + Q) / e
    U = (e * a / b) ** 2 / (1 + P * P)
    V = (e * c / b) ** 2 / (1 + Q * Q)
    G = (1 - U - V) ** 2 - 4 * U * V
    if U + V >= 1 or G <= 0:
        raise ValueError("no finite heights")
    L = U / a + 1 / b + V / c
    I = (P + H) / a + (P + Q) / b + (Q + H) / c
    C = (a + b + c) / (a * b * c)
    Y = C * (H + U * Q + V * P) / L
    margin = Y * (I - Y) - C * (1 + P * Q + H * (P + Q))
    if margin <= 0:
        raise ValueError("no strict attraction")
    return int(a + b + c), G, margin


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: verify.py witness.json")
    try:
        n, G, J = verify(Path(sys.argv[1]).read_bytes())
    except (ValueError, RecursionError, OSError) as err:
        sys.exit(f"rejected: {err}")
    print("attracting example N =", n, "G =", G, "margin =", J)
