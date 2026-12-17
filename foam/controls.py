"""Schema, sign and off-by-one controls on rational brackets."""

import json
from verify import check
from fractions import Fraction
from table import bracket
from transfer import counts

j = {"n": 4, "lo": [2, 1], "hi": [3, 1]}
check(json.dumps(j))
bad = [{}, [], None, dict(j, x=0)]
for n in [True, False, 0, 3, 4.0, "4", -4, 102, 2, 6]:
    bad.append(dict(j, n=n))
for lo in [
    [0, 1],
    [3, 1],
    [4, 1],
    [1, 0],
    [-1, 3],
    [2, 2],
    [],
    [1],
    [1, 1, 1],
    [True, 1],
    [2.0, 1],
    ["1", 1],
    [10**80, 1],
    [299, 100],
]:
    bad.append(dict(j, lo=lo))
bad.append(dict(j, hi=[29, 10]))
invalid = [json.dumps(x) for x in bad] + ["{", '{"n":2,"n":4,"lo":[2,1],"hi":[3,1]}']
for x in invalid:
    try:
        check(x)
    except ValueError:
        continue
    raise AssertionError(x)
for n in (2, 4, 6, 8, 10, 12, 16, 20):
    v = counts(n)
    a, b = bracket(n, v)

    def odds(z):
        w = [x * z**f for f, x in enumerate(v)]
        return sum(w[n:]) / sum(w[:n])

    assert odds(a) < 1 < odds(b) and b - a <= Fraction(2, 10**15)
print("rejected", len(invalid), "invalid brackets; exact rational odds at 16 endpoints")
