"""Unsupported and malformed finite witnesses; tests for symmetry and loop conventions."""

from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal, localcontext
import json

from verify import check, unique, values, orientations, logbounds

v = json.loads(Path(__file__).with_name("example.json").read_text())
E = v["edges"]
bad = [
    None,
    [],
    {},
    dict(v, extra=1),
    dict(v, lower=[258, 100]),
    dict(v, n=True),
    dict(v, n=13),
    dict(v, n=11),
    dict(v, edges=E[:-1]),
    dict(v, edges=[]),
    dict(v, edges=E[::2]),
    dict(v, edges=E * 2),
    dict(v, n=2, edges=[[0, 1]] * 5),
    dict(v, edges=E + [[0, 0]]),
    dict(v, lower=[0, 1]),
    dict(v, lower=[True, 2]),
    dict(v, lower=[1, 0]),
    dict(v, lower="2.5"),
]
for extra in [[0, 12], [0, -1], [2, False], [0, 0.0], [0], [0, 1, 2], "00"]:
    bad.append(dict(v, edges=E + [extra]))
for x in bad:
    try:
        check(x)
    except ValueError:
        continue
    raise AssertionError(x)
try:
    json.loads('{"n":4,"n":5}', object_pairs_hook=unique)
except ValueError:
    pass
else:
    raise AssertionError
print(len(bad) + 1, "negative tests")

assert check(v) == check(
    dict(v, edges=[[(j * 5 + 3) % 12, (i * 5 + 3) % 12] for i, j in E[::-1]])
)
assert values(1, [(0, 0)] * 2) == (F(8, 3), {4: F(2, 3)})
for n in range(3, 13):
    e = [(i, (i + 1) % n) for i in range(n)] * 2
    assert (
        orientations(n, e) == 2**n + 2 and values(n, e)[1][4] == F(n, 9) + F(2, 3) ** n
    )

with localcontext() as ctx:
    ctx.prec = 72

    def real(r):
        return Decimal(r.numerator) / r.denominator

    for i in range(1, 101):
        ratio = F(i * 17, 17) + F(2 * i % 17, 37)
        lo, hi = logbounds(ratio)
        assert real(lo) <= real(ratio).ln() <= real(hi)
print("permutation, loop, 10 doubled rings and 100 independent log comparisons passed")
