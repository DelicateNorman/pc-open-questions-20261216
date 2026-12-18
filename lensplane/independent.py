"""Independent symbolic eliminant using the scaled, real-pole form."""

from flint import fmpz_mpoly_ctx, fmpz_poly as Z
from functools import reduce


def eliminate():
    # positions scaled by 1000; M * 1000^2 and N * 1000^2 in units 1/457
    R = fmpz_mpoly_ctx.get(("v", "h", "t", "s"), "lex")
    v, h, t, s = R.gens()
    y = 1000 * v
    x = 1000 * (h - v)
    a, b = x - 1711, x - 5361
    d = a * b - y * y
    e = y * (a + b)
    # first numerator 457 * M_scaled times linear factors
    c = 6886191000 * b + 1474379000 * a
    f = (6886191000 + 1474379000) * y

    def mult(r, j):
        p, q = r
        a, b = j
        return (p * a - q * b, p * b + q * a)

    def down(B):
        # 557*(bar(z)-B)*D - C
        return (557 * ((x - B) * d + y * e) - c, 557 * ((x - B) * e - y * d) - f)

    r, j = down(704)
    u, k = down(2676)
    # (457(z-w)*bar D - bar C)
    A, B = mult((457 * (x - 1000 * s), 457 * (y - 1000 * t)), (d, -e))
    real, imag = mult((A - c, B + f), mult((r, j), (u, k)))
    # N1*1e6*457=2190300000; N2*1e6*457=167600000
    norm = 557 * (d * d + e * e)
    real -= norm * (2190300000 * u + 167600000 * r)
    imag -= norm * (2190300000 * k + 167600000 * j)
    res = real.resultant(imag, "v")
    print("degrees v,h,t,s:", res.degrees(), flush=True)
    entries = {}
    for (lft, a, b, c), coef in res.terms():
        assert lft == 0
        entries.setdefault((c, b), [0] * 34)[a] = coef
    d = reduce(lambda x, y: x.gcd(y), res.coeffs())
    return {ij: Z(a) // d for ij, a in entries.items()}


def check_cell(P, sign, swap, box, z):
    # First construct D(s,t)=Im(conj(P) * P_h) by bivariate multiplication.
    # Horner at Gaussian integer z; derivative built independently.
    a, b, e = z

    def gauss(p):
        x = y = 0
        denom = 1
        for c in reversed(p.coeffs()):
            x, y = x * a - y * b + denom * c, y * a + x * b
            denom *= e
        return x * e ** (33 - p.degree()), y * e ** (33 - p.degree())

    ctx = fmpz_mpoly_ctx.get(("s", "t"), "lex")
    vals = {k: (*gauss(p), *gauss(p.derivative())) for k, p in P.items()}
    r, j, u, v = [ctx.from_dict({k: w[d] for k, w in vals.items()}) for d in range(4)]
    d = r * v - j * u
    # Group by radial degree and reverse the box parametrization.
    i0, j0, n, m = box
    x = Z([i0 + 1, i0])
    y = Z([j0 + 1, j0])
    one = Z([1, 1])
    xbar = (2**n) * one - x
    radial = [Z([]) for _ in range(35)]
    terms = [[0] * 35 for _ in range(35)]
    for (i, j), value in d.terms():
        terms[i + j][i if swap else j] = value * sign ** (i + j)
    unit = (2**m) * one
    high = [y**k * unit ** (34 - k) for k in range(35)]
    for k, f in enumerate(terms):
        radial[k] = sum((value * high[j] for j, value in enumerate(f) if value), Z([]))
    base = [x**k * xbar ** (34 - k) for k in range(35)]
    for j in range(35):
        coeff = sum((v * row[j] for v, row in zip(base, radial)), Z([]))
        if coeff.degree() != 34 or any(t <= 0 for t in coeff.coeffs()):
            return False
    return True


def run():
    from pathlib import Path
    import json
    from project import grid

    docs = json.loads(Path(__file__).with_name("cover.json").read_text())
    P = eliminate()
    G = grid()
    assert P == G or P == {k: -v for k, v in G.items()}
    print(
        "symbolic and interpolated primitive polynomials agree up to sign",
        len(P),
        flush=True,
    )
    assert len(docs) == 4
    for idx, items in enumerate(docs):
        sign = (-1, -1, 1, 1)[idx]
        swap = idx in (1, 2)
        # Independent cover check by dyadic rasterization.
        n = max(box[2] for box, z in items)
        m = max(box[3] for box, z in items)
        assert max(n, m) <= 12
        total = 0
        lines = [0] * (1 << n)
        for box, z in items:
            a, b, p, q = box
            assert 0 <= a < 2**p and 0 <= b < 2**q and z[1] > 0 and z[2] > 0
            mask = ((1 << (1 << (m - q))) - 1) << (b << (m - q))
            for j in range(a << (n - p), (a + 1) << (n - p)):
                assert lines[j] & mask == 0
                lines[j] |= mask
            assert check_cell(P, sign, swap, box, z)
            total += 1
        assert all(x == (1 << (1 << m)) - 1 for x in lines)
        print("verified chart", idx, total, n, m, flush=True)


if __name__ == "__main__":
    run()
