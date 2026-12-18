import json
from copy import deepcopy
from fractions import Fraction as F
from pathlib import Path
from generate import generate
from verify import confirm


def must_fail(row, profiles):
    try:
        confirm(row, profiles)
    except AssertionError:
        return 1
    raise ValueError("bad certificate passed")


row = json.loads(Path(__file__).with_name("claims.json").read_text())[4]
m, a, n, h, L, H = row
curves = [generate(F(m), F(a) + j * F(h), n) for j in (-1, 0, 1)]
confirm(row, curves)
count = 0
for i, value in (
    (0, "1"),
    (0, "-0.1"),
    (1, "0"),
    (2, False),
    (3, "0"),
    (3, a),
    (4, "0.53"),
    (5, "0.50"),
):
    bad = row.copy()
    bad[i] = value
    count += must_fail(bad, curves)
for k in range(3):
    for j, i, value in (
        (0, 0, 1),
        (0, -1, 2**44 - 1),
        (0, 1, 0),
        (1, -1, 1),
        (1, 0, 0),
        (1, 2, -1),
        (1, 5, True),
        (1, 7, 2**44),
    ):
        bad = deepcopy(curves)
        bad[k][j][i] = value
        count += must_fail(row, bad)
    bad = deepcopy(curves)
    bad[k][0].pop()
    count += must_fail(row, bad)
# Try profiles with the wrong neck radius and a different potential.
count += must_fail(row, curves[::-1])
count += must_fail(["0"] + row[1:], curves)
print("rejected", count, "corrupt records, profiles or claims")
