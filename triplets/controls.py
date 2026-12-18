"""Robustness is not a pairwise property. Include malformed-input tests."""

from itertools import combinations
import json
from verify import verify, profile, unique
from graft import graft, seed


def reject(f):
    try:
        f()
    except ValueError:
        return
    raise AssertionError("unexpected acceptance")


H = seed(5, range(3))
S = seed(3, range(3))
F = graft(H, S, (0, 3, 2))
assert profile(dict(labels=F)) == (3, [1, 0, 0])
for pair in combinations(F, 2):
    assert verify(dict(labels=list(pair))) == (7, 2)

# An additive but nonrigid example and a nonlinear two-label example.
T = seed(5, range(5))
assert profile(dict(labels=T)) == (15, [0, 0, 0])
U = [[[0, 0, 0], [1, 1, 1]], [[0, 0, 1], [1, 1, 0]]]
assert profile(dict(labels=U)) == (2, [0, 0, 2])

bad = [
    F,
    T,
    U,
    [],
    [[]],
    [S[0], S[0]],
    [S[0], S[1][:-1]],
    [[[0, 0, True]]],
    [[[1, 0, 0]]],
    [[[0, 1, 0], [0, 0, 1]]],
    [[[0, 0, 0, 0]]],
    [[[0, 0, 0.0]]],
]
for X in bad:
    reject(lambda: verify({"labels": X}))
reject(lambda: verify({"labels": H, "extra": 1}))
reject(lambda: json.loads('{"labels":[],"labels":[]}', object_pairs_hook=unique))
assert verify(dict(labels=[list(reversed(M)) for M in reversed(S)])) == (3, 3)
print(len(bad) + 2, "rejections; order invariance and all three two-label tests passed")
