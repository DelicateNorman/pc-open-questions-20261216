"""Test the one-vertex projection with exact, strongly correlated cavity examples."""

from fractions import Fraction as Q
from itertools import product
from math import prod, comb
from verify import T


def check(D, b, kind):
    signs = list(product([-1, 1], repeat=D))

    def weight(v):
        if kind == 0:
            return 1
        if kind == 1:
            return int(abs(sum(v)) == D)
        if kind == 2:
            return int(abs(sum(v)) == D % 2)
        if kind == 3:
            return prod(b + (-1 if i == 0 else 1) * v[i] * v[i - 1] for i in range(D))
        raise ValueError(kind)

    law = [(v, weight(v)) for v in signs if weight(v)]
    total = sum(p for v, p in law)
    # beta=atanh(1/b)>1/b. Use 1/b to upper-bound the projection coefficient.
    M = Q(0)
    for i in range(D - 1):
        u = Q((2 * i - D + 2) ** 2, b * b)
        M += Q(comb(D - 2, i), 2 ** (D - 2)) / (T - 1 / (1 + u + u * u / 3))
    q = T - 1 / M
    assert 0 < q <= 1
    vectors = []
    for eps in signs:
        col = [p * prod(b + a * z for a, z in zip(eps, v)) for v, p in law]
        vectors.append((col, sum(col)))
    tests = 0
    for k in range(1, D + 1, 2):
        obs = [prod(v[:k]) for v, p in law]
        measured = (
            sum(
                Q(sum(u * y for u, y in zip(col, obs)), den) ** 2
                for col, den in vectors
            )
            / 2**D
        )
        mass = [0] * (D + 1)
        for mask in range(1, 1 << D):
            j = mask.bit_count()
            if j % 2 == 0:
                continue
            moment = sum(
                p * t * prod(v[i] for i in range(D) if mask >> i & 1)
                for (v, p), t in zip(law, obs)
            )
            mass[j] += b ** (2 * (D - j)) * moment**2
        normal = total**2 * (b * b - 1) ** D
        assert measured <= Q(sum(mass), normal)
        assert measured <= (q * mass[1] + T * sum(mass[3:])) / normal
        tests += 1
    return tests


if __name__ == "__main__":
    count = sum(
        check(d, b, k) for d in range(2, 8) for b in (2, 3, 5, 10) for k in range(4)
    )
    print("exact tests with product, locked, balanced and frustrated ring laws:", count)
