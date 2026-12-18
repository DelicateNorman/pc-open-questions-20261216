"""Negative certificates, detailed balance and exact mean cross-checks."""

import json
from copy import deepcopy
from fractions import Fraction as F
from itertools import product
from math import factorial, comb
from pathlib import Path
from verify import verify


def controls():
    path = Path(__file__).with_name("benchmark.json")
    original = path.read_text()
    verify(original)
    base = json.loads(original)
    bad = ["{", original.replace('"rows":', '"rows":[], "rows":')]
    for k in base:
        b = deepcopy(base)
        del b[k]
        bad.append(json.dumps(b))
    for k in base["full"]:
        b = deepcopy(base)
        b["full"][k] += 1
        bad.append(json.dumps(b))
    for d, j in product(range(3), range(5)):
        b = deepcopy(base)
        b["rows"][d][j] = True if j == 0 else "0"
        bad.append(json.dumps(b))
    b = deepcopy(base)
    b["rows"][0][3] = "19/675"
    b["rows"][0][4] = "34/405"
    bad.append(json.dumps(b))
    for t in bad:
        try:
            verify(t)
        except ValueError:
            continue
        raise RuntimeError("accepted a bad record")
    print("rejected", len(bad))


def flow(s, t):
    mu = 1
    p = F(1)
    for site in set(s):
        n = s.count(site)
        a = sum(u == site and v == site + 1 for u, v in zip(s, t))
        mu *= factorial(n + 1)
        p /= (n + 1) * comb(n, a)
    return p, mu * p


def balance():
    total = 0
    for n in range(1, 6):
        for s in product((0, 2, 4), repeat=n):
            mass = 0
            for moves in product((-1, 1), repeat=n):
                t = tuple(u + m for u, m in zip(s, moves))
                p, h = flow(s, t)
                assert h == flow(t, s)[1]
                mass += p
                total += 1
            assert mass == 1
    print("balanced", total)


def generating(N):
    # Check G(z)=z/[u^3(2+u)]=z(2/u^3-1/u^2)/(3+z)
    # by evolving unnormalized integer weights, denominator 12^m.
    w = [1]
    last = F(0)
    for m in range(1, N + 1):
        n = [0] * (m + 1)
        n[:2] = [8 * w[0], 4 * w[0]]
        for i, c in enumerate(w[1:], 1):
            n[i - 1] += 3 * c
            n[i] += 6 * c
            n[i + 1] += 3 * c
        w = n
        mu = F(sum(i * c for i, c in enumerate(w)), 12**m)
        h = m - 1
        assert 3 * mu + last == 2 * (2 * h + 1) * F(comb(2 * h, h), 4**h) - 1
        last = mu
    print("coefficients", N)


if __name__ == "__main__":
    controls()
    balance()
    generating(256)
