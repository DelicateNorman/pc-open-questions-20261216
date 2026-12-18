"""Independent shooting at fixed parameters. Use the scalar ODE, no exterior power."""

from math import factorial
import json
from fractions import Fraction
from pathlib import Path
from flint import arb, arb_poly, ctx

ctx.prec = 512


def scalar(q, R, d, N):
    def column(j):
        a = [arb(int(i == j)) for i in range(6)]
        a[4] = 2 * q * a[2]
        for n in range(N):
            a.append(
                3 * q * a[n + 4]
                - 3 * q * q * a[n + 2]
                + (q**3 + R * q * (1 - d)) * a[n]
                - (R * q * n * a[n - 1] if n else 0)
            )

        def series(i):
            return arb_poly([a[n + i] / factorial(n) for n in range(N + 1)])

        return series(0), series(1), series(4) - series(2) * (2 * q)

    a, b, c = column(2)
    d1, e, f = column(3)
    g, h, i = column(5)
    poly = a * (e * i - f * h) - b * (d1 * i - f * g) + c * (d1 * h - e * g)
    assert (12 * poly[5]).contains(1)
    return sum(poly[k] for k in range(N + 1))


def ball(s):
    x = Fraction(s)
    return arb(x.numerator) / x.denominator


if __name__ == "__main__":
    rows = json.loads(Path(__file__).with_name("bounds.json").read_text())
    for row in rows:
        N = row[1]
        d, q = map(ball, (row[0], row[9]))
        a, b = (scalar(q, ball(R), d, N) for R in row[6:8])
        assert a > arb("1e-16") and b < arb("-1e-16")
        print(row[0], a.str(9), b.str(9))
    low = [Fraction(t[0]) ** 5 * Fraction(t[6]) for t in rows]
    high = [Fraction(t[0]) ** 5 * Fraction(t[7]) for t in rows]
    assert high[0] < low[2] and high[2] < low[1]
    for r, u, v in zip(rows, low, high):
        print(r[0], float(u), float(v))
