"""Exact checker of three four-qubit inequalities. Python standard library only."""

from fractions import Fraction as F
from functools import cache
from itertools import product
from math import comb, prod
from pathlib import Path
import json
import sys


def key(t):
    return min(tuple(sorted(t)), tuple(sorted([0, 1, 3, 2, 4][j] for j in t)))


def even(t):
    return (t.count(3) + t.count(4)) % 2 == 0 and (t.count(2) + t.count(4)) % 2 == 0


words = list(product(range(5), repeat=4))
labels = sorted({key(t) for t in words if even(t)})
nvar = len(labels) + 3


def unit(i):
    return [int(i == j) for j in range(nvar)]


def combine(pairs):
    out = [F(0)] * nvar
    for scale, col in pairs:
        if scale:
            for j, z in enumerate(col):
                if z:
                    out[j] += scale * z
    return out


# Rows here have a common denominator for each table.
identity = [unit(i)[:5] for i in range(5)]
maps = [
    (identity, 1),
    (
        [
            [2, 2, -2, -2, 2],
            [1, 1, 2, 2, 1],
            [-3, 6, -3, 3, 0],
            [-3, 6, 3, -3, 0],
            [9, 9, 0, 0, -3],
        ],
        6,
    ),
    (
        [
            [1, 4, 0, 0, 0],
            [2, -1, 0, 0, 0],
            [0, 0, -3, 0, 0],
            [0, 0, 0, -3, 0],
            [0, 0, 0, 0, 3],
        ],
        3,
    ),
    ([[12, 3, 3, 3, 3], [0, 9, -3, -3, 1]], 12),
    ([[3, 3, 0, 0, 0], [0, 0, 0, 0, 1]], 3),
]


@cache
def entry(complement, which, t):
    mat, den = maps[which]
    v = [F(0)] * nvar
    for z in words:
        if not even(z):
            continue
        a = prod(mat[i][j] for i, j in zip(t, z))
        if not a:
            continue
        v[labels.index(key(z))] += -a if complement else a
        if complement and 2 not in z and 3 not in z:
            h = z.count(4)
            v[len(labels) + h // 2] += a * F(
                4 ** z.count(0) * 2 ** z.count(1) * 6**h, 3 ** (4 - h) * comb(4, h)
            )
    return [F(y, den**4) for y in v]


def frequency(which, h):
    return combine([(comb(4, h), entry(False, which, (0,) * (4 - h) + (1,) * h))])


mu = [unit(len(labels) + i) for i in range(3)]
c = [frequency(3, j) for j in range(5)]
d4 = combine([(1, v) for v in mu] + [(-((-1) ** i), v) for i, v in enumerate(c)])
d2 = combine([(3, d4), (8, c[2])])
d3 = combine([(3, d4), (4, c[2]), (-4, c[3]), (8, c[4])])


def evaluate(row):
    if type(row) is not list or len(row) != 2:
        raise ValueError("pair")
    number, v = row
    if type(number) is not int or not 0 <= number < 30:
        raise ValueError("block")
    side, rem = divmod(number, 15)
    which, m = divmod(rem, 5)
    if (
        type(v) is not list
        or len(v) != 2**m
        or any(type(z) is not int or abs(z) > 10**6 for z in v)
    ):
        raise ValueError("vector")
    bits = list(product(range(2), repeat=m))
    terms = []
    for i, a in enumerate(v):
        for j, b in enumerate(v):
            if a and b:
                z = tuple(1 + 2 * u + w for u, w in zip(bits[i], bits[j]))
                t = (0,) * (4 - m) + tuple(sorted(z))
                terms.append((a * b, entry(side, which, t)))
    return combine(terms)


def solve(cols, target):
    # Rectangular coefficient system; a redundant row is expected.
    rows = [list(r) + [b] for r, b in zip(zip(*cols), target)]
    for j in range(len(cols)):
        i = next((i for i in range(j, len(rows)) if rows[i][j]), None)
        if i is None:
            raise ValueError("dependent")
        rows[i], rows[j] = rows[j], rows[i]
        rows[j] = [F(r, rows[j][j]) for r in rows[j]]
        for i, row in enumerate(rows):
            if i != j and row[j]:
                rows[i] = [r - row[j] * s for r, s in zip(row, rows[j])]
    w = [row[-1] for row in rows[: len(cols)]]
    if combine(zip(w, cols)) != target:
        raise ValueError("identity")
    return w


def check(k, rows):
    if type(rows) is not list or len(rows) != 15:
        raise ValueError("ray count")
    eq = [combine([(1, frequency(4, 2 * i)), (-k, mu[i])]) for i in range(3)]
    cols = eq + [combine([(-1, d2)])] + list(map(evaluate, rows))
    w = solve(cols, d3)
    if not 0 <= w[3] <= (F(1, 8) if k == 2 else F(7, 20)):
        raise ValueError("ratio")
    if min(w[4:]) < 0:
        raise ValueError("negative coefficient")
    return w


def unique(items):
    if len(items) != len(dict(items)):
        raise ValueError("duplicate key")
    return dict(items)


def verify(raw):
    obj = json.loads(raw, object_pairs_hook=unique)
    if type(obj) is not dict or set(obj) != {"2", "3", "4"}:
        raise ValueError("ranks")
    return {k: check(k, obj[str(k)]) for k in range(2, 5)}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: verify.py rays.json")
    try:
        result = verify(Path(sys.argv[1]).read_bytes())
    except (ValueError, RecursionError, OSError) as exc:
        sys.exit(f"rejected: {exc}")
    for k, w in result.items():
        print("rank", k, "ratio", w[3], "positive rays", sum(z > 0 for z in w[4:]))
