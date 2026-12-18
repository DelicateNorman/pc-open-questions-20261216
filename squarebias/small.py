"""Tiny tori, including cutoffs where one side of the target is empty."""

from math import factorial
from fractions import Fraction as F
from functools import cache


def indices(x):
    while x:
        yield (x & -x).bit_length() - 1
        x &= x - 1


def compare(side):
    n = side * side
    V = 2**n - 1

    def bit(i, j):
        return 1 << ((i % side) * side + j % side)

    adj = [
        bit(i, j) | bit(i + 1, j) | bit(i - 1, j) | bit(i, j + 1) | bit(i, j - 1)
        for i in range(side)
        for j in range(side)
    ]

    def covered(x):
        s = 0
        for i in indices(x):
            s |= adj[i]
        return s

    even = sum(bit(i, j) for i in range(side) for j in range(side) if (i + j) % 2 == 0)
    static = [0] * (n // 2 + 1)
    terminals = []
    s = even
    while True:
        t = s | (V & ~even & ~covered(s))
        if covered(t) == V:
            static[t.bit_count()] += 1
            terminals.append(t)
        if not s:
            break
        s = (s - 1) & even

    # Integer counts of priority permutations, including discarded neighbors.
    fac = list(map(factorial, range(n + 1)))

    @cache
    def orders(s):
        if not s:
            return (1,)
        m = s.bit_count()
        result = [0] * (m + 1)
        for i in [0] if s == V else indices(s):
            r = s & ~adj[i]
            mult = fac[m - 1] // fac[r.bit_count()] * (n if s == V else 1)
            for j, x in enumerate(orders(r)):
                result[j + 1] += x * mult
        assert sum(result) == fac[m]
        while not result[-1]:
            result.pop()
        return tuple(result)

    counts = orders(V)
    assert len(counts) == len(static)
    z = sum(static)
    probs = [F(x, fac[n]) for x in counts]
    print(side, z, orders.cache_info().currsize, "states", flush=True)
    for j in range(n // 2 + 1):
        assert (static[j] > 0) == (counts[j] > 0)
        cdf = F(sum(static[: j + 1]), z)
        greedy = sum(probs[: j + 1])
        if static[j]:
            print(j, static[j], float(greedy - cdf))
        if greedy > cdf:
            raise RuntimeError("tail reversal")
        if 0 < cdf < 1:
            assert greedy < cdf
    return adj, terminals, probs


def extra():
    adj, sets, probs = compare(4)
    all_sites = (1 << 16) - 1

    @cache
    def prefix(s):
        if not s:
            return F(1)
        result = F(0)
        for i in indices(s):
            prev = s ^ (1 << i)
            avail = all_sites
            for k in indices(prev):
                avail &= ~adj[k]
            result += prefix(prev) / avail.bit_count()
        return result

    ranks = [F(0)] * len(probs)
    for s in sets:
        p = prefix(s)
        ranks[s.bit_count()] += p
        m = s.bit_count()
        ds = [(a & s).bit_count() for i, a in enumerate(adj) if not s >> i & 1]
        assert sum(ds) == 4 * m
        top = F(1)
        for k in ds:
            top *= F(k, k + 4)
        assert p**4 <= top
        bound = F(1)
        for t in range(1, m + 1):
            x = F(t, m)
            bound /= 1 + sum(x ** (k - 1) for k in ds) / m
        assert p >= bound
    assert ranks == probs
    print("42 individual checks and all rank masses agree")


if __name__ == "__main__":
    extra()
    compare(6)
