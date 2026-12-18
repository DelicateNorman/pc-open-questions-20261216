import json
from pathlib import Path
from fractions import Fraction as F
from verify import parameters
from modes import check
from minors import coeff, signs


def reject(f, *args):
    try:
        f(*args)
    except AssertionError:
        return 1
    raise ValueError("incorrect acceptance")


def change(row, j, t):
    return row[:j] + [t] + row[j + 1 :]


root = Path(__file__).parent
row = json.loads((root / "bounds.json").read_text())[0]
modes = json.loads((root / "disks.json").read_text())
n = 0
for j, t in (
    (0, "0"),
    (0, "1"),
    (1, 110),
    (1, True),
    (2, 120),
    (3, 37000),
    (4, 18),
    (5, 10),
    (6, "-1"),
    (7, "40000"),
    (8, "0"),
    (9, "300"),
):
    n += reject(parameters, change(row, j, t))
N, d, lo, hi, cut, test = parameters(row)
c = coeff(N, d.numerator, d.denominator)
n += reject(signs, c, N, d, hi, hi + 1, cut, test)
n += reject(signs, c, N, d, lo - 1, lo, cut, test)
n += reject(signs, c, N, d, lo, hi, cut, F(20))
for j, t in (
    (0, "1.01"),
    (1, "-5"),
    (2, "0"),
    (3, "0"),
    (4, "0"),
    (5, "0.00000001"),
    (6, "0"),
    (7, 40),
    (8, 18),
    (9, 12),
    (10, "growing-pair"),
    (4, "61.98948"),
    (5, "118.04"),
):
    bad = change(modes[0], j, t)
    if j == 4 and t.startswith("61"):
        bad[-1] = "growing-pair"
    n += reject(check, bad)
n += reject(check, change(modes[1], 4, "-0.00000200"))
n += reject(check, change(modes[2], 2, "115275.22"))
print("rejected", n, "bad bounds, scaling parameters and temporal claims")
