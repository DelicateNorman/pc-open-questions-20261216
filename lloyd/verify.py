"""One-sided interval certificate for the band-centre dimer, t=1, p=1/2."""
from fractions import Fraction as Q
from pathlib import Path
import json
import sys
from flint import acb, arb, ctx


def number(x):
    if type(x) is not list or len(x) != 2 or any(
            type(v) is not int or abs(v) > 10**8 for v in x):
        raise ValueError("expected two bounded integers")
    if x[1] <= 0:
        raise ValueError("denominator")
    return Q(*x)


def ball(x):
    return arb(x.numerator) / x.denominator


def folded(r, scale=None):
    # Gamma(1/2,1) by squaring an absolute normal of variance 1/2.
    def integrand(x, analytic):
        v = x*x
        u = v/r if scale is None else scale*v/r
        c = 2/(1+(1+u).sqrt(analytic=analytic))
        f = c if scale is None else 1/(1-c/2).sqrt(analytic=analytic)
        return (-v).exp()*f
    val = acb.integral(integrand, 0, 9, rel_tol=1e-24, abs_tol=1e-24)
    if not val.is_finite() or not val.imag.contains(0):
        raise ValueError("uncertified integral")
    main = 2*val.real/arb.pi().sqrt()
    return main.union(main + arb(2).sqrt()*arb(9).erfc())


def bracket():
    lo, hi = arb("0.1205271316390378"), arb("0.1205271316390380")
    mu = 2-4/arb.pi()
    if not folded(lo) < mu < folded(hi):
        raise ValueError("root bracket")
    return hi, mu


def gap(l, h, grid, r, mu):
    # k = a^2.  L(k,c) has no interior minimum in k for fixed c.
    u, v = ball(l)**2, ball(h)**2
    total = arb(0)
    for c in grid:
        d = 4+(4+v)*v*c
        small = (u/(4+(4+u)*u*c)).min(v/d)
        total += ((1+small)/(1-mu/d.sqrt())).sqrt()
    upper = folded(r, (4+u)/8)
    return total/len(grid) - upper


def verify(data):
    ctx.prec = 112
    if type(data) is not dict or set(data) != {"a_min","a_max","pieces","angles","gap"}:
        raise ValueError("fields")
    l, h, margin = map(number, (data["a_min"], data["a_max"], data["gap"]))
    n, m = data["pieces"], data["angles"]
    if not (0 < l <= h <= 100 and margin > 0 and type(n) is type(m) is int
            and 1 <= n <= 256 and 1 <= m <= 4096 and m*n <= 200000):
        raise ValueError("parameter range")
    r, mu = bracket()
    grid = [(arb.pi()*j/(2*m)).cos()**2 for j in range(m)]
    step = (h-l)/n
    best = arb(2)
    for i in range(n):
        bound = gap(l+i*step, l+(i+1)*step, grid, r, mu)
        if not bound > ball(margin):
            raise ValueError(f"piece {i}: insufficient lower bound {bound}")
        best = best.min(bound)
    return best


def distinct(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError("duplicate key")
    return dict(pairs)


if __name__ == "__main__":
    if len(sys.argv) > 2:
        sys.exit("usage: verify.py [input.json]")
    path = Path(sys.argv[1]) if sys.argv[1:] else Path(__file__).with_name("band.json")
    try:
        data = json.loads(path.read_text(), object_pairs_hook=distinct)
        result = verify(data)
    except (ValueError, ArithmeticError, OSError) as err:
        sys.exit("not certified: "+str(err))
    print("certified t=1, p=1/2, diagonal=0, dimer", data)
    print("minimum of lower-bound expressions:", result)
