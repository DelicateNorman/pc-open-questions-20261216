"""Independent complex-polynomial and direct rational checks."""
from fractions import Fraction as F
import json
from pathlib import Path

from flint import fmpz_poly as Poly, ctx

from verify import margin

ctx.prec = 180
folder = Path(__file__).parent


def times(pair, term):
    a, b = pair
    c, d = term
    return (a*c-b*d, a*d+b*c)


def norm(z):
    return z[0]**2 + z[1]**2


def check(case):
    scale, bound, modes = case["scale"], case["bound"], case["modes"]
    assert sum(a for a, _, _ in modes) == 2*scale
    # Clear the unsquared complex denominators, in frequency, not its square.
    D = (Poly([1]), Poly([]))
    P = (Poly([1]), Poly([]))
    for a, r, w in modes:
        term = (Poly([r, 0, -scale]), Poly([0, -w]))
        P = tuple(u+a*v for u, v in zip(times(P, term), D))
        D = times(D, term)
    gap = bound**2*norm(D) - scale**2*norm(P)
    coeffs = list(gap)
    assert not any(coeffs[1::2])
    q = Poly(coeffs[::2])
    assert Poly(margin(case)) == q*Poly(list(norm(D))[::2])
    roots = q.complex_roots()
    assert sum(m for _, m in roots) == q.degree()
    assert q(1) > 0
    for c, _ in roots:
        assert 0 not in c.imag or c.real < 1 or c.real > 4
    print(len(modes), "modes: excluded all", q.degree(), "roots from [1,4]")


def squared(case, s):
    u, v = F(1), F(0)
    for a, r, g in case["modes"]:
        t = r - case["scale"]*s
        d = t*t+g*g*s
        u += a*t/d
        v += a*g/d
    return u*u+s*v*v


if __name__ == "__main__":
    for design in json.loads((folder/"examples.json").read_text()):
        check(design)
    bad, = json.loads((folder/"missed.json").read_text())
    # Every one of the original uniformly spaced squared-frequency samples
    # actually passes, even with exact integer evaluation at those points.
    b = margin(bad)
    scaled = [v*4000**(len(b)-1-i) for i, v in enumerate(b)]
    for x in range(4000, 16001):
        y = 0
        for coeff in reversed(scaled):
            y = y*x+coeff
        assert y > 0
    print("Discarded fit passes all 12001 exact grid probes")
    assert squared(bad, F(17599, 16384)) > F(43, 100)**2
    assert squared(bad, F(10740422, 10**7)) > 19**2
    print("Rejected fit: modulus > 0.43 and > 19 at two exact probes")
