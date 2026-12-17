"""Rigorous finite reader comparison (a partial result, not the stiffness identity)."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json
import sys
from flint import arb, ctx

ctx.prec = 160


def unique(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError("duplicate key")
    return dict(pairs)


def num(x):
    if type(x) not in (int, str):
        raise ValueError("use an integer or rational string")
    v = F(x)
    return arb(v.numerator) / v.denominator


def green_upper():
    # The tail is bounded analytically, not extrapolated.
    p = F(1)
    for j in range(1,65):
        walks = comb(2*j,j)*sum(comb(j,k)**2*comb(2*k,k) for k in range(j+1))
        p += F(walks,36**j)
    z = 3*arb.pi()
    return (arb(p.numerator)/p.denominator + z*z.sqrt()/128)/6


def verify(data):
    keys = {"radius","extra","beta_cold","beta_warm","angle_slack","cut_width","gap"}
    if type(data) is not dict or set(data) != keys:
        raise ValueError("incorrect fields")
    R, s = data["radius"], data["extra"]
    if type(R) is not int or R < 2 or type(s) is not int or s < 0:
        raise ValueError("invalid integer radii")
    cold, warm, delta, w, gap = (num(data[k]) for k in
        ("beta_cold","beta_warm","angle_slack","cut_width","gap"))
    pi = arb.pi()
    if not (cold > warm > 0 and 0 < delta < 1 and 0 < w < 2*pi and gap >= 0):
        raise ValueError("outside comparison domain")
    B = cold-2*green_upper()
    if not B > 0:
        raise ValueError("no certified magnetization bound")
    kl, ku = 4*pi, 4*pi*arb(3).sqrt()
    q = 1/(B*(1-delta)**2) + ku*R*pi**2/2*(-B*kl*R*delta**2/2).exp()
    V = (q.sqrt()+pi*(2*ku*R).sqrt()/R)**2+ku*pi**2/(6*R)
    U = warm*(R+s+arb(1)/2)/R + pi/(w*kl*R)
    lower = -(V*U).log()/2 - w*arb(2).log()/(2*pi)
    if not lower > gap:
        raise ValueError("requested strict separation not certified")
    return lower


if __name__ == "__main__":
    if len(sys.argv) > 2:
        sys.exit("usage: verify.py [comparison.json]")
    f = Path(sys.argv[1]) if len(sys.argv)==2 else Path(__file__).with_name("example.json")
    try:
        result = verify(json.loads(f.read_text(), object_pairs_hook=unique))
    except (ValueError, ZeroDivisionError, OSError) as exc:
        sys.exit(f"REJECT: {exc}")
    print("Green upper bound:", green_upper())
    print("certified; lower-bound expression in nats:", result)
