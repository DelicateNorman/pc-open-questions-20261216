"""Switching upper bound: compare two-state DP to exhaustive paths and exact moments."""

from itertools import product
from collections import Counter


def brute(y, c):
    best = 0
    for z in product([0, 1], repeat=len(y)):
        v = (0,) + z + (0,)
        q = sum(a * b for a, b in zip(y, z)) - c * sum(a != b for a, b in zip(v[1:], v))
        best = max(q, best)
    return best


def run(y, c):
    u, d = 0, -c
    for v in y:
        u += max(0, d - c)
        d = v + min(c, max(-c, d))
    return u + max(0, d - c)


if __name__ == "__main__":
    tests = 0
    for c in (1, 2, 3, 5):
        for n in range(1, 6):
            for y in product([-2, 0, 2], repeat=n):
                assert brute(y, c) == run(y, c)
                tests += 1
        # Counts for all sequences of differences of two independent signs.
        hist = Counter({(0, -c): 1})
        for n in range(1, 25):
            new = Counter()
            for (u, v), count in hist.items():
                for a, b in product([-1, 1], repeat=2):
                    new[max(u, v - c), max(v, u - c) + a - b] += count
            hist = new
            val = sum(max(u, v - c) * count for (u, v), count in hist.items())
            assert sum(hist.values()) == 4**n
            assert 4 * c * val <= 4**n * n * 2
        print("penalty", c, "expected optimum for 24", val / 4**24, "bound", 12 / c)
    print("exhaustive tests", tests)
