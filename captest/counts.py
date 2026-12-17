"""Independent count-space checks using exact arithmetic; no diagonalization."""

from fractions import Fraction as F
from math import comb

q = F(1, 19)
warmer = F(1, 3)
flip = (1 - warmer) / 2
checked = 0

for j in (1, 2, 3, 6, 13, 25):
    n = 2 * j
    null = [F(comb(n, k), 2**n) for k in range(n + 1)]
    alt = [F(comb(n, k) * 19**k, 20**n) for k in range(n + 1)]
    h = F(19, 100) ** j
    assert sum(null) == sum(alt) == 1
    assert sum(null[:j]) + null[j] / 2 == F(1, 2)
    assert (sum(alt[:j]) + alt[j] / 2) / (null[j] * h) < F(5, 9)
    for k in range(n + 1):
        assert alt[k] == h * F(19) ** (k - j) * null[k]
        # Equal numbers of flips in both directions give the original count.
        same = sum(
            comb(k, z) * comb(n - k, z) * flip ** (2 * z) * (1 - flip) ** (n - 2 * z)
            for z in range(min(k, n - k) + 1)
        )
        modes = []
        for degree in range(n + 1):
            poly = sum(
                (-1) ** u * comb(n - k, u) * comb(k, degree - u)
                for u in range(degree + 1)
            )
            modes.append(null[k] * poly**2 / comb(n, degree))
        assert sum(modes) == 1
        assert sum(x * warmer**i for i, x in enumerate(modes)) == same
        tail = F(0)
        for i in range(n, 0, -1):
            tail += modes[i] * q**i
            assert tail <= (q / warmer) ** i * same
            checked += 1

print("exact geometric tail comparisons:", checked, "all count laws passed")
