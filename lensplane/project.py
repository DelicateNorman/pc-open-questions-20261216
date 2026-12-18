"""Real inclined projection of the doubled two-plane lens equations."""

from flint import fmpq as Q, fmpq_mpoly_ctx
from flint import fmpz_poly as Z
from math import factorial, lcm
from functools import reduce

CTX = fmpq_mpoly_ctx.get(("h", "v", "s", "t"), "lex")
H, V, S, T = CTX.gens()


class Pair:
    def __init__(self, x, y=0):
        self.x, self.y = x, y

    def __add__(u, v):
        return Pair(u.x + v.x, u.y + v.y)

    def __sub__(u, v):
        return Pair(u.x - v.x, u.y - v.y)

    def __mul__(u, v):
        return Pair(u.x * v.x - u.y * v.y, u.x * v.y + u.y * v.x)

    def bar(self):
        return Pair(self.x, -self.y)


def polynomial(z, w, A, B, m, n, beta):
    p, r = z - A[0], z - A[1]
    D = p * r
    U = Pair(m[0]) * r + Pair(m[1]) * p
    q = z.bar()
    d = D.bar()
    J, K = [(q - b.bar()) * D - Pair(beta) * U for b in B]
    return ((z - w) * d - U.bar()) * J * K - d * D * (Pair(n[0]) * K + Pair(n[1]) * J)


def data(w):
    return (
        w,
        [Pair(Q(1711, 1000)), Pair(Q(5361, 1000))],
        [Pair(Q(704, 1000)), Pair(Q(2676, 1000))],
        [Q(6886191, 457000), Q(1474379, 457000)],
        [Q(21903, 4570), Q(838, 2285)],
        Q(457, 557),
    )


def interp(row):
    # integer result = coefficients times 18!
    n = len(row) - 1
    p = [Z([]) for _ in row]
    basis = Z([1])
    for j in range(n + 1):
        v = row[0] * (factorial(n) // factorial(j))
        for k, c in enumerate(basis.coeffs()):
            p[k] += v * c
        row = [y - x for x, y in zip(row, row[1:])]
        basis *= Z([-j, 1])
    return p


def grid(slope=1):
    g = polynomial(Pair(H - slope * V, V), *data(Pair(S, T)))
    f, g = [r * reduce(lcm, (int(a.q) for a in r.coeffs())) for r in (g.x, g.y)]

    def value(j, k):
        d = {"s": j, "t": k}
        r = f.subs(d).resultant(g.subs(d), "v")
        c = [0] * 34
        for (i, a, b, x), v in r.terms():
            assert a == b == x == 0 and v.q == 1
            c[i] = v.p
        return Z(c)

    rows = [interp([value(s, t) for t in range(19)]) for s in range(19)]
    out = {
        (i, j): p
        for j, col in enumerate(zip(*rows))
        for i, p in enumerate(interp(list(col)))
        if p
    }
    assert max(i + j for i, j in out) == 17
    g = reduce(lambda a, b: a.gcd(b), [p.content() for p in out.values()])
    return {u: p // g for u, p in out.items()}
