"""Compare the column norm and row count, and probe local boundary effects."""

from verify import network
from collections import Counter
import random


def matrix_stats(graph, steps):
    trace = norm2 = 0
    for origin in range(len(graph)):
        curr = {origin: 1}
        for _ in range(steps):
            nxt = Counter()
            for i, w in curr.items():
                for j in graph[i]:
                    nxt[j] += w
            curr = nxt
        trace += curr[origin]
        norm2 += sum(x * x for x in curr.values())
    return trace, norm2


def columns(h):
    allsites = (1 << h) - 1

    def neighbors(x):
        return (x << 1 | x >> (h - 1) | x >> 1 | x << (h - 1)) & allsites

    valid = [x for x in range(allsites + 1) if not x & neighbors(x)]
    states = [(x, y) for x in valid for y in valid if not x & y]
    ix = {s: i for i, s in enumerate(states)}
    return [
        [
            ix[y, z]
            for z in valid
            if not y & z and (x | y | z | neighbors(y)) == allsites
        ]
        for x, y in states
    ]


def seams():
    for h in (4, 5, 6):
        cols = columns(h)
        for p in (3, 4, 5):
            _, rows = network(p)
            a = matrix_stats(cols, p)[1]
            b = matrix_stats(rows, h)[0]
            assert a == b
            print("height", h, "power", p, "pair count", a)
        count = matrix_stats(cols, h)[0]
        if h in (4, 6):
            assert count == {4: 42, 6: 3644}[h]


def regression():
    side = 20
    S = {(i, j) for i in range(side) for j in range(side) if (i + 2 * j) % 5 == 3}
    for x in range(side):
        for y in range(side):
            hood = {
                ((x + i) % side, (y + j) % side)
                for i, j in ((0, 0), (0, 1), (0, -1), (1, 0), (-1, 0))
            }
            assert len(hood & S) == 1
            if (x, y) == (12, 0):
                assert hood & S == {(13, 0)}
    print("omitted edge control OK")


def probes(side, rng):
    V = {(i, j) for i in range(side) for j in range(side)}
    near = {
        x: {
            ((x[0] + a) % side, (x[1] + b) % side)
            for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))
        }
        for x in V
    }

    def greedy(order):
        selected = set()
        for x in order:
            if near[x].isdisjoint(selected):
                selected.add(x)
        return selected

    def ball(z, r):
        a = {z}
        for _ in range(r):
            a |= set().union(*(near[x] for x in a))
        return a

    centers = [(0, 0), (0, side - 1), (side - 1, side - 1), (side // 2, side // 2)]
    b3 = [ball(z, 3) for z in centers]
    b2 = [ball(z, 2) for z in centers]
    assert all(len(t) == 25 for t in b3)
    wrong = 0
    for _ in range(128):
        order = sorted(V)
        rng.shuffle(order)
        s = greedy(order)
        for z, c, d in zip(centers, b3, b2):
            p = greedy(x for x in order if x in c)
            assert z not in p or z in s
            wrong += z in greedy(x for x in order if x in d) and z not in s
    return wrong


if __name__ == "__main__":
    regression()
    rng = random.Random(123)
    failures = sum(probes(side, rng) for side in (10, 12, 14, 20))
    assert failures > 0
    print("odd-radius comparisons", 4 * 4 * 128, "even-radius reversals", failures)
    seams()
