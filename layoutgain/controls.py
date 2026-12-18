"""Reject malformed inputs and test both the threshold and the cut savings."""

import json
from pathlib import Path
from math import comb
from fractions import Fraction as F
from itertools import product
from verify import certify, crossing, unique


def rejects(data):
    try:
        certify(data)
    except ValueError:
        return 1
    raise AssertionError("unexpected acceptance")


if __name__ == "__main__":
    assert 500**2 * 64 * comb(128, 64) ** 2 > 281**2 * 16**64
    for x in (99, 100):
        assert 2 * x * F(281, 500) ** 2 > (4 + F(2 * x + 1, 51)) ** 2
    total = 0
    data = json.loads(
        Path(__file__).with_name("profiles.json").read_text(), object_pairs_hook=unique
    )
    for case in data:
        k, d, g = certify(case)
        # Independent mean absolute difference by summing over the binomial law.
        e = (
            F(sum(abs(2 * j - d) * comb(d, j) for j in range(d + 1)), 1 << d)
            if d < 2000
            else None
        )
        if e is not None:
            assert g == 1 - (k + 4 - F(*case["delta"]) * e / 2) / k
        v = case["first"]
        for changes in (
            {"gain": [g.numerator + 1, g.denominator]},
            {"gain": [0, 1]},
            {"gain": [1, 0]},
            {"delta": [2, 1]},
            {"delta": [True, 1]},
            {"delta": [0, 3]},
            {"second": v},
            {"second": [[0, k]]},
            {"first": [[0, 1]] + v[1:]},
            {"first": [[0, 2], [1, 1], [0, k - 3]]},
            {"first": [[0, 2], [2, 1], [-2, 1], [0, k - 4]]},
            {"first": v + [[0, 1]]},
            {"first": []},
            {"other": 1},
        ):
            total += rejects(case | changes)
    print("integer thresholds OK; false or malformed inputs rejected", total)
    for gap in (0, 1):
        profile = [0, 0, 1] + [0] * gap + [-1, 0, 0]
        aa = crossing(profile)
        bb = crossing([-i for i in profile])
        d = len(aa ^ bb)
        total = sum(abs(sum(vals)) for vals in product([-1, 1], repeat=d))
        assert total == d * comb(d, d // 2)
        print("full sign enumeration", 2**d, "absolute difference", F(total, 2**d))
