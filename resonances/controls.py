"""Negative controls including a design that defeated a uniform scan."""
from copy import deepcopy
from pathlib import Path
import json

from verify import certify, unique

folder = Path(__file__).parent
cases = json.loads((folder/'examples.json').read_text())
bad = [None, [], {}, json.loads((folder/'missed.json').read_text())[0]]
a = cases[0]
for field, values in [
        ("bound", [0, 1, 4594000, 2.4, 10**9, True]),
        ("scale", [0, False, 10000001, 1e13]),
        ("modes", [[], [1], [[3, 4]], a["modes"]*20, "table"])]:
    bad.extend(dict(a, **{field: v}) for v in values)
for j in range(3):
    for v in (0, -1, 1.5, True, 10**17):
        b = deepcopy(a)
        b['modes'][0][j] = v
        bad.append(b)
for c in cases[1:]:
    bad.append(dict(c, bound=c['bound']-2000))
for c in bad:
    try:
        certify(c)
    except ValueError:
        continue
    raise AssertionError(c)
try:
    json.loads('{"bound":1,"bound":2}', object_pairs_hook=unique)
except ValueError:
    pass
else:
    raise AssertionError("duplicate")
print(len(bad)+1, "invalid or overstated certificates rejected")
