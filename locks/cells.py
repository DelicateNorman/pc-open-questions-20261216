"""Strict feasibility test for three distinct heights. SymPy 1.14."""

import sympy as s
from itertools import combinations

e, y = s.symbols("e y")


def polynomials(a, b, c):
    # x=tan gap, y=x^2. Q=(1+e)/x. Scale I,M by x.
    a, b, c = map(s.Integer, (a, b, c))
    U = (e * a / b) ** 2 / (1 + y)
    V = (e * c / b) ** 2 * y / (y + (1 + e) ** 2)
    W = 1 - U - V
    G = W**2 - 4 * U * V
    H = (y + 1 + e) / e
    L = U / a + 1 / b + V / c
    M = H + U * (1 + e) + V * y
    I = (y + H) / a + (y + 1 + e) / b + (1 + e + H) / c
    C = (a + b + c) / (a * b * c)
    D = y * (2 + e) + H * (y + 1 + e)
    F = C * M**2 - I * M * L + D * L**2
    out = []
    for p in (W, G, F):
        num, den = s.together(p).as_numer_denom()
        assert min(s.Poly(den, y, e).coeffs()) > 0
        out.append(s.Poly(num, y, e))
    return out


def project(polys):
    factors = {q for p in polys for q, _ in p.factor_list()[1]}
    base = set()
    curved = []

    def include(g):
        r = s.Poly(g, e)
        assert not r.is_zero
        for a, _ in r.factor_list()[1]:
            if a.degree() > 0:
                base.add(a)

    for f in factors:
        p = s.Poly(f.as_expr(), y)
        if p.degree() == 0:
            include(p.as_expr())
            continue
        if p.monic().as_expr() == y:
            continue
        include(p.LC())
        include(p.TC())
        include(p.discriminant())
        curved.append(p)
    for p, q in combinations(curved, 2):
        include(p.resultant(q))
    return base


def samples(factors):
    # Include zero as a projection boundary and isolate the union of real roots.
    polys = [f.clear_denoms(convert=True)[1] for f in factors]
    variable = polys[0].gens[0]
    rows = s.polys.polytools.intervals(
        polys + [s.Poly(variable, variable)], strict=True
    )
    last = 0
    for (l, h), members in rows:
        if h <= 0:
            continue
        assert l > last
        yield (l + last) / 2
        last = h
    yield last + 1


def audit(a, b, c):
    P = polynomials(a, b, c)
    proj = project(P)
    n = k = 0
    for u in samples(proj):
        rows = [r.eval(e, u) for r in P]
        n += 1
        for v in samples(rows):
            k += 1
            w, g, f = [r.eval(v) for r in rows]
            assert w * g * f != 0
            if w > 0 and g > 0 and f < 0:
                return False, u, v
    return True, n, k


if __name__ == "__main__":
    for n in range(3, 7):
        for b in range(1, n - 1):
            for a in range(1, (n - b) // 2 + 1):
                c = n - a - b
                result = audit(a, b, c)
                assert result[0]
                print(a, b, c, result, flush=True)
    for case in [(1, 5, 1), (1, 1, 5)]:
        result = audit(*case)
        assert not result[0]
        print("positive control", case, result)
