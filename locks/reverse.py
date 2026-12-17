"""Second check: form the quotient directly, project the other way, use Descartes."""

import sympy as s
from itertools import combinations
from math import comb, lcm
from fractions import Fraction as Fr

y, e = s.symbols("y e")


def data(a, b, c):
    # Scale all three rational denominators out before building the matrices.
    h = 1 + e
    den = b * b * (1 + y) * (y + h * h)
    A = a * a * e * e * (y + h * h)
    B = c * c * e * e * y * (1 + y)
    W = den - A - B
    G = W * W - 4 * A * B

    def form(r, t, u):
        # weighted quotient on groups with edge terms divided by population products
        H = s.Matrix(
            [
                [b * c * (r + u), -b * c * r, -b * c * u],
                [-a * c * r, a * c * r + a * c * t, -a * c * t],
                [-a * b * u, -a * b * t, a * b * u + a * b * t],
            ]
        )
        return (H[:2, :2] - s.ones(2, 1) * H[2:, :2]).applyfunc(s.expand)

    # real and imaginary parts in units with 2 den e as common multiplier
    R = form(e * (den + A - B), e * (den - A + B), -e * W)
    Z = form(e * y, e * h, y + h)
    T = R.trace()
    I = Z.trace()
    D = R.adjugate().multiply(Z).trace()
    J = y * T * T * R.det() + G * (D * (T * I - D) - T * T * Z.det())
    return [s.Poly(p, e, y) for p in [W, G, J]]


def project(P):
    curves = set()
    base = set()

    def add(g):
        p = s.Poly(g, y)
        assert not p.is_zero
        if p.degree():
            base.update(f for f, k in p.factor_list()[1])

    for poly in P:
        for f, k in poly.factor_list()[1]:
            r = s.Poly(f.as_expr(), e)
            if r.degree() == 0:
                add(r.LC())
            elif f.as_expr() != e:
                add(r.TC())
                add(r.LC())
                add(s.resultant(r.as_expr(), r.diff().as_expr(), e))
                curves.add(r)
    for v, w in combinations(curves, 2):
        add(s.resultant(v.as_expr(), w.as_expr(), e))
    return list(base)


def pts(rows):
    # Root-free and single-root certificates by exact Bernstein subdivision.
    f = s.Poly(1, rows[0].gens[0])
    for r in rows:
        assert not r.is_zero
        f = f * r.clear_denoms(convert=True)[1]
    f = f.sqf_part()
    d = f.degree()
    den = lcm(*(comb(d, k) for k in range(d + 1)))
    coef = [int(f.nth(k)) * (den // comb(d, k)) for k in range(d + 1)]
    stack = [(0, 1, coef)]
    ans = set()
    while stack:
        i, q, v = stack.pop()
        signs = [x > 0 for x in v if x]
        assert signs
        changes = sum(a != b for a, b in zip(signs, signs[1:]))
        if not changes:
            ans.add(Fr(2 * i + 1, 2 * q - 2 * i - 1))
        elif changes == 1 and v[0] and v[-1] and i and i + 1 < q:
            ans.add(Fr(i, q - i))
            ans.add(Fr(i + 1, q - i - 1))
        else:
            l = []
            r = []
            while v:
                l.append(v[0] << (len(v) - 1))
                r.append(v[-1] << (len(v) - 1))
                v = [a + b for a, b in zip(v, v[1:])]
            stack.extend([(2 * i, 2 * q, l), (2 * i + 1, 2 * q, r[::-1])])
    return sorted(ans)


def check(a, b, c):
    P = data(a, b, c)
    out = project(P)
    outer = pts(out)
    num = 0
    for z in outer:
        row = [p.eval(y, z) for p in P]
        for t in pts(row):
            vals = [r.eval(t) for r in row]
            assert all(vals)
            num += 1
            if min(vals) > 0:
                return False, z, t
    return True, len(outer), num


if __name__ == "__main__":
    for n in range(3, 7):
        for b in range(1, n - 1):
            for a in range(1, (n - b) // 2 + 1):
                c = n - a - b
                result = check(a, b, c)
                assert result[0]
                print(a, b, c, result, flush=True)
    for case in [(1, 5, 1), (1, 1, 5)]:
        result = check(*case)
        assert not result[0]
        print("positive control", case, result)
