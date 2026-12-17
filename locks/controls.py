"""Controls and independent rational comparisons of three formulations."""

from pathlib import Path
from random import Random
from verify import verify, F
import json
from cells import polynomials
from reverse import data
from sympy import Rational


def accepted(d):
    try:
        verify(json.dumps(d))
        return True
    except ValueError:
        return False


r = json.loads(Path(__file__).with_name("witness.json").read_text())
assert accepted(r)
assert accepted(dict(r, groups=[5, 1, 1], p=r["q"], q=r["p"]))
assert accepted(dict(r, groups=[1, 5, 1], p=[6, 1], q=[9, 8]))
assert accepted(dict(r, n=14, groups=[2, 2, 10]))
bad = [None, {}, [], dict(r, extra=1)]
for n in [2, 6, 8, 7.0, False, "7"]:
    bad.append(dict(r, n=n))
for g in [
    [1, 5],
    [1, 1, 1],
    [0, 1, 6],
    [True, 1, 5],
    [1.0, 1, 5],
    [-1, 3, 5],
    [1, 2, 4],
    [5, 1, 1],
]:
    bad.append(dict(r, groups=g))
for p in [
    [0, 5],
    [-1, 5],
    [1, 0],
    [2, 10],
    [1],
    [1, 5, 0],
    [True, 5],
    [1.0, 5],
    [1, 8],
    [1, 9],
    [2, 1],
    [1, 10**31],
    [9, 1],
]:
    bad.append(dict(r, p=p))
bad.append(dict(r, groups=[1, 5, 1], p=[5, 1], q=[1, 1]))
for d in bad:
    assert not accepted(d), d
for text in ["{", '{"n":8,' + json.dumps(r)[1:]]:
    try:
        verify(text)
    except ValueError:
        continue
    raise AssertionError(text)
print("rejected", len(bad) + 2, "negative controls")

rng = Random(7083)
total = ok = 0
for a, b, c in [(1, 1, 1), (1, 2, 3), (1, 1, 5), (5, 1, 1), (1, 5, 1), (3, 9, 4)]:
    P = polynomials(a, b, c)
    Q = data(a, b, c)
    for _ in range(140):
        p = F(rng.randrange(1, 101), 20)
        q = (1 + F(rng.randrange(1, 800), 120)) / p
        y = Rational(p * p)
        e = Rational(p * q - 1)
        w, g, f = [r.eval((y, e)) for r in P]
        W, G, J = [r.eval((e, y)) for r in Q]
        # The quotient test retains the positive-height discriminant G.
        # On the nonphysical side G < 0 its sign relation reverses.
        assert J == -4 * (a + b + c) * (a * b * c) ** 2 * e**2 * g * f
        assert (w > 0) == (W > 0) and (g > 0) == (G > 0)
        v = accepted(
            dict(
                n=a + b + c,
                groups=[a, b, c],
                p=[p.numerator, p.denominator],
                q=[q.numerator, q.denominator],
            )
        )
        assert v == bool(w > 0 and g > 0 and f < 0)
        total += 1
        ok += v
print("matches", total, "accepted", ok)
