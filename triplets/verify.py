"""Finite test for tripartite binary triplet-source networks."""

import sys
import json
from functools import cache


def require(b):
    if not b:
        raise ValueError("invalid input or incorrect claim")


def network(d):
    require(type(d) is dict and set(d) == {"labels"})
    h = d["labels"]
    require(type(h) is list and len(h) > 0 and type(h[0]) is list)
    m = len(h[0])
    require(1 <= m <= 14 and len(h) <= m)
    for M in h:
        require(type(M) is list and len(M) == m)
        for e in M:
            require(type(e) is list and len(e) == 3 and all(type(i) is int for i in e))
        require(all(sorted(A) == list(range(m)) for A in zip(*M)))
    E = [tuple(e) for M in h for e in M]
    require(len(set(E)) == len(E))
    return h, m, E


def counts(m, E, j):
    # Part j may have one duplicate. The other two parts must be exact.
    options = [[] for _ in range(m)]
    for e in E:
        a, b, c = (e[(j + k) % 3] for k in (1, 2, 0))
        options[a].append((1 << b, 1 << c))

    @cache
    def solve(B, C):
        i = B.bit_count()
        if i - C.bit_count() > 1:
            return (0, 0)
        if i == m:
            return (1, 0) if C.bit_count() == m else (0, 1)
        u = v = 0
        for b, c in options[i]:
            if not b & B:
                x, y = solve(B | b, C | c)
                u += x
                v += y
        return u, v

    result = solve(0, 0)
    solve.cache_clear()
    return result


def profile(d):
    h, m, E = network(d)
    signatures = [counts(m, E, j) for j in range(3)]
    perfect = signatures[0][0]
    require(all(z == perfect for z, _ in signatures))
    return perfect, [u for _, u in signatures]


def verify(d):
    h, m, E = network(d)
    for j in range(3):
        require(len({e[:j] + e[j + 1 :] for e in E}) == len(E))
    require(profile(d) == (len(h), [0, 0, 0]))
    return m, len(h)


def unique(fields):
    out = dict(fields)
    require(len(out) == len(fields))
    return out


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf8") as f:
        data = json.load(f, object_pairs_hook=unique)
    print("verified (part size, dimension)", verify(data))
