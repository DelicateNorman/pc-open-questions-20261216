"""Symbolic checks of the coefficient lemma and a failed stronger estimate."""

from sympy import symbols, binomial, factorial, expand, rf, Rational as Q, diff


def main():
    r, s, j = symbols("r s j")
    coeff = [
        expand(
            sum(
                rf(Q(1, 2), n - i)
                * rf(Q(3, 2), i)
                * r**i
                / (factorial(n - i) * factorial(i))
                for i in range(n + 1)
            )
        )
        for n in range(22)
    ]
    assert (coeff[4] / coeff[3]).subs(r, Q(1, 3)) == Q(125, 148)
    assert Q(3, 4) < Q(125, 148) < Q(7, 8)
    assert expand(2 * coeff[2] - coeff[1] - (1 + 15 * r**2) / 4) == 0
    for n in range(1, 21):
        D = expand((n + 1) * coeff[n + 1] - n * coeff[n])
        assert (
            expand(
                D
                - (Q(1, 2) + (n + Q(3, 2)) * r) * coeff[n]
                + (n + 1) * r * coeff[n - 1]
            )
            == 0
        )
        test = sum(
            binomial(n, i)
            * r ** (n - i)
            * (1 - r) ** i
            * rf(Q(1, 2), i)
            / rf(2, i)
            * (2 - 3 * (n + 2) * (1 - r) * Q(1, 2 * (i + 2)))
            for i in range(n + 1)
        )
        assert expand(D - (n + 1) * test) == 0
    assert (
        expand(
            (j - 1) * (Q(1, 2) + (j + Q(3, 2)) * r)
            - j * (j + 1) * r
            - (j - 1 - (j + 3) * r) / 2
        )
        == 0
    )
    for p, h in [
        (j * (j - 1) - (j - Q(2, 3)) ** 2, 2),
        (j * (j - 1) * (j - 2) - (j - Q(4, 3)) ** 3, 3),
    ]:
        assert all(diff(p, j, i).subs(j, h) >= 0 for i in range(3))
    polys = [2 - s / 4 - 3 * s**3 / 128, 2 - s / 4 + s**3 / 384 - s**4 / 256]
    for n in [2, 3]:
        low = sum(
            s**i
            / factorial(i)
            * rf(Q(1, 2), i)
            / rf(2, i)
            * (2 - 3 * s / (2 * (i + 2)))
            for i in range(n + 1)
        )
        assert expand(low - polys[n - 2]) == 0
    assert polys[0].subs(s, Q(10, 3)) > 0
    # For the second polynomial, 2-s/4-s^4/256 decreases to zero at 4.
    assert (polys[1] - s**3 / 384).subs(s, 4) == 0
    print(
        "20 polynomial recurrence and integral identities; endpoint checks; 125/148 control"
    )


if __name__ == "__main__":
    main()
