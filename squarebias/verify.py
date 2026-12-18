"""Finite inputs for the square-torus comparison. Standard library only."""

from fractions import Fraction as F
from functools import cache
from pathlib import Path
import json
import sys


def bits(s):
    while s:
        low = s & -s
        yield low.bit_length() - 1
        s -= low


def root():
    sites = sorted(
        ((i, j) for i in range(-3, 4) for j in range(-3, 4) if abs(i) + abs(j) <= 3),
        key=lambda x: abs(x[0]) + abs(x[1]),
    )
    adj = [
        sum(1 << k for k, (a, b) in enumerate(sites) if abs(a - i) + abs(b - j) <= 1)
        for i, j in sites
    ]

    @cache
    def first(s):
        val = F(1)
        for i in bits(s & ~adj[0]):
            active = s & ~adj[i]
            seen = front = 1
            while front:
                near = 0
                for j in bits(front):
                    near |= adj[j]
                front = near & active & ~seen
                seen |= front
            val += first(seen)
        return val / s.bit_count()

    return first(2 ** len(sites) - 1)


def masks(m):
    if not m:
        yield 0
    else:
        low = m & -m
        yield from masks(m - low)
        for x in masks((m - low) & ~(low << 1)):
            yield x | low


def network(p):
    # Each copy follows columns 0,1, its own arm, p, p+1
    arms = [(0, 1, *range(2, p), p, p + 1), (0, 1, *range(p + 2, 2 * p), p, p + 1)]
    neighbors = [0] * (2 * p)
    for seq in arms:
        for i, j in zip(seq, seq[1:]):
            neighbors[i] |= 1 << j
            neighbors[j] |= 1 << i

    def masks(m):
        if not m:
            yield 0
            return
        low = m & -m
        yield from masks(m - low)
        for x in masks((m - low) & ~neighbors[low.bit_length() - 1]):
            yield x | low

    def need(x):
        r = 0
        for seq in arms:
            for i, j, k in zip(seq, seq[1:], seq[2:]):
                if x & (1 << i | 1 << j | 1 << k) == 0:
                    r |= 1 << j
        return r

    rows = list(masks((1 << (2 * p)) - 1))
    missed = {x: need(x) for x in rows}
    states = [(x, r) for x in rows for r in masks(missed[x])]
    ix = {z: i for i, z in enumerate(states)}
    adj = [
        [
            ix[y, missed[y] & ~x]
            for y in rows
            if not x & y and r & y == r and (y, missed[y] & ~x) in ix
        ]
        for x, r in states
    ]
    return states, adj


@cache
def net(upper):
    if upper:
        return network(7)
    full = (1 << 12) - 1
    rows = list(masks(full))
    cover = {x: (x | x << 1 | x >> 1) & full for x in rows}
    states = [(x, r) for x in rows for r in masks(full & ~cover[x])]
    ix = {z: i for i, z in enumerate(states)}
    adj = []
    for a, b in states:
        row = []
        for y in rows:
            if a & y or b & y != b:
                continue
            j = ix.get((y, full & ~(a | cover[y])))
            if j is not None:
                row.append(j)
        adj.append(row)
    return states, adj


@cache
def strip(upper):
    states, adj = net(upper)
    f = [int(upper or r == 0) for x, r in states]
    for h in range(25):
        g = [sum(f[j] for j in a) for a in adj]
        if h < 24:
            f = g
    if min(f) <= 0:
        raise ArithmeticError("not positive")
    return (
        len(states),
        sum(map(len, adj)),
        (max if upper else min)(F(y, x) for x, y in zip(f, g)),
    )


def need(ok):
    if not ok:
        raise ValueError("certificate check failed")


def distinct(pairs):
    d = dict(pairs)
    need(len(d) == len(pairs))
    return d


@cache
def local():
    return root()


def verify(text):
    d = json.loads(text, object_pairs_hook=distinct)
    need(
        isinstance(d, dict)
        and set(d) == {"schema", "root", "lower", "upper", "sparse", "dense", "bins"}
    )
    need(d["schema"] == "squarebias-1" and type(d["bins"]) is int and d["bins"] == 10)
    need(d["root"] == str(local()) and local() > F(34779, 100000))
    need(d["sparse"] == "141/500" and d["dense"] == "54/125")
    for key in ("lower", "upper"):
        s = d[key]
        hi = key == "upper"
        need(
            isinstance(s, dict)
            and set(s) == {"width", "states", "edges", "power", "base"}
        )
        need(all(type(s[k]) is int for k in ("width", "states", "edges", "power")))
        need(s["width"] == (14 if hi else 12) and s["power"] == 24)
        need(s["base"] == ("2733/100" if hi else "1537/100"))
        n, e, q = strip(hi)
        need((n, e) == (s["states"], s["edges"]))
        need(q < F(s["base"]) if hi else q > F(s["base"]))
    a = F(d["sparse"])
    b = F(d["dense"])
    den = a.denominator
    need(
        (5 ** int((2 - 6 * a) * den) * 3 ** int((5 * a - 1) * den)) ** 14
        > F(d["upper"]["base"]) ** (4 * den)
    )
    m = d["bins"]
    prod = F(1)
    for j in range(m):
        cube = F((j + 1) ** 4 - j**4, 4 * m**3)
        prod *= 1 + ((4 - 8 * b) + (5 * b - 1) * cube) / (3 * b)
    need(prod ** (13 * b.numerator) < F(d["lower"]["base"]) ** (m * b.denominator))
    return local(), [(n, e) for n, e, r in (strip(False), strip(True))]


if __name__ == "__main__":
    p = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).with_name("certificate.json")
    )
    print("checked diamond, strips and strict powers", verify(p.read_text()))
