"""Independently count opposite-parity contacts by packed power series."""

from gmpy2 import mpz, invert
from verify import witness_counts


def packed(h):
    # Ballot counts from a killed walk, not from binomial coefficients.
    width = 2 * h + 2
    modulus = mpz(1) << (width * (h + 1))
    p = [1]
    A = B = even = mpz(0)
    for j in range(h + 1):
        v = sum(p)
        A += mpz(v) << (width * j + j)
        term = mpz(v * v) << (width * j)
        B += term
        if not j % 2:
            even += term
        p = [a + b for a, b in zip([0] + p, p[1:] + [0, 0])]
    # Count a hit of either parity twice if and only if both are present.
    G = (A * A * (B - even) * invert(B * even, modulus)) % modulus
    return [int((G >> (width * j)) % (mpz(1) << width)) for j in range(1, h + 1, 2)]


if __name__ == "__main__":
    exact = packed(1473)
    assert all(0 <= a <= 1 << (4 * n - 2) for n, a in enumerate(exact, 1))
    bad = [i for i, z in enumerate(exact, 1) if z < (1 << (4 * i - 4))]
    print("contact shortfalls:", bad, flush=True)
    assert bad == [737]
    assert exact == witness_counts(737)
    print("matched all", len(exact), "integer counts")
