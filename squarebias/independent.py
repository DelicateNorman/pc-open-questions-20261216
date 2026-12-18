"""Exact cross-checks not using the primary recursion or its row generator."""

from fractions import Fraction as F
from functools import cache
from itertools import product


def jam(sites):
    V = frozenset(sites)
    hood = {
        x: frozenset(y for y in V if abs(x.real - y.real) + abs(x.imag - y.imag) <= 1)
        for x in V
    }

    def covered(t):
        return frozenset().union(*(hood[x] for x in t))

    @cache
    def prob(t):
        if not t:
            return F(1)
        # Last accepted member of this prefix; preceding order arbitrary.
        return sum(prob(t - {x}) / len(V - covered(t - {x})) for x in t)

    black = [z for z in V if int(z.real + z.imag) % 2 == 0]
    white = V - set(black)
    assert all(
        not ((hood[x] - {x}) & side) for side in (set(black), white) for x in side
    )
    result = []
    for word in product((0, 1), repeat=len(black)):
        side = frozenset(v for v, b in zip(black, word) if b)
        if 0 not in side:
            continue
        s = side | (white - covered(side))
        if covered(s) == V:
            result.append(prob(s))
    return len(result), sum(result, F(0))


def diamond():
    vertices = [
        i + 1j * j
        for i in range(-3, 4)
        for j in range(-3, 4)
        if abs(i + j) <= 3 and abs(i - j) <= 3
    ]
    n, p = jam(vertices)
    print("maximal sets with center", n, "root", p, flush=True)
    assert p == F(708819192616379, 2038051653120000)


def strip(twin):
    # Form horizontal constraints in a different labeling. The first two and
    # last two columns are shared; draw one path 0..8 and branch inside it.
    w = 14 if twin else 12
    paths = (
        [list(range(9)), [0, 1, 9, 10, 11, 12, 13, 7, 8]] if twin else [list(range(w))]
    )
    edges = {pair for path in paths for pair in zip(path, path[1:])}
    tests = []
    for path in paths:
        for j, v in enumerate(path):
            if twin and j in (0, len(path) - 1):
                continue
            tests.append((v, set(path[max(j - 1, 0) : j + 2])))
    rows = []
    for word in product([False, True], repeat=w):
        if any(word[a] and word[b] for a, b in edges):
            continue
        rows.append(frozenset(i for i, b in enumerate(word) if b))
    free = {x: frozenset(j for j, hood in tests if x.isdisjoint(hood)) for x in rows}
    index = {}
    for x in rows:
        for r in rows:
            if r <= free[x]:
                index[x, r] = len(index)
    graph = [[] for _ in index]
    for x in rows:
        for y in rows:
            if not x.isdisjoint(y):
                continue
            dest = index.get((y, free[y] - x))
            if dest is None:
                continue
            choices = list(y & free[x])
            for flags in product([0, 1], repeat=len(choices)):
                r = frozenset(j for j, f in zip(choices, flags) if f)
                graph[index[x, r]].append(dest)
    f = [5 + len(x) + 3 * len(r) for x, r in index]
    for step in range(35):
        g = [sum(f[j] for j in out) for out in graph]
        if step < 34:
            f = g
    assert min(f) > 0
    q = [F(a, b) for a, b in zip(g, f)]
    if twin:
        assert max(q) < F(2733, 100)
    else:
        assert min(q) > F(1537, 100)
    print(
        "width",
        w,
        len(index),
        sum(map(len, graph)),
        "ratios",
        float(min(q)),
        float(max(q)),
    )


if __name__ == "__main__":
    diamond()
    strip(False)
    strip(True)
