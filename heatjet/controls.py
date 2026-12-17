"""Small cases, invalid certificates and the fifth-harmonic test."""

from copy import deepcopy
from fractions import Fraction as F
import json
from pathlib import Path
import sys
from verify import check, unique
from lower import original, improve, source

v = {"scale": 100, "coefficients": [[1, 0, 1]], "upper": [2, 1]}
bad = [
    None,
    {},
    [],
    dict(v, extra=True),
    dict(v, scale=True),
    dict(v, scale=-1),
    dict(v, scale=10**25),
    dict(v, upper=[1, 0]),
    dict(v, upper=["1", 2]),
    dict(v, upper=[1, 2]),
    dict(v, coefficients=[]),
]
for e in (
    [0, 0, 2],
    [1, 1, 1],
    [1, 0, 1],
    [3, -1, 2],
    [2, 0, 0],
    [3, 1, 10**5],
    [33, 0, 1],
    [2, 1, 20],
    [4, 2, False],
    [1, 0, 0.1],
    [1, 3],
):
    bad.append(dict(v, coefficients=v["coefficients"] + [e]))

for c in bad:
    try:
        check(c)
    except ValueError:
        continue
    raise AssertionError(c)
try:
    json.loads('{"scale":6,"scale":8}', object_pairs_hook=unique)
except ValueError:
    pass
else:
    raise AssertionError("duplicate key")
base = Path(__file__).parent
real = json.loads((base / "witness.json").read_text())
try:
    check(dict(real, upper=[941766650120607, 10**15]))
except ValueError:
    pass
else:
    raise AssertionError("overstated bound accepted")
print(len(bad) + 2, "invalid or insufficient upper cases refused")
one = check(v)
for s in [1, -1]:
    candidate = dict(v, scale=10**20, coefficients=[[1, 0, 10**18], [5, 0, s]])
    assert s * (check(candidate) - one) > 0
for m, n in [(2, 0), (2, 1), (3, 0), (4, 2)]:
    assert check(dict(v, coefficients=[[m, n, 1]])) == one
print("fifth harmonic in both directions and four scaled/rotated tests passed")

AV = original(source(sys.argv[1]))
patch = json.loads((base / "adjustments.json").read_text())
for test in range(4):
    z = deepcopy(patch)
    A = z["adjustments"]
    if test == 0:
        A[0][-1] = str(F(A[0][-1]) + F(1, 10**27))
    elif test == 1:
        A.pop()
    elif test == 2:
        A.append(A[1])
    else:
        z["delta"] = str(F(z["delta"]) * 1000)
        for entry in A:
            entry[3] = str(F(entry[3]) * 1000)
    data = [(k, V, [row[:] for row in M]) for k, V, M in AV]
    try:
        improve(data, z)
    except ValueError:
        continue
    raise AssertionError("accepted invalid lower perturbation")
print(
    "single entry, omitted entry, duplicate and identity-preserving nonpositive perturbation refused"
)
