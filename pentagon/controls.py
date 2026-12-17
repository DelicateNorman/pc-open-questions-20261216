"""Exercise strict failures and exact frame changes in the Gram checker."""
from copy import deepcopy
from fractions import Fraction as F
import json

from build import record
from verify import verify, unique

v = record()
cases = [None, [], {}, dict(v, size=3), dict(v, edges=v['edges'][:4]),
         dict(v, claim="0"), dict(v, claim="1/0"), dict(v, claim=1),
         dict(v, claim="1.06787184"), dict(v, claim="1.068"),
         dict(v, test=["0"]*15), dict(v, test=["1"]+["0"]*14),
         dict(v, score_squared=["0"]*5), dict(v, score_squared=["0.26"]*5)]
for field, i, j, text in [
        ("edges", 2, 1, "999"), ("edges", 0, 0, "0.62"),
        ("metrics", 0, 1, "0.2"), ("metrics", 0, 0, "-1"),
        ("metrics", 0, 0, "0"), ("metrics", 2, 2, "0.00001"),
        ("edges", 0, 0, "1"*101)]:
    bad = deepcopy(v)
    bad[field][1][i][j] = text
    cases.append(bad)

for c in cases:
    try:
        verify(c)
    except ValueError:
        continue
    raise AssertionError("accepted bad case")
try:
    json.loads('{"test":"1","test":"2"}', object_pairs_hook=unique)
except ValueError:
    pass
else:
    raise AssertionError("duplicate key")
print(len(cases)+1, "negative checks")

# Invertible changes of frame, then zero-overlap extra orthogonal dimensions.
for scale in ((1,-3,4,2,1), (-3,2,-1,1,4)):
    data = deepcopy(v)
    for k in range(5):
        for field, factor in (("metrics",scale[k]**2),
                              ("edges",scale[k]*scale[(k+1)%5])):
            data[field][k] = [[str(F(s)*factor) for s in row] for row in v[field][k]]
        data["test"][3*k] = str(F(1,scale[k]))
    assert verify(data)==verify(v)
padded = deepcopy(v)
for row in padded["metrics"][0]:
    row.append("0")
padded["metrics"][0].append(["0","0","0","1"])
padded["edges"][0].append(["0"]*3)
for row in padded["edges"][4]:
    row.append("0")
padded["test"].insert(3,"0")
assert verify(padded)[0]==11 and verify(padded)[1:]==verify(v)[1:]
print("two equivalent frames and a mixed rank example verified")
