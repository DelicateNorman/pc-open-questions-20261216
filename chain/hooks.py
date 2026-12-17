"""Prüfer enumeration versus a forward subset recursion at fixed finite support."""

from itertools import product
from math import factorial
from fractions import Fraction as Q
from functools import cache


def tree(n, code):
    deg = [1] * n
    for v in code:
        deg[v] += 1
    edges = [[] for _ in deg]
    for y in code:
        x = deg.index(1)
        edges[x].append(y)
        edges[y].append(x)
        deg[x] -= 1
        deg[y] -= 1
    u, v = [i for i, c in enumerate(deg) if c == 1]
    edges[u].append(v)
    edges[v].append(u)
    return edges


def check(coords):
    n = len(coords)

    def weight(i, j):
        return Q(1, 2 ** abs(coords[i] - coords[j]))

    @cache
    def recur(sites):
        if len(sites) == n:
            return Q(1)
        return sum(
            sum(weight(i, j) for i in sites) * recur(sites | {j})
            for j in range(n)
            if j not in sites
        )

    total = Q(0)
    cnt = 0
    low = None
    for code in product(range(n), repeat=n - 2):
        g = tree(n, code)

        def visit(i, p):
            size = 1
            hook = 1
            length = 0
            for j in g[i]:
                if j == p:
                    continue
                m, h, d = visit(j, i)
                size += m
                hook *= m * h
                length += d + abs(coords[i] - coords[j])
            return size, hook, length

        m, h, d = visit(0, None)
        assert m == n and factorial(n - 1) % h == 0
        val = h * 2**d
        if low is None or val < low:
            low = val
        total += Q(1, val)
        cnt += 1
    assert cnt == n ** (n - 2)
    assert total * factorial(n - 1) == recur(frozenset({0}))
    print(coords, cnt, "trees, minimum 2^D times hook", low)


for k in range(2, 8):
    check(list(range(k)))
check([0, -5, 3, -1, 8, 4, 10])
