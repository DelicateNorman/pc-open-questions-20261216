"""Independent small pseudograph tests for exact counts and two-edge cuts."""

from itertools import combinations_with_replacement, product, permutations
from fractions import Fraction as F
from functools import lru_cache
from math import prod
from collections import Counter
from verify import values, degrees, orientations, logbounds


def graphs(seq):
    def remaining(i, d):
        if i == len(d):
            yield ()
            return
        for k in range(d[i] // 2 + 1):
            for targets in combinations_with_replacement(
                range(i + 1, len(d)), d[i] - 2 * k
            ):
                e = list(d)
                for j in targets:
                    e[j] -= 1
                if min(e) < 0:
                    continue
                for rest in remaining(i + 1, e):
                    yield ((i, i),) * k + tuple((i, j) for j in targets) + rest

    yield from remaining(0, list(seq))


def by_signs(n, edges):
    # Each incidence can be the tail, including both choices on a loop.
    target = tuple(v // 2 for v in degrees(n, edges))
    total = 0
    for tails in product(*edges):
        if all(tails.count(i) == c for i, c in enumerate(target)):
            total += 1
    return total


def direct_cycles(n, E):
    cnt = Counter(tuple(sorted(e)) for e in E)
    for a, m in cnt.items():
        if a[0] == a[1]:
            yield a[:1], m
        elif m > 1:
            yield a, m * (m - 1) // 2
    for k in range(3, n + 1):
        for path in permutations(range(n), k):
            if path[0] == min(path) and path[1] < path[-1]:
                w = prod(
                    cnt[min(a, b), max(a, b)] for a, b in zip(path, path[1:] + path[:1])
                )
                if w:
                    yield path, w


@lru_cache(None)
def data(n, E):
    ratio, weights = values(n, E)
    return ratio, sum(weights.values())


def capped(S, E, cross, d):
    verts = sorted(S)
    edges = [(verts.index(a), verts.index(b)) for a, b in E if a in S and b in S]
    x, y = sorted(verts.index(v) for e in cross for v in e if v in S)
    before = F(0)
    for c, m in direct_cycles(len(S), edges):
        before += F(m, (d - 1) ** len(c))
    ratio, after = data(len(S), tuple(edges + [(x, y)]))
    u = after - before
    assert 0 <= u <= F(1, d - 1)
    return ratio, after, u


def test(n, E):
    d = degrees(n, E)
    R, W = values(n, E)
    assert by_signs(n, E) == orientations(n, E)
    ref = Counter()
    for c, m in direct_cycles(n, E):
        ref[max(d[i] for i in c)] += F(m, prod(d[i] - 1 for i in c))
    assert W == ref
    # The lower inequality is exact for degree-two unions. For the remaining
    # profiles check the two sides by separate rational logarithm brackets.
    if set(d) == {2}:
        assert R == 2 ** W[2]
    else:
        assert logbounds(R)[0] >= sum(
            (k - 1) * logbounds(F(k, k - 1))[1] * v for k, v in W.items()
        )
    tried = 0
    if len(set(d)) == 1 and d[0] >= 4:
        for bits in range(1, (1 << n) - 1, 2):
            S = {i for i in range(n) if bits >> i & 1}
            cross = [e for e in E if (e[0] in S) != (e[1] in S)]
            if len(cross) != 2:
                continue
            r1, w1, u = capped(S, E, cross, d[0])
            r2, w2, v = capped(set(range(n)) - S, E, cross, d[0])
            assert R * 2 == r1 * r2
            assert sum(W.values()) == w1 + w2 - u - v + u * v
            tried += 1
    return tried


if __name__ == "__main__":
    seqs = [(4,) * j for j in range(1, 6)] + [
        (6,) * 3,
        (2,) * 5,
        (2, 4, 4),
        (2, 2, 4, 6),
        (2, 4, 6, 6),
    ]
    total = cuts = 0
    for seq in seqs:
        a = b = 0
        for E in graphs(seq):
            assert tuple(degrees(len(seq), E)) == seq
            b += test(len(seq), E)
            a += 1
        print(seq, a, b, flush=True)
        total += a
        cuts += b
    print("graphs", total, "two-edge cuts", cuts)
