"""Check the conditional decorations, the two-block example and signed influences."""

from fractions import Fraction as F
from collections import Counter, defaultdict
from itertools import product, accumulate


def shape(s):
    W = [0] + list(accumulate(s))
    n = len(W) // 2
    L = R = 0
    edges = [1 << i for i in range(n)]
    for i in range(n):
        h = W[2 * i]
        if i == 0 or min(W[: 2 * i]) > h:
            L |= 1 << i
        if min(W[2 * i + 1 :]) > h:
            R |= 1 << i
        for j in range(2 * i + 1, len(W)):
            if W[j] <= h:
                if W[j] == h:
                    edges[i] |= 1 << (j // 2)
                    edges[j // 2] |= 1 << i
                break
    return L, R, tuple(edges)


def both(u, v):
    left, r, a = u
    x, y, b = v
    reach = [s | t for s, t in zip(a, b)]
    for i, c in enumerate(reach):
        for j, d in enumerate(reach):
            if d >> i & 1:
                reach[j] = d | c
    return (
        any((left >> i & 1) and w & y for i, w in enumerate(reach)),
        any((x >> i & 1) and w & r for i, w in enumerate(reach)),
    )


def dec(s):
    match = {}
    opens = []
    for i, d in enumerate(s):
        if d == 1:
            opens.append(i)
        elif opens:
            start = opens.pop()
            if start % 2 == 0:
                match[start // 2] = (i + 1) // 2
    n = (len(s) + 1) // 2
    outer = []
    j = 0
    while j < n:
        a = j
        while a in match:
            a = match[a]
        outer.append((j, a))
        j = a + 1
    return tuple(match.get(i, i) for i in range(n)), outer


def links(out):
    m = len(out)
    for mask in range(1 << (m - 1)):
        picks = [i for i in range(m - 1) if mask >> i & 1]
        for cut in range(len(picks) + 1):
            L = 1 + sum(1 << out[j + 1][0] for j in picks[:cut])
            R = sum(1 << out[j][1] for j in picks[cut:])
            yield L, R
            yield L, R | (1 << out[-1][1])


for n in range(1, 9):
    diag = defaultdict(set)
    for s in product([-1, 1], repeat=2 * n - 1):
        left, r, _ = shape(s)
        key, out = dec(s)
        diag[key].add((left, r))
    for key, z in diag.items():
        out = []
        j = 0
        while j < n:
            a = j
            while key[a] != a:
                a = key[a]
            out.append((j, a))
            j = a + 1
        assert z == set(links(out)), (n, key, z, set(links(out)))
    assert sum(map(len, diag.values())) == 2 ** (2 * n - 1)
    print(n, len(diag), sum(map(len, diag.values())))


def example():
    t = defaultdict(Counter)
    walks = list(map(shape, product((-1, 1), repeat=3)))
    for a, b in product(walks, repeat=2):
        labels = "".join("C" if w[2][0] & 2 else "S" for w in [a, b])
        t[labels][both(a, b)] += 1
    mix = F(0)
    for key, z in sorted(t.items()):
        n = sum(z.values())
        j = z[True, True]
        p = F(z[True, False] + j, n)
        q = F(z[False, True] + j, n)
        assert j <= n * p * q
        mix += n * p * q / 64
        print(key, n, p, q, F(j, n))
    assert mix == F(145, 576) and sum(z[True, True] for z in t.values()) == 14


example()
m = 7
words = [shape(s) for s in product((-1, 1), repeat=m)]
signs = Counter(
    int(both(words[i + 16], v)[0]) - int(both(u, v)[0])
    for i, u in enumerate(words)
    if not i & 16
    for v in words
)
assert signs[-1] == 520 and signs[1] == 8
print("upper step 3 at n=4:", dict(signs))
