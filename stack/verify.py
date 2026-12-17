"""Exact evaluation. The optional exclusion stage is in exclude.py."""
from fractions import Fraction as Q
from itertools import combinations
from math import isqrt
from pathlib import Path
import json
import sys

from string_checks import trace, corrector


def moments(m, g):
    """Conditional masses m, following gaps g. Formulas also used on boxes."""
    prefix = [0]
    for z in g:
        prefix.append(prefix[-1] + z)
    a = s = b = 0
    for i, j in combinations(range(len(m)), 2):
        d = prefix[j] - prefix[i]
        x = d*(1-d)
        a += m[i]*m[j]*x
        s += m[i]*m[j]*x*x
        for k in range(j+1, len(m)):
            b += m[i]*m[j]*m[k]*d*(prefix[k]-prefix[j])*(1-prefix[k]+prefix[i])
    return a, s, b


def objective(a, s, t, b, d):
    return Q(24, 5) - 48*a - 48*((1+d)*s+(1-d)*t) + 288*b


def evaluate(widths, d):
    if not isinstance(d, Q) or not 0 < d < 1:
        raise ValueError("contrast must be strictly between 0 and 1")
    if not widths or len(widths) % 2 or any(not isinstance(h, Q) or h <= 0 for h in widths):
        raise ValueError("positive rational widths in alternating pairs required")
    m, g = ([2*h for h in widths[i::2]] for i in (0, 1))
    if sum(m) != 1 or sum(g) != 1:
        raise ValueError("each phase must occupy exactly half a cell")
    cells = [(h, 1+d if i % 2 else 1-d) for i, h in enumerate(widths)]
    r1, r2 = trace(cells)
    if corrector(cells) != (r1, r2):
        raise ArithmeticError("transfer versus corrector")
    a, s, b = moments(m, g)
    a2, t, b2 = moments(g, m[1:]+m[:1])
    F = 1-12*a
    J = objective(a, s, t, b, d)
    if (a, b) != (a2, b2) or F != -48*r1/d**2 or J != (2*r1**2-r2)*48**2/d**2:
        raise ArithmeticError("alternation versus transfer")
    if not Q(1, len(m)**2) <= F <= 1:
        raise ArithmeticError("feasible count")
    N = isqrt(F.denominator//F.numerator)
    N += int(N*N*F < 1)
    slack = J-Q(24, 5)*F**2
    if slack < 0 or ((slack == 0) != (len(set(widths)) == 1)):
        raise ArithmeticError("repetition bound")
    # dist(1, sqrt(F)*N_0)^2 <= 600*slack/F^2, with no rounded roots.
    for k in (N-1, N):
        left = 1+k*k*F-600*slack/F**2
        if left <= 0 or left**2 <= 4*k*k*F:
            break
    else:
        raise ArithmeticError("quantitative gap")
    if b < 0 or (b > 0) != (len(m) >= 3):
        raise ArithmeticError("triple alternation")
    lower = objective(a, a/4, 4*a*a, b, d)
    if J < lower:
        raise ArithmeticError("first interval bound")
    return dict(F=F, N=N, J=J, r1=r1, r2=r2)


def parse(s):
    if not isinstance(s, str):
        raise ValueError("use quoted rational numbers")
    return Q(s)


def unique(pairs):
    data = dict(pairs)
    if len(data) != len(pairs):
        raise ValueError("duplicate field")
    return data


def read_stack(path):
    data = json.loads(Path(path).read_text(), object_pairs_hook=unique)
    if not isinstance(data, dict) or set(data) != {"widths", "delta", "F", "J"}:
        raise ValueError("expected widths, delta, F and J")
    if not isinstance(data["widths"], list):
        raise ValueError("widths must be a list")
    d = parse(data["delta"])
    h = list(map(parse, data["widths"]))
    result = evaluate(h, d)
    for key in ("F", "J"):
        if parse(data[key]) != result[key]:
            raise ValueError("incorrect claimed "+key)
    return h, d, result


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python3 verify.py stack.json")
    h, d, result = read_stack(sys.argv[1])
    print("layers:", len(h), "delta:", d)
    for key, value in result.items():
        print(key, value)
    print("Individual stack verified. No claim of optimality.")
