"""Check a finite gyration calculation. No scientific packages required."""

import json
import sys
from fractions import Fraction as Q
from walk import bridge


def require(ok):
    if not ok:
        raise ValueError("invalid finite claim")


def unique(pairs):
    data = dict(pairs)
    require(len(pairs) == len(data))
    return data


def check(d):
    require(
        type(d) is dict
        and d.keys() == {"weights", "half", "partition", "cuts", "square"}
    )
    m = d["half"]
    weights = d["weights"]
    require(type(weights) is list and 1 <= len(weights) <= 8)
    require(all(type(a) is int and a > 0 for a in weights))
    require(type(m) is int and 1 <= m <= 10 and (2 * len(weights)) ** m <= 2_500_000)
    require(
        type(d["partition"]) is int
        and type(d["cuts"]) is list
        and len(d["cuts"]) == m + 1
    )
    for i, row in enumerate(d["cuts"]):
        require(
            type(row) is list
            and len(row) == i + 1
            and all(type(c) is int and c >= 0 for c in row)
        )
    require(
        type(d["square"]) is list
        and len(d["square"]) == 2
        and all(type(x) is int and x > 0 for x in d["square"])
    )
    z, rows, q = bridge(weights, m)
    require(d["partition"] == z and d["cuts"] == rows and Q(*d["square"]) == q)
    return weights, m, z, q


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf8") as f:
        cases = json.load(f, object_pairs_hook=unique)
    require(type(cases) is list and cases)
    for case in cases:
        print(*check(case))
