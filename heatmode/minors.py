from flint import fmpz, fmpz_poly
from itertools import combinations
from math import factorial
from collections import defaultdict


def graph():
    G = {}
    for S in combinations(range(6), 3):
        edges = []
        for s in S:
            for t in [s - 1, s + 1 if s % 2 == 0 else -1, 5 if s == 0 else -1]:
                if t < 0 or t in S:
                    continue
                U = tuple(sorted(set(S) - {s} | {t}))
                if t == s - 1:
                    edges.append((U, 0, 1 if s % 2 else -1))
                elif t == s + 1:
                    edges.append((U, 1, 1))
                else:
                    edges.append((U, 2, 1))
        G[S] = edges
    return G


def coeff(deg, num, den):
    G = graph()
    prev = {((2, 3, 5), 0, 0): fmpz(1)}
    now = defaultdict(fmpz)
    end = {}
    fact = fmpz(factorial(deg))
    common = fact
    for n in range(deg + 1):
        nxt = defaultdict(fmpz)
        for (S, i, j), v in prev.items():
            if v == 0:
                continue
            if S == (0, 1, 4):
                end[i, j] = end.get((i, j), 0) + common * v
            for U, k, h in G[S]:
                if k == 0:
                    now[U, i, j] += h * v
                if k == 1:
                    now[U, i + 1, j] += v
                if k == 2:
                    now[U, i + 1, j + 1] += (den - num) * v
                    nxt[U, i + 1, j + 1] -= den * (n + 1) * v
        prev, now = now, nxt
        common //= n + 1
    assert end[0, 0] * 12 == fact
    return end


def shifted(coeffs):
    t = fmpz_poly(coeffs)(fmpz_poly([1, 1]))
    return [t[j] for j in range(len(coeffs))]


def bern(p, cut, d=1):
    # D^m P((C/D) x)
    m = len(p) - 1
    v = [p[i] * fmpz(cut) ** i * fmpz(d) ** (m - i) for i in range(m + 1)]
    return shifted(v[::-1])[::-1], shifted(v)


def signs(poly, degree, d, lo, hi, cut, test):
    # In these coefficients the variables are q and R/d.denominator.
    m = max(i for i, j in poly)
    h = max(j for i, j in poly)
    xs = lo / d.denominator
    fact = fmpz(factorial(degree))
    margin = 10**16
    c = {key: margin * v for key, v in poly.items()}
    c[0, 0] -= fact
    ys = [
        bern([c.get((i, j), 0) for j in range(h + 1)], xs.numerator, xs.denominator)[0]
        for i in range(m + 1)
    ]
    count = 0
    for p in zip(*ys):
        for side in bern(p, cut.numerator, cut.denominator):
            assert all(z > 0 for z in side), "stationary exclusion failed"
            count += len(side)
    y = hi / d.denominator

    def powers(z, n):
        return [
            fmpz(z.numerator) ** i * fmpz(z.denominator) ** (n - i)
            for i in range(n + 1)
        ]

    u, v = powers(test, m), powers(y, h)
    val = sum(z * u[i] * v[j] for (i, j), z in poly.items())
    assert margin * val < -fact * u[0] * v[0], "upper witness failed"
    return count
