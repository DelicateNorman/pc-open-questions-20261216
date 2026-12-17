"""Adversarial checks and independent comparison with a longer positive series."""

import json
from copy import deepcopy
from fractions import Fraction as Q
from pathlib import Path

from verify import exp_upper, unique, verify


def reject(f):
    try:
        f()
    except ValueError:
        return
    raise AssertionError("accepted a negative control")


d = json.loads(Path(__file__).with_name("example.json").read_text())
t, b, c = verify(d)
assert (t, c) == (3, 4)
for k in range(1, 101):
    z = Q(k, 100)
    term = s = Q(1)
    for n in range(1, 49):
        term *= z / n
        s += term
    assert s + term > s and s + term < exp_upper(z) < s + Q(1, 10**13)

mutations = [
    ("claim", "5"),
    ("claim", "-1"),
    ("error", "1/0"),
    ("claim", "4e0"),
    ("error", 1),
    ("weight", "0"),
    ("weight", "3/2"),
    ("weight", "3"),
    ("slabs", []),
    ("energy", ["3", "1"]),
    ("test", ["0", "1", "2", "3"]),
    ("test", ["4", "2", "5", "0"]),
    ("error", "1/100"),
    ("spurious", "1"),
]
for key, x in mutations:
    trial = deepcopy(d)
    trial[key] = x
    reject(lambda: verify(trial))

for j in range(len(d["slabs"])):
    for row in [
        ["1/2", "201/100", "0"],
        ["0", "1", "0"],
        ["1/2", "1", "1/2"],
        ["1/2", "2"],
        ["1/2", "2", "-1"],
    ]:
        trial = deepcopy(d)
        trial["slabs"][j] = row
        reject(lambda: verify(trial))

reject(lambda: json.loads('{"error":"1","error":"0"}', object_pairs_hook=unique))

# When the connection discrepancy dominates, using q alone would accept 4.
trial = deepcopy(d)
trial["test"] = ["22/7", "2000", "1", "47/5"]
reject(lambda: verify(trial))
# A weaker lower bound is also a valid claim.
assert verify(dict(d, claim="3"))[:2] == (t, b)
print(
    "100 rational exponential cross-checks;",
    len(mutations) + 5 * len(d["slabs"]) + 2,
    "rejections; weaker bound passed",
)
