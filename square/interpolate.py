"""Second evaluation of the small polynomial system, by interpolation."""
import json
from itertools import combinations, islice
from flint import fmpq_mat, fmpq_poly as P
from rank import BASE, build, eliminate

cert = json.loads((BASE / "piv8.json").read_text())
keys = [k for k, w in cert["pivots"]] + cert["extra"]
W, rows = build(8, keys)
pivots = {}
for k, w in cert["pivots"]:
    row = eliminate(rows[k], pivots)
    v = row.pop(w)
    pivots[w] = (len(pivots), v.degree(), {j: a/v.leading_coefficient() for j, a in row.items()})
free = [w for w in W if w not in pivots]
A = []
for k in cert["extra"]:
    eq = eliminate(rows[k], pivots)
    A.append([eq.get(w, P()) for w in free])
g = P()
z = P([0,1])
for block in islice(combinations(A, len(free)), 43):
    bound = sum(max(0, *(p.degree() for p in col)) for col in zip(*block))
    det, basis = P(), P([1])
    for t in range(bound+1):
        sample = fmpq_mat([[v(t) for v in row] for row in block]).det()
        det += basis*((sample-det(t))/basis(t))
        basis *= z-t
    g = g.gcd(det)
print("independent determinant interpolation:", g.factor())
if g != z**45*(1+z)**6:
    raise RuntimeError("different gcd")
