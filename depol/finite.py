"""Exact rational calibration, including high noise and nonorthogonal spans."""

from itertools import product
import json
import sympy as s
from counterexample import gap, channel, prefix


def vector(N, i):
    return [[int(i == j), 0] for j in range(N)]


t = 0
for d, n, p in [
    (2, 4, s.Rational(14, 41)),
    (2, 4, s.Rational(2, 11)),
    (2, 2, s.Rational(4, 3)),
    (3, 2, s.Rational(9, 8)),
    (3, 2, s.Rational(0)),
    (2, 3, s.Rational(1)),
]:
    a = [1 - p + p / d] + [p / d] * (d - 1)
    vals = sorted([s.prod(q) for q in product(a, repeat=n)], reverse=True)
    for k in range(1, len(vals) + 1):
        assert sum(vals[:k]) == prefix(d, n, p, k)
        t += 1
    v = s.eye(d**n)[:, 0]
    assert channel(d, n, p, v) == s.diag(*[s.prod(q) for q in product(a, repeat=n)])
print("direct sorted prefixes", t)

a = vector(4, 0)
b = vector(4, 1)
c = vector(4, 3)
b[0] = [2, 3]
base = dict(d=2, n=2, p=[1, 3], state=a, span=[a, b])


def f(r):
    return gap(json.dumps(r))


assert f(base) == 0
assert f(dict(base, p=[4, 3], span=[c])) == 0
assert f(dict(base, p=[4, 3], span=[a])) == -s.Rational(1, 3)
bell = [[1, 0], [0, 0], [0, 0], [0, 1]]
for i, j in [(1, 3), (1, 1), (4, 3)]:
    p = s.Rational(i, j)
    u = (1 - p) ** 2
    assert (
        f(dict(base, state=bell, p=[i, j], span=[bell]))
        == u + (1 - u) / 4 - max(p / 2, 1 - p / 2) ** 2
    )
for bad in [
    dict(base, n=True),
    dict(base, state=[[0, 0]] * 4),
    dict(base, span=[]),
    dict(base, span=[b, b]),
    dict(base, p=[4, 2]),
    dict(base, p=[1, 0]),
    dict(base, p=[-1, 3]),
    dict(base, d=3),
    dict(base, p=[1, 3.0]),
    dict(base, n=7),
    dict(base, tag=2),
]:
    try:
        f(bad)
    except ValueError:
        continue
    raise AssertionError(bad)
print(
    "nonorthogonal complex span and reversed product tests, 3 imaginary Bell tests, 11 bad inputs"
)
