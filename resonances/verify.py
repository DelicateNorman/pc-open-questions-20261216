"""Exact strict upper certificates for fixed positive Lorentz sums."""
import argparse
import json
from math import comb, factorial
from pathlib import Path


def add(f, h):
    out = [0]*max(len(f), len(h))
    for a in (f, h):
        for i, t in enumerate(a):
            out[i] += t
    return out


def mul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, v in enumerate(a):
        for j, t in enumerate(b):
            out[i+j] += v*t
    return out


def margin(case):
    if type(case) is not dict or set(case) != {"scale", "bound", "modes"}:
        raise ValueError("unexpected fields")
    scale, bound, modes = (case[k] for k in ("scale", "bound", "modes"))
    if type(scale) is not int or not 1 <= scale <= 10**12:
        raise ValueError("bad scale")
    if type(bound) is not int or not scale < 3*bound <= 6*scale:
        raise ValueError("bad bound")
    if type(modes) is not list or not 1 <= len(modes) <= 32:
        raise ValueError("expected 1 to 32 modes")
    for row in modes:
        if (type(row) is not list or len(row) != 3 or
                any(type(x) is not int or not 1 <= x <= 10**15 for x in row)):
            raise ValueError("mode must be a positive integer triple")
    if sum(a for a, r, g in modes) != 2*scale:
        raise ValueError("total strength must be exactly two")
    D, U, V = [1], [1], [0]
    for a, r, g in modes:
        d = [r*r, g*g-2*r*scale, scale*scale]
        U = add(mul(U, d), mul(D, [a*r, -a*scale]))
        V = add(mul(V, d), mul(D, [a*g]))
        D = mul(D, d)
    return add(mul([bound**2], mul(D, D)),
               mul([-scale**2], add(mul(U, U), [0]+mul(V, V))))


def bernstein(p):
    # Degree n; multiply all Bernstein coefficients by n!.
    n = len(p)-1
    a = [sum(p[k]*comb(k, j) for k in range(j, n+1))*3**j
         * factorial(j)*factorial(n-j) for j in range(n+1)]
    return [sum(comb(i, j)*a[j] for j in range(i+1)) for i in range(n+1)]


def split(b):
    left, right = [], []
    while b:
        left.append(b[0] << (len(b)-1))
        right.append(b[-1] << (len(b)-1))
        b = [x+y for x, y in zip(b, b[1:])]
    return left, right[::-1]


def certify(case):
    pending = [(bernstein(margin(case)), 0)]
    steps = leaves = deepest = 0
    while pending:
        steps += 1
        b, depth = pending.pop()
        if b[0] <= 0 or b[-1] <= 0:
            raise ValueError("nonpositive margin at a subdivision endpoint")
        if min(b) > 0:
            leaves += 1
            deepest = max(depth, deepest)
            continue
        if depth >= 32 or steps >= 4096:
            raise ValueError("inconclusive within subdivision limits")
        pending.extend((child, depth+1) for child in split(b))
    return leaves, deepest


def unique(items):
    if len(dict(items)) != len(items):
        raise ValueError("duplicate key")
    return dict(items)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("file", nargs="?", type=Path,
                        default=Path(__file__).with_name("examples.json"))
    args = parser.parse_args()
    try:
        cases = json.loads(args.file.read_text(), object_pairs_hook=unique)
        if type(cases) is not list or not 1 <= len(cases) <= 16:
            raise ValueError("use a list of 1 to 16 records")
        for case in cases:
            leaves, depth = certify(case)
            print(len(case["modes"]), "modes: strict upper bound",
                  f'{case["bound"]}/{case["scale"]}', "boxes", leaves, "depth", depth)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
