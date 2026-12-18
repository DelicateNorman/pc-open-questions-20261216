"""Exact sums over the binomial law, including full projected sign matrices at small degrees."""

from math import comb
from fractions import Fraction as Q
from itertools import product
from verify import cf, T


def fair(m, g):
    return sum(comb(m, i) * g(2 * i - m) for i in range(m + 1)) / 2**m


def main():
    tests = matrices = 0
    for D in [*range(2, 46), 63, 64, 127, 171, 512]:
        for r in [Q(0), Q(1, 7), Q(54, 100), Q(617, 1000), Q(309, 500)]:

            def term(v):
                return 1 / (T - 1 / (1 + v + v * v / 3))

            val = fair(D - 2, lambda s: term(r * s * s / D))
            sums = []
            for a in [Q(1, 2), Q(5, 2)]:
                exact = fair(D - 2, lambda s: 1 / (a + r * s * s / D))
                assert cf(a, r, D, D, 31, False) <= exact <= cf(a, r, D, D, 32, True)
                assert cf(a, r, D, D, D - 2, True) == exact
                sums.append(exact)
                tests += 1
            assert val == 1 / T + Q(49, 96) * (sums[0] - sums[1])
            contrast = fair(
                D, lambda s: term(r * s * s / D) * (D * D - s * s) / (D * (D - 1))
            )
            parallel = fair(D, lambda s: term(r * s * s / D) * s * s / D)
            assert parallel <= contrast == val
            if D <= 8:
                M = [[Q(0)] * D for _ in range(D)]
                for signs in product((-1, 1), repeat=D):
                    w = term(r * sum(signs) ** 2 / D) / 2**D
                    for i in range(D):
                        for j in range(D):
                            M[i][j] += w * signs[i] * signs[j]
                for i in range(D):
                    assert sum(M[i]) == parallel
                    for j in range(D):
                        if i != j:
                            assert M[i][i] - M[i][j] == val
                matrices += 1
    print(tests, "exact binomial resolvents;", matrices, "enumerated sign matrices")


if __name__ == "__main__":
    main()
