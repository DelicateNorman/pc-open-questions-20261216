"""Exact finite tests for the weighted cycle upper question."""

from fractions import Fraction as F
from functools import lru_cache
from math import comb
from collections import Counter
import json
from pathlib import Path
import argparse


def degrees(n, edges):
    deg = [0] * n
    for i, j in edges:
        deg[i] += 1
        deg[j] += 1
    return deg


def orientations(n, edges):
    # Eliminate the least vertex and track remaining outdegree quotas.
    count = Counter(tuple(sorted(e)) for e in edges)
    loops = sum(count[i, i] for i in range(n))
    target = tuple(d // 2 - count[i, i] for i, d in enumerate(degrees(n, edges)))
    rows = [
        [(j, count[i, j]) for j in range(i + 1, n) if count[i, j]] for i in range(n)
    ]

    @lru_cache(None)
    def start(i, state):
        if i == n:
            return 1
        res = list(state)

        def fill(k, need):
            if k == len(rows[i]):
                return start(i + 1, tuple(res[1:])) if not need else 0
            j, m = rows[i][k]
            total = 0
            for a in range(max(0, m - res[j - i]), min(m, need) + 1):
                res[j - i] -= m - a
                total += comb(m, a) * fill(k + 1, need - a)
                res[j - i] += m - a
            return total

        return fill(0, res[0])

    return 2**loops * start(0, target)


def cycles(n, edges):
    counts = Counter(tuple(sorted(e)) for e in edges)
    adj = [[counts[min(i, j), max(i, j)] for j in range(n)] for i in range(n)]
    # Lengths 1 and 2 are exceptional; longer cycles have a least vertex
    # and two choices of traversal direction.
    for i in range(n):
        if adj[i][i]:
            yield (i,), adj[i][i]
        for j in range(i + 1, n):
            if adj[i][j] >= 2:
                yield (i, j), comb(adj[i][j], 2)
        frontier = {(1 << i, i): 1}
        while frontier:
            nxt = Counter()
            closed = Counter()
            for (mask, last), ways in frontier.items():
                if mask.bit_count() >= 3 and adj[last][i]:
                    closed[mask] += ways * adj[last][i]
                for j in range(i + 1, n):
                    if not (mask >> j) & 1 and adj[last][j]:
                        nxt[mask | 1 << j, j] += ways * adj[last][j]
            for mask, v in closed.items():
                assert v % 2 == 0
                yield tuple(j for j in range(n) if mask >> j & 1), v // 2
            frontier = nxt


def values(n, edges):
    d = degrees(n, edges)
    if not d or not all(v > 0 and v % 2 == 0 for v in d):
        raise ValueError("positive even degrees required")
    base = F(1, 1 << len(edges))
    for v in d:
        base *= comb(v, v // 2)
    ratio = orientations(n, edges) / base
    by_max = Counter()
    for c, count in cycles(n, edges):
        w = F(count)
        for j in c:
            w /= d[j] - 1
        by_max[max(d[j] for j in c)] += w
    return ratio, by_max


def logbounds(x):
    # Nonnegative argument here means x>=1. Reduce to [1,2) first.
    def series(y):
        z = (y - 1) / (y + 1)
        s = F(0)
        for j in range(20):
            s += 2 * z ** (2 * j + 1) / (2 * j + 1)
        return s, s + 2 * z**41 / (41 * (1 - z * z))

    x = F(x)
    if x < 1:
        raise ValueError("ratio below one")
    k = 0
    while x >= 2:
        x /= 2
        k += 1
    return tuple(a + k * b for a, b in zip(series(x), series(F(2))))


def unique(items):
    if len(dict(items)) != len(items):
        raise ValueError("duplicate key")
    return dict(items)


def check(z):
    if type(z) is not dict or set(z) != {"n", "edges", "lower"}:
        raise ValueError("wrong keys")
    n, E, claim = z["n"], z["edges"], z["lower"]
    if type(n) is not int or not 1 <= n <= 12 or type(E) is not list or len(E) > 40:
        raise ValueError("graph size")
    if not all(
        type(e) is list
        and len(e) == 2
        and all(type(i) is int and 0 <= i < n for i in e)
        for e in E
    ):
        raise ValueError("malformed edge")
    if (
        type(claim) is not list
        or len(claim) != 2
        or not all(type(i) is int and 0 < i < 10**30 for i in claim)
    ):
        raise ValueError("malformed lower witness")
    degree = degrees(n, E)
    if len(set(degree)) != 1 or degree[0] < 4:
        raise ValueError("expected common degree at least four")
    R, bymax = values(n, E)
    weight = sum(bymax.values())
    lower, upper = logbounds(R)
    if not weight or lower <= F(*claim) * weight:
        raise ValueError("lower witness not certified")
    return degree[0], R, weight, lower / weight, upper / weight


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument(
        "file", type=Path, nargs="?", default=Path(__file__).with_name("example.json")
    )
    try:
        d, R, L, a, b = check(
            json.loads(cli.parse_args().file.read_text(), object_pairs_hook=unique)
        )
    except (ValueError, OSError) as problem:
        cli.error(str(problem))
    print("degree", d, "orientation ratio", R, "cycle weight", L)
    print("threshold beaten; rate (approximate display)", float(a), float(b))
