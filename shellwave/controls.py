"""False bounds and malformed inputs."""
from fractions import Fraction as F
import json
from pathlib import Path

from verify import enclosure, unique

v = json.loads(Path(__file__).with_name("pulse.json").read_text())
bad = [[], None, {}, dict(v, extra=1), dict(v, scale=True), dict(v, scale=10**16)]
for value in [[], [0, 1], [0, 1.5], v['coefficients'][1:]]:
    bad.append(dict(v, coefficients=value))
for i, value in [(0, 1), (21, v['scale']-1), (1, -1), (1, True), (1, 4.0),
                 (5, v['coefficients'][6]), (10, v['scale']+1)]:
    c = list(v['coefficients'])
    c[i] = value
    bad.append(dict(v, coefficients=c))
for case in bad:
    try:
        enclosure(case)
    except ValueError:
        continue
    raise AssertionError(case)
try:
    json.loads('{"scale":1,"scale":2}', object_pairs_hook=unique)
except ValueError:
    pass
else:
    raise AssertionError("duplicate")
lo, hi, _ = enclosure(v)
assert lo > F("1.13030709900")**2 and hi < F("1.13030709901")**2
# An exactly linear H over three units gives a much larger action.
w = dict(scale=21, coefficients=list(range(22)))
low, _, _ = enclosure(w)
assert low > F("1.14")**2
print(len(bad)+1, "invalid records or duplicate keys rejected")
print("two false action ceilings excluded by rational lower bounds")
