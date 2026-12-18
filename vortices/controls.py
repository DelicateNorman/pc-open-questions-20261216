"""Check analytic constants, false numerical claims and schema failures."""

import json
from fractions import Fraction as Q
from pathlib import Path
from verify import check, unique


def reject(f):
    try:
        f()
    except ValueError:
        return
    raise AssertionError("false or malformed claim accepted")


cap = Q(137, 1000)
assert 1 - 3 * sum(Q(1, j * 4**j) for j in range(1, 8)) < cap
a, b, c = 7 - 48 * cap, -24 * (1 - 6 * cap), 24 * (1 - 4 * cap)
assert a > 0 and b * b - 4 * a * c < 0

d = json.loads(Path(__file__).with_name("witness.json").read_text())
zero = dict(b=0, phase=0, scale=1, orbit_coeffs=[0])
assert check(zero, Q(3, 4))[-1] == Q(1, 2)
reject(lambda: check(zero, Q(1, 2)))
reject(lambda: check(d, Q(23675, 10**6)))
reject(lambda: json.loads('{"phase":1,"phase":2}', object_pairs_hook=unique))

mutants = [
    dict(scale=0),
    dict(b=3),
    dict(b=5.0),
    dict(extra=True),
    dict(orbit_coeffs=d["orbit_coeffs"][:-1]),
    dict(phase=False),
    dict(orbit_coeffs=[1.5] * 36),
    dict(scale=1),
    dict(phase=-d["phase"]),
    dict(phase=0),
    dict(orbit_coeffs=[-u for u in d["orbit_coeffs"]]),
    dict(orbit_coeffs=list(reversed(d["orbit_coeffs"]))),
]
for changes in mutants:
    reject(lambda: check(dict(d, **changes), Q(3, 125)))
doubled = dict(
    d,
    scale=2 * d["scale"],
    phase=2 * d["phase"],
    orbit_coeffs=[2 * x for x in d["orbit_coeffs"]],
)
assert check(doubled, Q(3, 125)) == check(d, Q(3, 125))
print(
    "N-uniform discriminant",
    b * b - 4 * a * c,
    ";",
    len(mutants) + 3,
    "rejections, zero and doubled controls passed",
)
