"""Exact test of strict exchange-sector violations. Requires SymPy."""

from functools import cache
from itertools import accumulate
import json
from math import factorial, gcd, prod
from pathlib import Path
import sys
from sympy import Rational as Q, eye, zeros


def dom(a, b):
    return all(x >= y for x, y in zip(accumulate(a), accumulate(b)))


def dim(a):
    return factorial(sum(a)) // prod(
        w - j + sum(v > j for v in a[i + 1 :])
        for i, w in enumerate(a)
        for j in range(w)
    )


def remove(a):
    for i, w in enumerate(a):
        if i + 1 == len(a) or a[i + 1] < w:
            yield a[:i] + ((w - 1,) if w > 1 else ()) + a[i + 1 :], i, w


def tableaux(a):
    if not a:
        yield ()
    for p, i, w in remove(a):
        for t in tableaux(p):
            yield t + ((i, w - 1),)


@cache
def generators(a):
    index = {t: j for j, t in enumerate(tableaux(a))}
    if len(index) != dim(a):
        raise ArithmeticError("dimension")
    out = []
    for k in range(sum(a) - 1):
        s = zeros(len(index))
        for t, j in index.items():
            (r, u), (v, w) = t[k : k + 2]
            coeff = Q(1, (w - v) - (u - r))
            s[j, j] = coeff
            swapped = t[:k] + (t[k + 1], t[k]) + t[k + 2 :]
            if swapped in index:
                s[index[swapped], j] = 1 + coeff
        out.append(s.as_immutable())
    return tuple(out)


@cache
def swap(a, i, j):
    s = generators(a)
    if i + 1 == j:
        return s[i]
    return s[j - 1] * swap(a, i, j - 1) * s[j - 1]


def sector(a, edges):
    m = zeros(dim(a))
    unit = eye(dim(a))
    for i, j, w in edges:
        m += w * (unit - swap(a, i, j))
    return m


def compare(m, h):
    # det(xI + M - hI); roots are real even in the seminormal basis.
    coeff = (h * eye(m.rows) - m).charpoly().all_coeffs()
    if any(x < 0 for x in coeff):
        return -1
    return 1 if coeff[-1] > 0 else 0


def unique(pairs):
    d = dict(pairs)
    if len(d) != len(pairs):
        raise ValueError("repeated key")
    return d


def integer(x):
    return type(x) == int and 0 < x <= 10**40


def fraction(a):
    if type(a) != list or len(a) != 2 or not all(map(integer, a)) or gcd(*a) != 1:
        raise ValueError("positive reduced fraction required")
    return Q(*a)


def check(payload, factor=Q(2, 3)):
    v = json.loads(payload, object_pairs_hook=unique)
    if type(v) != dict or set(v) != {"sigma", "tau", "edges", "h"}:
        raise ValueError("schema")
    for a in (v["sigma"], v["tau"]):
        if (
            type(a) != list
            or not 2 <= len(a) <= 14
            or not all(map(integer, a))
            or sum(a) > 14
            or sorted(a, reverse=True) != a
            or dim(a) > 60
        ):
            raise ValueError("nontrivial partition or resource cap")
    s, t = tuple(v["sigma"]), tuple(v["tau"])
    n = sum(s)
    if sum(t) != n or not dom(s, t):
        raise ValueError("size or dominance")
    h = fraction(v["h"])
    edges = []
    seen = set()
    if type(v["edges"]) != list:
        raise ValueError("edges")
    for e in v["edges"]:
        if type(e) != list or len(e) != 3 or not all(map(integer, e)):
            raise ValueError("positive integer edges")
        i, j, w = e
        if not i < j <= n or (i, j) in seen:
            raise ValueError("endpoints or duplicate")
        seen.add((i, j))
        edges.append((i - 1, j - 1, w))
    if compare(sector(s, edges), h) != 1 or compare(sector(t, edges), h * factor) != -1:
        raise ValueError("strict separator fails")
    return s, t, h


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        sys.exit("usage: verify.py graph.json [factor-numerator/denominator]")
    try:
        k = (
            Q(2, 3)
            if len(sys.argv) == 2
            else fraction([int(x) for x in sys.argv[2].split("/")])
        )
        s, t, h = check(Path(sys.argv[1]).read_bytes(), k)
    except (ValueError, OSError, RecursionError) as err:
        sys.exit(f"rejected: {err}")
    print("certified", t, "energy <", k, "*", h, "<", k, "* energy of", s)
    if k > Q(2, 3):
        print("weaker test only: not a violation certificate at 2/3")
