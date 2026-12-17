"""Exact lower witnesses for a dimension-free pentagon constant, in chord order."""
import argparse
from fractions import Fraction as F
import json
from pathlib import Path
import re


def number(s):
    if (type(s) is not str or len(s) > 100 or
            not re.fullmatch(r"-?[0-9]+(?:\.[0-9]+|/[1-9][0-9]*)?", s)):
        raise ValueError("expected a rational string")
    return F(s)


def sized(v, k):
    if type(v) is not list or len(v) != k:
        raise ValueError("incorrect size")
    return v


def matrix(v, m, n):
    return [[number(x) for x in sized(row, n)] for row in sized(v, m)]


def T(a):
    return [list(z) for z in zip(*a)]


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def form(a, x):
    return mul([x], mul(a, T([x])))[0][0]


def psd(a):
    if T(a) != a:
        raise ValueError("not symmetric")
    rank = 0
    while a:
        h, *u = a[0]
        if h < 0 or (not h and any(u)):
            raise ValueError("not positive semidefinite")
        if h:
            a = [[v-x*y/h for v, y in zip(row[1:], u)]
                 for row, x in zip(a[1:], u)]
            rank += 1
        else:
            a = [row[1:] for row in a[1:]]
    return rank


def invert(d):
    n = len(d)
    if psd(d) != n:
        raise ValueError("singular frame metric")
    a = [row+[F(i == j) for j in range(n)] for i, row in enumerate(d)]
    for i in range(n):
        pivot = a[i][i]
        a[i] = [x/pivot for x in a[i]]
        for j in range(n):
            if j != i:
                a[j] = [x-a[j][i]*y for x, y in zip(a[j], a[i])]
    return [row[n:] for row in a]


def verify(obj):
    keys = {"metrics", "edges", "test", "score_squared", "claim"}
    if type(obj) is not dict or set(obj) != keys:
        raise ValueError("wrong fields")
    data = sized(obj["metrics"], 5)
    if any(type(d) is not list or not 1 <= len(d) <= 8 for d in data):
        raise ValueError("rank must be between 1 and 8")
    sizes = list(map(len, data))
    offsets = [sum(sizes[:i]) for i in range(5)]
    n = sum(sizes)
    D = [matrix(d, m, m) for d, m in zip(data, sizes)]
    R = [invert(d) for d in D]
    b = [number(x) for x in sized(obj["score_squared"], 5)]
    x = [number(z) for z in sized(obj["test"], n)]
    c = number(obj["claim"])
    if not any(x) or min(b) < 0 or max(b) > F(1, 4) or c <= 0:
        raise ValueError("invalid test, score or claim")

    G = [[F(0)]*n for _ in range(n)]
    mass = F(0)
    for i, raw in enumerate(sized(obj["edges"], 5)):
        j = (i+1) % 5
        a, d = offsets[i], offsets[j]
        m = sizes[i]
        X = matrix(raw, m, sizes[j])
        mass += form(D[i], x[a:a+m])
        for k in range(m):
            G[a+k][a:a+m] = D[i][k]
            for h in range(sizes[j]):
                G[a+k][d+h] = G[d+h][a+k] = X[k][h]
        H = mul(X, mul(R[j], T(X)))
        J = mul(H, mul(R[i], H))
        psd([[b[i]*D[i][k][l]-H[k][l]+J[k][l]
              for l in range(m)] for k in range(m)])
    dimension = psd(G)
    excess = form(G, x)/mass - 2
    bound = max(b[i]*b[(i+2)%5] for i in range(5))
    if excess <= 0 or not bound or excess**2 <= c*c*bound:
        raise ValueError("strict ratio not certified")
    return dimension, excess, bound, c


def unique(items):
    if len(dict(items)) != len(items):
        raise ValueError("duplicate key")
    return dict(items)


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("file", type=Path, nargs="?",
                     default=Path(__file__).with_name("witness.json"))
    args = cli.parse_args()
    try:
        case = json.loads(args.file.read_text(), object_pairs_hook=unique)
        n, excess, bound, c = verify(case)
    except (OSError, ValueError, ZeroDivisionError) as err:
        cli.error(str(err))
    print("dimension", n, "excess at least", excess, "M squared at most", bound)
    print("ratio strictly above", c)
