"""Exact solvable boundaries and damaged inputs."""

from walk import bridge
from verify import check, unique
import json
from pathlib import Path
from fractions import Fraction as Q
from math import comb
from copy import deepcopy


def reject(fn):
    try:
        fn()
    except ValueError:
        return
    raise AssertionError("incorrect certificate accepted")


for m in range(1, 11):
    z, h, q = bridge([1], m)
    assert z == comb(2 * m, m)
    assert q == Q(2 * m + 1, 12)
    for k, r in enumerate(h):
        assert Q(sum(i * i * v for i, v in enumerate(r)), z) == Q(
            k * (2 * m - k), 2 * m - 1
        )

# Free group on two letters: radial recursion for weights per vertex.
at = [[1] + [0] * 16]
for t in range(1, 17):
    old = at[-1] + [0]
    at.append([4 * old[1]] + [old[j - 1] + 3 * old[j + 1] for j in range(1, 17)])
sizes = [1] + [4 * 3 ** (j - 1) for j in range(1, 17)]
for m in range(1, 9):
    z, h, q = bridge([1, 1], m)
    assert z == at[2 * m][0]
    for k, r in enumerate(h):
        assert r == [sizes[j] * at[k][j] * at[2 * m - k][j] for j in range(k + 1)]

d = json.loads(Path(__file__).with_name("claims.json").read_text())[1]
reject(lambda: json.loads('{"half":3,"half":4}', object_pairs_hook=unique))
bad = [
    dict(weights=[1, 2, 0, 4]),
    dict(weights=[1, 2, -3, 4]),
    dict(weights=[True, 2, 3, 4]),
    dict(weights=[1, 3, 2, 4]),
    dict(weights=[]),
    dict(half=0),
    dict(half=4.0),
    dict(partition=1),
    dict(partition=float(d["partition"])),
    dict(cuts=d["cuts"][:-1]),
    dict(square=[1, 0]),
    dict(square=[1, 1]),
    dict(extra=1),
]
for change in bad:
    reject(lambda: check(dict(d, **change)))
for k in range(2, 5):
    trial = deepcopy(d)
    trial["cuts"][k][k] -= 1
    trial["cuts"][k][k - 2] += 1
    reject(lambda: check(trial))

check(dict(d, weights=d["weights"][::-1]))
z = 2 ** (2 * d["half"])
check(
    dict(
        d,
        weights=[2 * x for x in d["weights"]],
        partition=z * d["partition"],
        cuts=[[z * c for c in r] for r in d["cuts"]],
    )
)
print(
    "Line: 10 lengths. Tree: 8 lengths.",
    len(bad) + 4,
    "rejections. Weight reflection and common rescaling passed.",
)
