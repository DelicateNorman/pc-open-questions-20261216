"""Direct integration of T or T^2 through the layers; no phase decomposition."""

from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb


@lru_cache(None)
def haar(rows, bars):
    """All input bitstrings and their U(2) weights for one output monomial."""
    n = len(rows)
    if sorted(rows) != sorted(bars):
        return ()
    out = []
    for a in product(range(2), repeat=n):
        for b in product(range(2), repeat=n):
            if sum(a) != sum(b):
                continue
            pairs = list(zip(rows, a)) + list(zip(bars, b))
            h = sum(i == j for i, j in pairs)
            assert h % 2 == 0
            sign = (-1) ** pairs.count((1, 0))
            out.append((a, b, F(sign, (n + 1) * comb(n, h // 2))))
    return tuple(out)


def canonical(sites):
    pairs = sorted(tuple(sorted(t)) for t in zip(sites[::2], sites[1::2]))
    return tuple(i for t in pairs for i in t)


def both(a, b):
    # The expectation is real by conjugation symmetry of all Haar gates.
    return tuple(sorted((canonical(a), canonical(b))))


def previous(a, b, layer):
    gates = {}
    for which, word in enumerate((a, b)):
        for j, site in enumerate(word):
            x = site - ((site - layer) % 2)
            gates.setdefault(x, ([], []))[which].append((j, site - x))
    opts = []
    for plain, r in gates.values():
        opts.append(haar(tuple(v for _, v in plain), tuple(v for _, v in r)))
    sums = {}
    for choices in product(*opts):
        p, q = [0] * len(a), [0] * len(b)
        coeff = F(1)
        for (x, (plain, r)), (u, v, c) in zip(gates.items(), choices):
            for (j, _), bit in zip(plain, u):
                p[j] = x + bit
            for (j, _), bit in zip(r, v):
                q[j] = x + bit
            coeff *= c
        key = both(p, q)
        sums[key] = sums.get(key, 0) + coeff
    return sums


def integral(a, b, layer):
    shift = 2 * (min(a) // 2)
    return moment(tuple(x - shift for x in a), tuple(x - shift for x in b), layer)


@lru_cache(None)
def moment(a, b, layer):
    if layer == 0:
        return F(all(x == y for word in (a, b) for x, y in zip(word[::2], word[1::2])))
    return sum(
        (
            weight * integral(p, q, layer - 1)
            for (p, q), weight in previous(a, b, layer).items()
            if weight
        ),
        F(0),
    )


def exact(d):
    layers = 2 * d
    entries = [
        (i, j) for i in range(1 - 2 * layers, 1) for j in range(1, i + 2 * layers + 1)
    ]
    mean = sum(integral(e, e, layers) for e in entries)
    second = sum(
        integral(w, w, layers)
        for e, f in product(entries, repeat=2)
        for w in [canonical(e + f)]
    )
    return mean, second, second - mean**2


if __name__ == "__main__":
    for d in range(1, 4):
        print(d, *exact(d), flush=True)
