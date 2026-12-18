"""Validate exact benchmark values. Not a test of a proposed asymptotic proof."""

import json
import sys
from fractions import Fraction as F
from functools import cache
from pathlib import Path
from fixed import enclosure
from twirl import moments


def walk(layers):
    dist = [F(1)]
    for _ in range(layers):
        nxt = [F(0)] * (len(dist) + 1)
        nxt[0] = 2 * dist[0] / 3
        nxt[1] = dist[0] / 3
        for i in range(1, len(dist)):
            nxt[i - 1] += dist[i] / 4
            nxt[i] += dist[i] / 2
            nxt[i + 1] += dist[i] / 4
        dist = nxt
    return sum(i * x for i, x in enumerate(dist))


def distinct(pairs):
    d = dict(pairs)
    if len(d) != len(pairs):
        raise ValueError("duplicate key")
    return d


@cache
def expected():
    lo, hi = enclosure(36)
    s = 10**11
    rows = []
    for d in (1, 2, 3):
        mu, va, vp, total = moments(d)
        if mu != walk(2 * d) or va + vp != total or min(va, vp) <= 0:
            raise ArithmeticError("inconsistent integrals")
        rows.append([d, *map(str, (mu, va, vp, total))])
    return dict(
        schema="optnoise-1",
        rows=rows,
        full=dict(periods=1, a=1, scale=s, lo=lo * s // 1, hi=-((-hi * s) // 1)),
    )


def verify(text):
    got = json.loads(text, object_pairs_hook=distinct)
    if json.dumps(got, sort_keys=True) != json.dumps(expected(), sort_keys=True):
        raise ValueError("benchmark mismatch")


if __name__ == "__main__":
    p = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).with_name("benchmark.json")
    )
    verify(p.read_text())
    print("Verified", expected())
