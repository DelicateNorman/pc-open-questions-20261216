"""Negative and rescaling controls for the exact two-copy certificate."""

import json
from pathlib import Path
from verify import check
from fractions import Fraction as Q

r = json.loads(Path(__file__).with_name("witness.json").read_text())
lo, hi = check(json.dumps(r))
assert hi - lo == Q(1, 10**38)
scaled = dict(r, places=r["places"] + 1)
for k in ("a", "b", "x", "t"):
    scaled[k] *= 10
assert check(json.dumps(scaled)) == (lo, hi)
# A smaller precision request without changing the two witnesses.
coarse = dict(r, floor=r["floor"] // 10**33, digits=5)
left, right = check(json.dumps(coarse))
assert left < lo < hi < right
invalid = [{}, None, [], dict(r, n=2)]
for name in r:
    invalid.append({k: v for k, v in r.items() if k != name})
    invalid.append(dict(r, **{name: True}))
    invalid.append(dict(r, **{name: "10"}))
for name, value in [
    ("a", 0),
    ("a", 1),
    ("a", -r["a"]),
    ("b", 0),
    ("b", -r["b"]),
    ("b", r["b"] - 1),
    ("digits", 0),
    ("places", 151),
    ("floor", r["floor"] + 1),
    ("floor", r["floor"] - 1),
    ("x", 10**42),
    ("x", 0),
    ("x", -r["x"]),
    ("t", 0),
    ("t", 10**42),
    ("t", r["t"] + 10**30),
    ("x", r["x"] + 10**30),
    ("a", 10**181),
]:
    invalid.append(dict(r, **{name: value}))
bad = list(map(json.dumps, invalid)) + ["{", '{"a":1,' + json.dumps(r)[1:]]
for raw in bad:
    try:
        check(raw)
    except ValueError:
        continue
    raise AssertionError(raw)
print(
    "rejected",
    len(bad),
    "negative controls; accepted rescaling and independent coarsening",
)
