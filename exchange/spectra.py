"""Independent character and tensor-sum checks of whole spectra."""

from collections import defaultdict, Counter
from itertools import permutations
from math import factorial
from random import Random
from sympy import eye, Symbol, Poly
from verify import dim, sector, dom, remove, cache
from strips import parts, cost

x = Symbol("x")
rng = Random(10669)


def cycles(g):
    used = set()
    lengths = []
    for u in range(len(g)):
        if u not in used:
            k = 0
            while u not in used:
                used.add(u)
                u = g[u]
                k += 1
            lengths.append(k)
    return tuple(sorted(lengths))


@cache
def assign(c, slots):
    if not c:
        return int(not any(slots))
    total = 0
    for j, v in enumerate(slots):
        if v >= c[0]:
            a = list(slots)
            a[j] -= c[0]
            total += assign(c[1:], tuple(sorted(a)))
    return total


@cache
def char(a, c):
    # Frobenius character formula, independent of tableaux and swaps.
    q = 0
    for p in permutations(range(len(a))):
        sizes = [m - i + p[i] for i, m in enumerate(a)]
        if min(sizes) < 0:
            continue
        sign = (-1) ** sum(y > z for i, y in enumerate(p) for z in p[i + 1 :])
        q += sign * assign(c, tuple(sorted(sizes)))
    return q


def powers(n, edges, k):
    coeff = {tuple(range(n)): 1}
    totals = []
    for _ in range(k):
        out = defaultdict(int)
        for g, a in coeff.items():
            for i, j, w in edges:
                f = list(g)
                f[i], f[j] = f[j], f[i]
                out[g] += a * w
                out[tuple(f)] -= a * w
        coeff = out
        row = Counter()
        for g, a in coeff.items():
            row[cycles(g)] += a
        totals.append(row)
    return totals


def from_traces(a, rows):
    traces = [0] + [sum(v * char(a, c) for c, v in row.items()) for row in rows]
    coeff = [1]
    for j in range(1, dim(a) + 1):
        w = -sum(coeff[j - k] * traces[k] for k in range(1, j + 1))
        assert w % j == 0
        coeff.append(w // j)
    return Poly.from_list(coeff, x)


def cp(a, edges):
    return Poly(sector(a, edges).charpoly(x).as_expr(), x)


def via_pair(a, old, w, v):
    links = set()
    for u, i, s in remove(a):
        for b, j, t in remove(u):
            if s != t:
                links.add((b, 0))
            if i != j:
                links.add((b, 2))
    poly = Poly(1, x)
    for b, r in links:
        h = w * (cost(a) - cost(b) - r) + v * r
        poly *= cp(b, old).shift(-h)
    return poly


def joins(p, q, g, h, w):
    # Spins in doubled units, ascending.
    def sectors(k):
        return [(k - i, i) if i else (k,) for i in range(k // 2 + 1)]

    f = (
        g
        + [(p + i, p + j, u) for i, j, u in h]
        + [(i, p + j, w) for i in range(p) for j in range(q)]
    )
    number = 0
    for a in sectors(p + q):
        S = 2 * a[0] - p - q
        prod = Poly(1, x)
        for b in sectors(p):
            s = 2 * b[0] - p
            for d in sectors(q):
                t = 2 * d[0] - q
                if abs(s - t) <= S <= s + t:
                    m = sector(b, g)
                    n = sector(d, h)
                    shift = 2 * p * q + s * (s + 2) + t * (t + 2) - S * (S + 2)
                    assert shift % 4 == 0
                    from sympy import kronecker_product as kron

                    L = kron(m, eye(n.rows)) + kron(eye(m.rows), n)
                    prod *= Poly(L.charpoly(x).as_expr(), x).shift(-w * (shift // 4))
        assert cp(a, f) == prod
        number += 1
    return number


if __name__ == "__main__":
    shape_count = 0
    for n in range(3, 7):
        shapes = list(parts(n))
        for w, v in [(0, 2), (3, 0), (4, 1), (1, 5)]:
            old = [
                (i, j, rng.randrange(7))
                for i in range(n - 2)
                for j in range(i + 1, n - 2)
            ]
            edges = (
                old
                + [(n - 2, n - 1, v)]
                + [(i, j, w) for i in range(n - 2) for j in (n - 2, n - 1)]
            )
            rows = powers(n, edges, max(map(dim, shapes)))
            for a in shapes:
                poly = from_traces(a, rows)
                assert poly == cp(a, edges) == via_pair(a, old, w, v)
                shape_count += 1
    print("three characteristic polynomials agree in", shape_count, "sectors")
    print(
        "joined spin sectors",
        sum(
            joins(3, 4, [(0, 1, 3), (0, 2, 1)], [(0, 1, 2), (2, 3, 5)], w)
            for w in (0, 1, 4)
        ),
    )
