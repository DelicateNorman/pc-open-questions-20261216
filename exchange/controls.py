"""Negative controls for the separator and two exact boundary examples."""

from verify import Q, sector, check, compare
from pathlib import Path
import json

p = Path(__file__).parent
s = json.loads((p / "star.json").read_text())
r = json.loads((p / "ring.json").read_text())


def refused(raw, k):
    try:
        check(raw, k)
    except ValueError:
        return
    raise AssertionError(raw)


invalid = [None, False, [], {}, dict(s, noise=1)]
for value in [
    True,
    3,
    [],
    [4],
    [3, 2],
    [1, 3],
    [2, True, 1],
    [2, 2.0],
    [0, 2, 2],
    [2, -1, 3],
    [7, 7],
    [11, 4],
]:
    invalid.append(dict(s, sigma=value))
invalid.append(dict(s, sigma=s["tau"], tau=s["sigma"]))
for h in [
    [3, 1],
    [299, 100],
    [20, 7],
    [31, 10],
    [0, 1],
    [58, 20],
    [29, 0],
    [1.4, 1],
    "2",
    [],
    [True, 1],
]:
    invalid.append(dict(s, h=h))
# 2.99 is inside the valid bracket at k=7/10: test it as a positive control.
valid = dict(s, h=[299, 100])
invalid.remove(valid)
check(json.dumps(valid), Q(7, 10))
for edge in [
    [1, 4, 1],
    [0, 4, 1],
    [1, 1, 2],
    [1, 5, 1],
    [2, 1, 1],
    [1, 2, 0],
    [1, 2, -4],
    [1, 2, 0.5],
    [1, 2, True],
    [1, 2],
    [1, 2, 10**41],
]:
    invalid.append(dict(s, edges=s["edges"] + [edge]))
bad = list(map(json.dumps, invalid)) + ["{", '{"h":[1,2],' + json.dumps(s)[1:]]
for raw in bad:
    refused(raw, Q(7, 10))
for a in s, r:
    refused(json.dumps(a), Q(2, 3))
    refused(json.dumps(dict(a, edges=[])), Q(1))
    check(json.dumps(a), Q(1))
for t, omega in [((2, 2), 3), ((2, 1, 1), 2)]:
    m = sector(t, [(i, 3, 1) for i in range(3)])
    assert [compare(m, omega + Q(i, 10**32)) for i in (-1, 0, 1)] == [1, 0, -1]
print(
    "refused",
    len(bad) + 4,
    "controls; exact equality and offsets of 1e-32 distinguished",
)
