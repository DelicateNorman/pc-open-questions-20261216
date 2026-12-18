"""Check sufficient inequalities for explicit p=3 separations from the proofs."""

from fractions import Fraction as Q
from pathlib import Path
import sys
import json


def require(v):
    if not v:
        raise ValueError("separation test failed")


def unique(entries):
    d = dict(entries)
    require(len(d) == len(entries))
    return d


def test(text):
    d = json.loads(text, object_pairs_hook=unique)
    keys = ("eta", "epsilon", "bulge", "radial_min", "belt_max")
    require(isinstance(d, dict) and set(d) == set(keys) | {"log_inverse_gap"})
    H = d["log_inverse_gap"]
    require(type(H) is int and 1 <= H <= 10000)
    require(all(type(d[k]) is str and len(d[k]) <= 25 for k in keys))
    q, e, b, lower, upper = (Q(d[k]) for k in keys)
    require(0 < q <= Q(1, 10) and 0 < e < 1 and Q(1, 3) < b < Q(1, 2))
    require(0 < upper < lower < 1)

    # Upper bound for h^k exp(-x h) on the whole half-line h>=H
    def small(x, k=0):
        require(H * x >= k)
        return Q(H**k, 2 ** int(H * x))

    require(small(1) < Q(1, 3) and 12 * small(1, 1) < q)
    require(Q(27, 4) * 4 * 27 * small(1, 4) < (1 - 2 * q) * q)
    require((81 * small(2) / q + Q(27, 2)) * small(q) < 1)
    v = 1 - 3 * small(q)
    require(v > 0 and (1 - 2 * q) * (1 - q) * v * v >= lower)
    require(2 * (1 + e) * H > 4)
    require(2 * (1 + e) * small(b, 1) <= Q(1, 10000))
    require(8 * small(1 - b) < 3 * (1 + e))
    # Squared residual divided by lambda^2 and relative area.
    err = 24 * (18 * small(2 * e) + 3 * (250 * small(1 + b) + 36000 * small(3 * b - 1)))
    require(err < (e / (1 + e)) ** 2)
    ratio = (1 + e) ** 2 / 2 + 2 * small(1 - 2 * b) / (3 * H)
    require(ratio <= upper)
    return lower, upper, err


if __name__ == "__main__":
    p = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).with_name("parameters.json")
    )
    a, b, r = test(p.read_text())
    print("radial >=", a, "belt <=", b, "squared residual majorant (approx.)", float(r))
