"""Exact checker for a rational charge. Input schema in README.md."""
import json
import sys
from fractions import Fraction
from pathlib import Path

from algebra import column, valid


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate field or word")
    return obj


def rational(x):
    if type(x) not in (int, str):
        raise ValueError("use integers or rational strings")
    return Fraction(x)


def check(obj):
    if type(obj) is not dict or set(obj) != {"z", "terms"}:
        raise ValueError("expected z and terms")
    z = rational(obj["z"])
    terms = obj["terms"]
    if z == 0 or type(terms) is not dict or not terms:
        raise ValueError("need nonzero z and a nonempty charge")
    residual = {}
    for w, a in terms.items():
        if not w or w.strip("I") != w or not valid(w):
            raise ValueError(f"not a canonical word: {w!r}")
        c = rational(a)
        if not c:
            raise ValueError("omit zero coefficients")
        for u, b, k in column(w):
            residual[u] = residual.get(u, 0) + c*b*z**k
    for u, v in residual.items():
        if v:
            raise ValueError(f"nonzero transformed residual on {u!r}: {v}")
    r = max(map(len, terms))
    return f"non-scalar charge at z={z}, range {r}, all N >= {2*(r+2)+1}"


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).with_name("minus.json")
    if len(sys.argv) > 2:
        sys.exit("usage: verify.py [candidate.json]")
    try:
        data = json.loads(path.read_text(), object_pairs_hook=unique)
        print(check(data))
    except (ValueError, ZeroDivisionError, OSError) as exc:
        sys.exit(f"REJECT: {exc}")
