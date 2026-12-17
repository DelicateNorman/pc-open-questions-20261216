"""Mutation and input checks on certificates and charges."""
from fractions import Fraction
import json
from rank import BASE, certify
from verify import check, unique


def refused(f, *args, **kw):
    try:
        f(*args, **kw)
    except (ValueError, ZeroDivisionError):
        return 1
    raise RuntimeError("bad input accepted")


q = json.loads((BASE / "minus.json").read_text())["terms"]
n = 0
for w in q:
    n += refused(check, {"z": -1, "terms": dict(q, **{w: q[w]+3})})
for z in (0, 1, 2, "-1/2", True, 0.0):
    n += refused(check, {"z": z, "terms": q})
for t in ({}, {"": 1}, {"IU": 2}, {"UU": 1}, {"DX": 1}, {"UX": 1},
          {"A": 1}, {"X": 1}, {"D": 0}, {"U": "1/0"}):
    n += refused(check, {"z": -1, "terms": t})
n += refused(json.loads, '{"U":1,"U":2}', object_pairs_hook=unique)
print("invalid inputs and charges rejected:", n)
print(check({"z": "-1", "terms": {w: str(Fraction(c, 3)) for w, c in q.items()}}))
cert = json.loads((BASE / "piv4.json").read_text())
cert["pivots"][0][1] = "D"
n = refused(certify, 4, cert)
cert["extra"].append(cert["pivots"][1][0])
n += refused(certify, 4, cert)
print("invalid pivot certificates rejected:", n)
