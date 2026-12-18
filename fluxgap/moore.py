"""Moore trace samples, including the seven cosets, checked against direct contractions."""

from itertools import combinations
from math import isqrt
from verify import histogram
import json
import sys


def field(n):
    Q = 1 << n
    for g in range(Q + 3, 2 * Q, 2):
        powers = []
        x = 1
        while True:
            powers.append(x)
            x *= 2
            if x >= Q:
                x ^= g
            if x == 1:
                break
        if len(powers) == Q - 1:
            break
    else:
        raise ArithmeticError("no primitive generator")
    assert sorted(powers) == list(range(1, Q))
    logs = {x: i for i, x in enumerate(powers)}

    def trace(x):
        if not x:
            return 0
        y = 0
        for k in range(n):
            y ^= powers[(logs[x] << k) % (Q - 1)]
        assert y in [0, 1]
        return y

    tr = [trace(x) for x in range(Q)]
    return Q, g, powers, tr


def sample(n, j):
    Q, mod, P, T = field(n)
    q = 2**j

    def entry(i, h, k, r):
        return (
            sum(
                T[P[(r + a + b * q + c * q * q) % (Q - 1)]]
                for a, b, c in [
                    (i, h, k),
                    (i, k, h),
                    (k, i, h),
                    (h, i, k),
                    (h, k, i),
                    (k, h, i),
                ]
            )
            % 2
        )

    results = []
    for r in range(7 if n % 3 == 0 else 1):
        terms = [a for a in combinations(range(n), 3) if entry(*a, r)]
        hist = histogram(n, terms)
        R = Q + sum(count << k for k, count in enumerate(hist))
        assert not any(hist[k] for k in range(n + 1) if k not in (2, 4))
        assert sum(hist) == Q - 1
        results.append(dict(n=n, triples=terms, nullities=hist, rank=R))

        # Count the three target coefficients by the cyclic group of the field.
        e = q * q + q + 1
        images = [0] * Q
        for u in range(Q - 1):
            images[P[(e * u + r) % (Q - 1)]] += 1
        base = 2 * sum(
            images[P[(-i * (q + 1)) % (Q - 1)]] for i, x in enumerate(P) if T[x] == 0
        )
        assert R == 3 * Q - 2 + 3 * base
    shifts = [(obj["rank"] - 6 * Q + 8) // 3 for obj in results]
    assert sum(shifts) == 0
    if n % 3 == 0:
        assert sum(s * s for s in shifts) == 42 * Q
        assert min(shifts) <= -isqrt(Q)
    return mod, results


if __name__ == "__main__":
    output = []
    for n, j in [(4, 1), (6, 1), (8, 1), (8, 3), (10, 1), (12, 1), (12, 5)]:
        mod, data = sample(n, j)
        print(n, j, mod, [x["rank"] for x in data], file=sys.stderr)
        output.append(min(data, key=lambda x: x["rank"]))
    print(json.dumps(output, separators=(",", ":")))
