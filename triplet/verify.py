"""Verify rational real Gaussian precision matrices; see README.md."""
from fractions import Fraction
import json
from pathlib import Path
import sys
import sympy as s


def exact(x):
    if type(x) not in (int, str):
        raise ValueError("expected integer or rational string")
    p = Fraction(x)
    return s.Rational(p.numerator, p.denominator)


def unique(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError("duplicate key")
    return dict(pairs)


def validate(data):
    if type(data) is not dict or set(data) != {"sizes", "W"}:
        raise ValueError("expected sizes and W")
    sizes = data["sizes"]
    if type(sizes) is not list or len(sizes) != 3 or any(
            type(k) is not int or k <= 0 for k in sizes):
        raise ValueError("three positive integer sizes required")
    n = sum(sizes)
    rows = data["W"]
    if type(rows) is not list or len(rows) != n or any(
            type(row) is not list or len(row) != n for row in rows):
        raise ValueError("wrong matrix dimensions")
    W = s.Matrix([[exact(x) for x in row] for row in rows])
    if W.T != W or any(W[:j, :j].det() <= 0 for j in range(1, n+1)):
        raise ValueError("W must be symmetric positive definite")
    return sizes, W


def measure(sizes, W):
    """Internal: sizes and W are validated; returns exp(12 GM) and triangle flag."""
    n = W.rows
    a, b, _ = sizes
    cuts = [slice(0, a), slice(a, a+b), slice(a+b, n)]
    D = s.diag(*(W[c, c] for c in cuts))
    product = s.Integer(1)
    for i, c in enumerate(cuts):
        M = 2*W
        for j, d in enumerate(cuts):
            if i != j:
                M[c, d] = W[c, d]
                M[d, c] = W[d, c]
        product *= M.det()
    ratio = 2**n * (3*D - W).det()**2 * W.det() / product
    if ratio <= 0:
        raise ArithmeticError("impossible determinant sign")
    H = (W-D)*D.inv()*(W-D)
    split = all(H[c, d].is_zero_matrix for i,c in enumerate(cuts) for d in cuts[:i])
    return ratio, split


def verify(data):
    ratio, split = measure(*validate(data))
    if split and ratio != 1:
        raise ArithmeticError("known triangle identity failed")
    if ratio > 1:
        return f"COUNTEREXAMPLE: positive, exp(12 GM) = {ratio}"
    if ratio == 1 and not split:
        return "COUNTEREXAMPLE: zero without a Gaussian triangle decomposition"
    raise ValueError(f"not a counterexample: exp(12 GM) = {ratio}, triangle = {split}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: verify.py candidate.json")
    try:
        print(verify(json.loads(Path(sys.argv[1]).read_text(), object_pairs_hook=unique)))
    except (ValueError, ZeroDivisionError, OSError) as exc:
        sys.exit(f"REJECT: {exc}")
