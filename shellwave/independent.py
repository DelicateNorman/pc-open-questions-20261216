"""Independent six-cut quadrature from the original Bernstein controls."""
import json
from pathlib import Path
from math import comb

from flint import acb, arb, ctx

ctx.prec = 114
record = json.loads(Path(__file__).with_name("pulse.json").read_text())
basis = [arb(k)/record["scale"] for k in record["coefficients"]]


def evaluate(c, x):
    k = len(c)-1
    return sum(comb(k, j)*y*x**j*(1-x)**(k-j) for j, y in enumerate(c))


def action(t, analytic):
    vals, slopes = [], []
    for k in range(6):
        h = (k if k < 3 else 5-k)*7
        c = basis[h:h+8]
        x = 1-t if k < 3 else t
        f = evaluate(c, x)
        g = evaluate([7*(b-a) for a, b in zip(c, c[1:])], x)
        vals.append(f*f/2 if k < 3 else 1-f*f/2)
        slopes.append((f, g))
    cumulative = [0]+vals+[1]
    p = [b-a for a, b in zip(cumulative, cumulative[1:])]
    total = 0
    for i, (f, g) in enumerate(slopes):
        if i == 0:
            total += g**2/(2*p[1])
        elif i == 5:
            total += g**2/(2*p[5])
        else:
            total += (f*g)**2/(4*p[i]*p[i+1])
    return total


if __name__ == "__main__":
    value = acb.integral(action, 0, 1, rel_tol=1e-19, abs_tol=1e-19)
    assert 0 in value.imag
    assert arb("1.13030709900") < value.real.sqrt() < arb("1.13030709901")
    print("six-cut action", value.real, "square root", value.real.sqrt())
