"""Exact infinite-temperature moments of the infinite chain by closed Pauli walks."""

from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import permutations
from math import prod


# I, X, Y, Z as 0,1,2,3: xor gives the label of a product.
def phase(a, b):
    if not a or not b or a == b:
        return 0
    return 1 if b == a % 3 + 1 else -1


@cache
def moves(s):
    # Apply [H,.]/i. The field is 1, each directed ZX term -2^(-d)/2.
    k = len(s)
    out = []
    for j, b in enumerate(s):
        if p := phase(1, b):
            t = list(s)
            t[j] ^= 1
            out.append((tuple(t), None, 2 * p))
    for i in range(k + 1):
        for j in range(k + 1):
            if i == j:
                continue
            t = list(s) + [0]
            p = phase(3, t[i]) + phase(1, t[j])
            if abs(p) != 1:
                continue
            t[i] ^= 3
            t[j] ^= 1
            if max(i, j) < k:
                t.pop()
            out.append((tuple(t), tuple(sorted((i, j))), -p))
    return out


@cache
def embeddings(k, edges):
    # Root at zero, the other distinct sites may be on either side.
    z = Q()
    for order in permutations(range(k)):
        pos = [order.index(i) for i in range(k)]
        w = [0] * (k - 1)
        for a, b in edges:
            for j in range(min(pos[a], pos[b]), max(pos[a], pos[b])):
                w[j] += 1
        assert all(w)
        z += Q(1, prod((1 << i) - 1 for i in w))
    return z


def moment(n):
    cur = {((1,), ()): 1}
    for step in range(2 * n):
        new = defaultdict(int)
        for (s, edges), v in cur.items():
            if not v:
                continue
            for t, e, c in moves(s):
                if len(t) > n + 1:
                    continue
                # Every differing label needs changing; two-site steps can
                # remove at most one nonidentity outside the origin.
                if len(t) - 1 - t[1:].count(0) > 2 * n - step - 1:
                    continue
                q = edges if e is None else tuple(sorted(edges + (e,)))
                new[t, q] += v * c
        cur = new
    z = Q()
    for (s, edges), v in cur.items():
        if s == (1,) + (0,) * (len(s) - 1):
            z += v * embeddings(len(s), edges)
    return (-1) ** n * z


if __name__ == "__main__":
    for n in range(1, 5):
        print(n, moment(n), flush=True)
