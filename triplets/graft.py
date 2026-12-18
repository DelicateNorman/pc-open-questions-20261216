"""Construct the infinite family and check the exact graft obstruction on small examples."""

from collections import Counter
from itertools import combinations, product
from verify import profile, verify
import argparse
import json


def seed(m, S, lamb=1):
    return [
        [[a, (lamb * a + s) % m, (-(lamb + 1) * a - s) % m] for a in range(m)]
        for s in S
    ]


def components(H, S, v):
    # One separate number range per part. Guest paths are numbered first.
    q = len(S[0])
    internal = []
    inherited = []
    for M, N in zip(H, S, strict=True):
        (e,) = [a for a in N if a[0] == 0]
        internal.append([a for a in N if a[0] != 0])
        inherited.append(
            [
                [e[j] if x == v[j] else x + q - int(x > v[j]) for j, x in enumerate(f)]
                for f in M
            ]
        )
    return inherited, internal


def graft(H, S, v):
    R, inside_groups = components(H, S, v)
    return [r + k for r, k in zip(R, inside_groups)]


def slopes(p, slopes_used):
    return [
        [[a - 1, (a * slope) % p - 1, (-a * (slope + 1)) % p - 1] for a in range(1, p)]
        for slope in slopes_used
    ]


def family(m):
    # m = 5 + 9*x + 11*y. Choose y in [0,8] first.
    y = (5 * (m - 5)) % 9
    if m < 5 + 11 * y:
        raise ValueError("size unavailable in this family")
    x = (m - 5 - 11 * y) // 9
    G = seed(5, range(4))
    for p, L, k in [(11, [1, 2, 3, 7], x), (13, [1, 2, 3, 5], y)]:
        H = slopes(p, L)
        for _ in range(k):
            G = graft(H, G, [0, 0, p - 2])
    return G


def gate(H, S, v):
    m = len(H[0])
    q = len(S[0])
    R, inside_groups = components(H, S, v)
    orig = sum(H, [])
    inh = sum(R, [])
    inside = sum(inside_groups, [])
    need = {j: Counter(range(m)) + Counter([v[j]]) for j in [1, 2]}
    total = 0
    for idx in combinations(range(len(orig)), m + 1):
        if any(Counter(orig[i][j] for i in idx) != need[j] for j in [1, 2]):
            continue
        if len({orig[i][0] for i in idx}) != m:
            continue
        for es in combinations(inside, q - 2):
            if len({e[0] for e in es}) < q - 2:
                continue
            if all(
                len({inh[i][j] for i in idx} | {e[j] for e in es}) == m + q - 1
                for j in [1, 2]
            ):
                total += 1
    return total


def all_subsets(H):
    d = Counter()
    m = len(H[0])
    for E in combinations(sum(H, []), m):
        v = [m - len(set(part)) for part in zip(*E)]
        if sum(v) == 0:
            d[-1] += 1
        elif sum(v) == 1:
            d[v.index(1)] += 1
    return d[-1], [d[j] for j in range(3)]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--size", type=int)
    arg = parser.parse_args()
    if arg.size is not None:
        if arg.size < 1:
            parser.error("size must be positive")
        print(json.dumps({"labels": family(arg.size)}))
    else:
        S = seed(3, range(3))
        H = seed(5, range(3))
        for T in [S, H]:
            verify(dict(labels=T))
        for v in product(range(3), repeat=3):
            T = graft(S, S, v)
            assert gate(S, S, v) == 0
            assert all_subsets(T) == profile(dict(labels=T)) == (3, [0, 0, 0])
        print("All 27 order-three interfaces passed")

        for v in [(0, 0, 0), (0, 0, 1), (0, 1, 4), (0, 3, 2), (0, 0, 3)]:
            T = graft(H, S, v)
            bad = gate(H, S, v)
            assert all_subsets(T) == profile(dict(labels=T)) == (3, [bad, 0, 0])
            assert bad == int(v in [(0, 3, 2), (0, 0, 3)])
            print("5 + 3 interface", v, "defects", bad)
