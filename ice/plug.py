"""Finite tests of the vertex replacement, including loops and parallel bonds."""

from collections import Counter, deque
from itertools import combinations, product
from math import inf


def plane(p):
    # Points and lines of the projective plane over a prime field.
    V = [v for v in product(range(p), repeat=3) if next((x for x in v if x), 0) == 1]
    k = len(V)
    E = [
        (i, j + k)
        for i, a in enumerate(V)
        for j, b in enumerate(V)
        if sum(x * y for x, y in zip(a, b)) % p == 0
    ]
    return 2 * k, E


def network(n, E):
    G = [set() for i in range(n)]
    for u, v in E:
        assert u != v and v not in G[u]
        G[u].add(v)
        G[v].add(u)
    return G


def girth(G):
    best = inf
    for root in range(len(G)):
        q = deque([root])
        L = {root: 0}
        parent = {root: None}
        while q:
            a = q.popleft()
            for b in G[a]:
                if b not in L:
                    L[b] = L[a] + 1
                    parent[b] = a
                    q.append(b)
                elif b != parent[a]:
                    best = min(best, L[a] + L[b] + 1)
    return best


def flow(n, E, sources, sinks):
    s = n
    t = n + 1
    cap = [Counter() for _ in range(n + 2)]
    for a, b in E:
        cap[a][b] += 1
        cap[b][a] += 1
    for a in sources:
        cap[s][a] += 1
    for b in sinks:
        cap[b][t] += 1
    value = 0
    while True:
        par = {s: None}
        q = deque([s])
        while q and t not in par:
            a = q.popleft()
            for b, c in cap[a].items():
                if c > 0 and b not in par:
                    par[b] = a
                    q.append(b)
        if t not in par:
            return value
        value += 1
        b = t
        while b != s:
            a = par[b]
            cap[a][b] -= 1
            cap[b][a] += 1
            b = a


def validate(n, E, d):
    G = network(n, E)
    assert all(len(x) == d for x in G) and girth(G) == 6
    P = sorted(x - 1 for x in G[0])
    H = [(a - 1, b - 1) for a, b in E if a and b]
    k = n - 1
    assert min(flow(k, H, [0] * d, [i] * d) for i in range(1, k)) >= max(3, d // 2)
    trials = 0
    for incoming in combinations(P, d // 2):
        rest = set(P) - set(incoming)
        assert flow(k, H, incoming, rest) == d // 2
        trials += 1
    print("degree", d, "plug size", k, "balanced assignments", trials)
    # Replace every original vertex for these two examples.
    for m, F in [(1, [(0, 0)] * (d // 2)), (2, [(0, 1)] * d)]:
        # Each list of ends must retain its own vertex label.
        ends = [iter([i * k + a for a in P]) for i in range(m)]
        C = [(a + i * k, b + i * k) for i in range(m) for a, b in H]
        C.extend((next(ends[i]), next(ends[j])) for i, j in F)
        Z = network(k * m, C)
        assert all(len(x) == d for x in Z) and girth(Z) >= 5
        assert min(flow(k * m, C, [0] * 4, [i] * 4) for i in range(1, k * m)) == 4
        print("vertices", k * m, "girth", girth(Z), "cut >= 4")


if __name__ == "__main__":
    for p in (3, 5):
        validate(*plane(p), p + 1)
