"""Rigorous enclosures, independent of the profile generator. Keep assertions on."""

from fractions import Fraction as F
from flint import arb, ctx
import json
import sys

ctx.prec = 112
if not __debug__:
    raise RuntimeError("Assertions required")


def ball(x):
    return arb(x.numerator) / x.denominator


def potential(q):
    if q == 0:

        def quartic(u):
            return u - u * u * u, 1 - 3 * u * u, (1 - u * u) * (1 - u * u) / 4

        return quartic, arb(1) / 4
    m = ball(q)
    b = m.atanh() / m

    def well(u):
        z = (m * u).atanh()
        g = (b * u - z / m) / (b - 1)
        gp = (b - 1 / (1 - m * m * u * u)) / (b - 1)
        v = (
            u * z / m
            - b
            + ((1 - m * m * u * u) / (1 - m * m)).log() / (2 * m * m)
            + b * (1 - u * u) / 2
        ) / (b - 1)
        return g, gp, v

    return well, m * m / (12 * (b - 1))


def energy(q, a, n, knots):
    assert type(n) is int and n > 0 and 0 <= q < 1 and a > 0
    x, d = knots
    scale = 2**44
    assert type(x) is type(d) is list and len(x) == len(d) >= 2
    assert all(type(z) is int and 0 <= z <= scale * 2 for z in x + d)
    assert x[0] == 0 < x[1] and x[-1] == scale and d[-1] == 0
    assert all(d[i] + d[i + 1] <= 3 * (x[i + 1] - x[i]) for i in range(len(x) - 1))
    assert 0 < 3 * x[1] - d[1]
    # The first scaled slope is replaced so u'' vanishes exactly at the origin.
    assert d[0] == (3 * x[1] - d[1]) // 2
    h = arb(1) / n
    well, c = potential(q)
    a2 = ball(a) ** 2
    total = arb(0)
    defect = arb(0)
    tau = arb("0.5 +/- 0.5")
    for i in range(len(x) - 1):
        A = arb(x[i]) / scale
        B = arb(d[i]) / scale if i else arb(3 * x[1] - d[1]) / (2 * scale)
        C = 3 * arb(x[i + 1] - x[i]) / scale - 2 * B - arb(d[i + 1]) / scale
        D = arb(x[i + 1] - x[i]) / scale - B - C
        if i == 0:
            assert C == 0

        def data(y):
            sh, ch = ((i + y) * h).sinh_cosh()
            r = a2 * ch**2
            dr = 2 * a2 * sh * ch
            u = A + y * (B + y * (C + y * D))
            p = n * (B + y * (2 * C + y * 3 * D))
            pp = n * n * (2 * C + 6 * D * y)
            f, g, v = well(u)
            return r, dr, u, p, pp, f, g, v

        R, R1, U, P, Q, G, K, V = data(tau)
        r, _, u, p, pp, f, _, v = data(arb(1) / 2)
        d3 = 6 * n**3 * D
        mid = p * p / 2 + r * v
        curv = (
            Q * Q
            + P * d3
            + (4 * R - 2 * a2) * V
            - 2 * R1 * G * P
            - R * (K * P * P + G * Q)
        )
        total += h * (mid + curv * h * h / 24)
        if i == 0:
            span = arb(0).union(arb(x[1]) / scale)
            ratio = d3 * h / (B + D * tau * tau) + R * (1 - span * span)
        else:
            res = pp + r * f
            res1 = d3 + R1 * G + R * K * P
            ratio = (res + res1 * h * (tau - arb(1) / 2)) / (
                arb(x[i]).union(arb(x[i + 1])) / scale
            )
        err = h * ratio.abs_upper() ** 2 / (16 * c * R)
        assert err.is_finite() and R > 0
        defect += err.abs_upper()
    assert total.is_finite() and defect.is_finite()
    return total.lower() - defect.upper(), total.upper()


def bound(q, a, n, delta, curves):
    assert 0 < delta < a and len(curves) == 3
    left, center, r = [energy(q, a + j * delta, n, c) for j, c in zip([-1, 0, 1], curves)]
    lo = ball(2 * a / (delta * (2 * a + delta))) * (r[0] - center[1])
    hi = ball(2 * a / (delta * (2 * a - delta))) * (center[0] - left[0])
    assert lo <= hi
    return lo, hi


def confirm(row, curves):
    m, a, n, d, L, H = row
    assert all(type(t) is str for t in (m, a, d, L, H))
    q, a, d = map(F, (m, a, d))
    lo, hi = bound(q, a, n, d, curves)
    assert ball(F(L)) < lo and hi < ball(F(H))
    return lo, hi


if __name__ == "__main__":
    from generate import generate

    with open(
        sys.argv[1]
        if len(sys.argv) > 1
        else __file__.replace("verify.py", "claims.json")
    ) as f:
        rows = json.load(f)
    assert type(rows) is list and rows
    for row in rows:
        m, a, n, d, L, H = row
        q, a, d = map(F, (m, a, d))
        curves = [generate(q, a + j * d, n) for j in (-1, 0, 1)]
        confirm(row, curves)
        print(m, row[1], L, H, flush=True)
