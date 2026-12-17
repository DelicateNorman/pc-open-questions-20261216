"""Re-evaluate transition constants from the unmaximized factorial rate."""

from decimal import Decimal as D, getcontext

getcontext().prec = 80
one = D(1)


def f(c, x):
    # factorial log terms from n!/D_n, A_(nx), D_(ny)/(ny)!
    y = one - x
    return (
        -1
        - D("1.5") * (D(6).ln() - 1)
        + x / 2 * ((24 * c**3 / x).ln() + 1)
        + (D("1.5") * y * ((6 * y).ln() - 1) - y * (y.ln() - 1) if y else 0)
    )


def diff(x):
    c = ((9 * x * (1 - x)).ln() / 3).exp()
    return f(c, x) - f(c, one)


lo, hi = D("0.15"), D("0.35")
for i in range(230):
    mid = (lo + hi) / 2
    if diff(mid) > 0:
        lo = mid
    else:
        hi = mid
x = (lo + hi) / 2
c = ((9 * x * (1 - x)).ln() / 3).exp()
assert abs(x.ln() - 2 * (x - 1)) < D("1e-65")
eps = D("1e-20")


def optimum(u):
    return (1 - (1 - 4 * u**3 / 9).sqrt()) / 2


def delta(t):
    u = c * t.exp()
    return f(u, one) - f(u, optimum(u))


g = (delta(eps) - delta(-eps)) / (2 * eps)
assert abs(g - D("1.5") * (1 - x)) < D("1e-36")
assert abs(f(c, x + eps) - f(c, x - eps)) < D("1e-56")
assert f(c, x + eps) < f(c, x)
for i in range(1, 1000):
    assert f(c, D(i) / 1000) < f(c, x)
print("x, c, slope gap, displacement factor", x, c, g, c / (6 * g), sep="\n")
