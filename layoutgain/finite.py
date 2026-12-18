"""Exact small-square clean optima and the finite right derivative; standard library."""

from itertools import permutations, product
from math import isqrt
from fractions import Fraction
from collections import Counter

SCALE = 10**18
BASIS = (1, 2, 3, 5, 6, 7)
RAD = [isqrt(i * SCALE * SCALE) for i in BASIS]
FACTORS = {
    d: next((j, a) for j, b in enumerate(BASIS) for a in range(1, 3) if a * a * b == d)
    for d in range(1, 9)
}


def bounds(coeffs):
    t = sum(c * r for c, r in zip(coeffs, RAD))
    return t + sum(min(c, 0) for c in coeffs), t + sum(max(c, 0) for c in coeffs)


def collect(dist, signs):
    out = [0] * len(BASIS)
    for length, s in zip(dist, signs):
        j, a = FACTORS[length]
        out[j] += s * a
    return tuple(out)


def smallest(keys):
    # Distinct coefficient vectors must be separated by these exact enclosures.
    scores = sorted((bounds(k), k) for k in keys)
    if len(scores) > 1:
        assert scores[0][0][1] < scores[1][0][0]
    return scores[0][1]


def exact(L):
    assert L in (2, 3)
    n = L * L
    edges = [
        (i, j)
        for i in range(n)
        for j in range(i + 1, n)
        if abs(i // L - j // L) + abs(i % L - j % L) == 1
    ]
    m = len(edges)
    hist = Counter()
    best = {}
    ones = (1,) * m
    # Keep a bucket of representatives with each radical sum.
    for p in permutations(range(n)):
        lengths = tuple(abs(p[i] - p[j]) for i, j in edges)
        k = collect(lengths, ones)
        hist[k] += 1
        if k not in best:
            best[k] = set()
        best[k].add(lengths)
    clean = smallest(hist)
    nxt = smallest(hist.keys() - {clean})
    high = bounds(clean)[1]
    low = bounds(nxt)[0]
    assert 201 * high < 199 * low  # excludes all other orderings through disorder 1/200
    slopes = Counter()
    for s in product((-1, 1), repeat=m):
        slopes[smallest({collect(v, s) for v in best[clean]})] += 1
    gain = tuple(
        -sum(a[i] * count for a, count in slopes.items()) for i in range(len(BASIS))
    )
    left, right = bounds(gain)
    assert left > 0
    lower = Fraction(left, high * (1 << m))
    upper = Fraction(right, bounds(clean)[0] * (1 << m))
    print(
        L,
        "layouts",
        sum(hist.values()),
        "clean minimizers",
        hist[clean],
        "distinct edge vectors",
        len(best[clean]),
    )
    print(
        "clean", clean, "next", nxt, "unnormalized gain numerator", gain, "over", 1 << m
    )
    print("derivative in units of 1e-10", int(lower * 10**10), int(upper * 10**10) + 1)
    return best[clean], gain


if __name__ == "__main__":
    for L in (2, 3):
        exact(L)
