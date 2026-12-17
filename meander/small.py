"""Test the geometric reductions on every ordered pair, without a Markov update."""

from itertools import product, accumulate
from verify import witness_counts


def faces(s, parity):
    w = [0] + list(accumulate(s))
    vertices = list(range(parity, len(w), 2))
    edges = [1 << k for k in range(len(vertices))]
    left = right = wl = wr = 0
    for k, i in enumerate(vertices):
        if all(w[j] > w[i] for j in range(i)):
            left |= 1 << k
        if all(w[j] > w[i] for j in range(i + 1, len(w))):
            right |= 1 << k
        if min(w[: i + 1]) == w[i]:
            wl |= 1 << k
        if min(w[i:]) == w[i]:
            wr |= 1 << k
        for r in range(k):
            j = vertices[r]
            if w[j] == w[i] and min(w[j + 1 : i]) > w[i]:
                edges[k] |= 1 << r
                edges[r] |= 1 << k
    return left, right, edges, wl, wr


def crossed(u, v):
    left, right, edges, col, row = u
    lo, ro, other, wlo, wro = v
    reach = [a | b for a, b in zip(edges, other)]
    for i, H in enumerate(reach):
        for j, G in enumerate(reach):
            if G >> i & 1:
                reach[j] |= H

    def path(a, b):
        return any((a >> i) & 1 and g & b for i, g in enumerate(reach))

    return path(left, ro), path(lo, right), bool(col & wro), bool(row & wlo)


def ports(s):
    stack = []
    adj = [-1] * len(s)
    for i, d in enumerate(s):
        if d > 0:
            stack.append(i)
        elif stack:
            j = stack.pop()
            adj[i] = j
            adj[j] = i
    return tuple(adj)


def gaps(U, V):
    T = [i for i, x in enumerate(U) if x == -1]
    B = [i for i, x in enumerate(V) if x == -1]
    a = [0]
    b = [0]
    for i, c in enumerate(T):
        while V[c] != -1:
            c = V[c]
            if U[c] == -1:
                break
            c = U[c]
        else:
            a.append(i + 1)
            b.append(B.index(c) + 1)
    assert b == sorted(b)
    a.append(len(T) + 1)
    b.append(len(B) + 1)
    return [(x - u, y - v) for x, u, y, v in zip(a[1:], a, b[1:], b)]


def slot(U, V, i):
    # Number of surviving top-to-bottom strands among the first i top legs.
    offs = 0
    for x, y in gaps(U, V):
        if i < x:
            return offs
        i -= x
        offs += 1
    raise AssertionError("out of range")


def record(s):
    w = [0] + list(accumulate(s))
    # The number of unmatched downs is minus the walk minimum.
    return ports(s), -min(w), faces(s, 0), faces(s, 1)


def test(n, expected):
    words = [record(s) for s in product((-1, 1), repeat=2 * n - 1)]
    marks = tie = both = 0
    for u, i, green, orange in words:
        for v, j, other, alt in words:
            a, b, h, g = crossed(green, other)
            c, d, h1, g1 = crossed(orange, alt)
            assert a != d and b != c
            assert (not h or a) and (not h1 or c)
            assert (not g or b) and (not g1 or d)
            assert not ((h and h1) and (a and b))
            p, q = slot(u, v, i), slot(v, u, j)
            assert a == (p > q or (p == q and p % 2 == 0))
            assert b == (q > p or (p == q and p % 2 == 0))
            marks += h and h1
            tie += p == q
            both += a and b
    assert marks == expected and tie == 2 * both and 2 * marks + tie <= len(words) ** 2
    print(n, len(words) ** 2, marks, tie, both, flush=True)


for n, expected in enumerate(witness_counts(5), 1):
    test(n, expected)
