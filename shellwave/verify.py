"""Rational verification of a compact one-site shift. Standard library only."""
import argparse
from fractions import Fraction as F
import json
from math import comb
from pathlib import Path


def sub(a, b):
    out = [0]*max(len(a), len(b))
    for i, x in enumerate(a):
        out[i] += x
    for i, x in enumerate(b):
        out[i] -= x
    return out


def mul(a, b):
    p = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            p[i+j] += x*y
    return p


def power(c):
    n = len(c)-1
    return [comb(n, k)*sum(comb(k, j)*c[j]*(-1)**(k-j) for j in range(k+1))
            for k in range(n+1)]


def terms(data):
    if type(data) is not dict or set(data) != {"scale", "coefficients"}:
        raise ValueError("unexpected fields")
    S, c = data["scale"], data["coefficients"]
    if type(S) is not int or not 1 <= S <= 10**15:
        raise ValueError("invalid scale")
    if (type(c) is not list or len(c) != 22 or any(type(v) is not int for v in c)
            or c[0] != 0 or c[-1] != S or any(x >= y for x, y in zip(c, c[1:]))):
        raise ValueError("require 22 strictly increasing integers spanning 0 to scale")
    H = [power(c[j:j+8]) for j in (0, 7, 14)]
    R = power(c[:-9:-1])
    squares = [mul(h, h) for h in H]
    gap = [sub(a, b) for a, b in zip(squares, [[0]]+squares[:-1])]
    gap.append(sub(sub([2*S*S], squares[-1]), mul(R, R)))
    for i, h in enumerate(H):
        t = [k*h[k] for k in range(1, len(h))]
        numerator = [2*v for v in mul(t, t)]
        if i:
            yield mul(squares[i], numerator), mul(gap[i], gap[i+1])
        else:
            # Cancel H_0^2 analytically at the empty edge.
            yield numerator, gap[1]


def local(poly, n, left, scale):
    # scale^n p((left+u)/scale) for 0 <= u <= 1
    return [sum(comb(j, i)*val*left**(j-i)*scale**(n-j)
                for j, val in enumerate(poly) if j >= i) for i in range(len(poly))]


def box(P, Q, j, scale, order=15):
    degree = max(len(P), len(Q))-1
    a, b = (local(t, degree, j, scale) for t in (P, Q))
    floor = b[0]-sum(abs(x) for x in b[1:])
    if floor <= 0:
        return None
    # Polynomial long division about u=0. Residual scaled by b[0] each step.
    rem = a+[0]*(order+len(b))
    area, factor = F(0), 1
    for k in range(order+1):
        v = rem[k]
        factor *= b[0]
        area += F(v, factor*(k+1))
        rem = [z*b[0] for z in rem]
        for i, x in enumerate(b):
            rem[k+i] -= v*x
    err = F(sum(abs(x) for x in rem), factor*floor)
    return area/scale, err/scale


def enclosure(data):
    lo = hi = count = 0
    unit = 10**16
    for P, Q in terms(data):
        stack = [(0, 1)]
        while stack:
            j, s = stack.pop()
            z = box(P, Q, j, s)
            if z is None or z[1]*s > F(1, 10**10):
                if s >= 2**15 or count > 1024:
                    raise ValueError("unresolved quadrature")
                stack.extend([(2*j, 2*s), (2*j+1, 2*s)])
            else:
                area, err = z
                lo += ((area-err)*unit)//1
                hi -= ((-area-err)*unit)//1
                count += 1
    return F(lo, unit), F(hi, unit), count


def unique(items):
    if len(dict(items)) != len(items):
        raise ValueError("duplicate key")
    return dict(items)


def main():
    app = argparse.ArgumentParser()
    app.add_argument("file", type=Path, nargs="?",
                     default=Path(__file__).with_name("pulse.json"))
    app.add_argument("--cost", default="1.130308")
    args = app.parse_args()
    try:
        c = F(args.cost)
        if c <= 0:
            raise ValueError("positive cost required")
        data = json.loads(args.file.read_text(), object_pairs_hook=unique)
        lo, hi, boxes = enclosure(data)
        print("Action in", lo, "to", hi, "using", boxes, "boxes")
        if hi >= c*c:
            raise ValueError("strict upper bound not certified")
        print("Length strictly below", c)
    except (OSError, ValueError, ZeroDivisionError) as exc:
        app.error(str(exc))


if __name__ == "__main__":
    main()
