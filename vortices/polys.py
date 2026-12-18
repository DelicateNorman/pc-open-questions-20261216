"""Polynomial observables for the centered four-vortex coordinates."""

from collections import defaultdict
from itertools import permutations
from functools import lru_cache
from math import factorial as fac, prod, comb
from fractions import Fraction as Q


def triple(n):
    for i in range(n + 1):
        for j in range(n + 1 - i):
            yield (i, j, n - i - j)


def orbit(v):
    return sorted(
        set(
            tuple(v[j] for j in p) + tuple(v[j + 3] for j in p)
            for p in permutations(range(3))
        )
    )


def basis(m, b):
    for u in triple(m + b):
        for v in triple(b):
            if any((x + y) % 2 != m % 2 for x, y in zip(u, v)):
                continue
            key = u + v
            if key == orbit(key)[0]:
                yield key


def parity(p):
    return (-1) ** sum(x > y for i, x in enumerate(p) for y in p[i + 1 :])


def hamiltonian():
    return {
        tuple(2 * i for i in x + y): parity(x) * parity(y)
        for x in permutations(range(3))
        for y in permutations(range(3))
    }


def column(v):
    out = defaultdict(int)
    for u in orbit(v):
        for h, c in hamiltonian().items():
            for i in range(3):
                d = c * (u[i] * h[i + 3] - u[i + 3] * h[i])
                if d:
                    w = [a + b for a, b in zip(u, h)]
                    w[i] -= 1
                    w[i + 3] -= 1
                    out[tuple(w)] += d
    return {w: d for w, d in out.items() if d}


def groups(p):
    g = defaultdict(list)
    for u, c in p.items():
        g[tuple(u[i] - u[i + 3] for i in range(3))].append((u, c))
    return g


def inner(g, h):
    acc = 0
    for k, terms in g.items():
        for u, c in terms:
            for v, d in h.get(k, ()):
                w = [u[i] + v[i + 3] for i in range(3)]
                acc += 2 * c * d * prod(fac(x) for x in w)
    u = next(iter(g.values()))[0][0]
    v = next(iter(h.values()))[0][0]
    return Q(acc, fac(2 + sum(u[:3]) + sum(v[3:])))


@lru_cache(None)
def mixed(u):
    a, b, c, d, e, f = u
    if c != f:
        return Q(0)
    assert a + b == d + e + 2

    # x=(v+u)/sqrt2,y=(v-u)/sqrt2
    def coef(x, y, j):
        return sum(
            (-1) ** k * comb(y, k) * comb(x, j - k)
            for k in range(max(0, j - x), min(j, y) + 1)
        )

    return Q(
        2
        * fac(c)
        * sum(
            coef(a, b, j + 2) * coef(d, e, j) * fac(j + 1) * fac(d + e - j)
            for j in range(d + e + 1)
        ),
        2 ** (d + e + 1) * fac(d + e + f + 3),
    )


def cross(p):
    return 3 * sum(c * mixed(u) for u, c in p.items())  # bare = half of six phases
