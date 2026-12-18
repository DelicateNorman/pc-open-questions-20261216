"""Independent certified brackets on the positive circular-wall eigenvalue."""

from flint import arb, ctx


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def pair(M, E, r, pos):
    k = (M * M - E * E).sqrt()
    x = k * r
    if pos:
        return x.bessel_i(0, True), -k * x.bessel_i(1, True) / (E + M)
    return x.bessel_k(0, True), k * x.bessel_k(1, True) / (E + M)


def dispersion(w, R, E):
    a = arb(1) / 2
    k = (a * a - E * E).sqrt()
    r = R - w
    core = pair(arb(1), E, r, True)
    tail = pair(arb(1), E, R, False)
    inc = pair(-a, E, r, True)
    dec = pair(-a, E, r, False)
    out_inc = pair(-a, E, R, True)
    out_dec = pair(-a, E, R, False)
    return det(core, dec) * det(out_inc, tail) + (-2 * w * k).exp() * det(
        inc, core
    ) * det(out_dec, tail)


def check(n):
    ctx.prec = 4 * n + 160
    e = arb(1) / 20
    target = arb(2) ** (-n)
    R = (1 + e) / (2 * target)
    W = (1 + e) * 2 * n * arb(2).log()
    assert R > 2 * W
    x = dispersion(W, R, target * 9 / 10)
    y = dispersion(W, R, target)
    if n <= 20:
        x, y = y, dispersion(W, R, 2 * target)
    assert x < 0 and y > 0
    print(
        n,
        "gap test: bracket for one eigenvalue / target",
        "(1,2)" if n <= 20 else "(0.9,1)",
        flush=True,
    )


for n in (12, 20, 32, 64, 256, 1500):
    check(n)
