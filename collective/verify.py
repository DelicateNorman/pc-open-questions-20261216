"""Verify fixed examples for the flat anticommuting family with integer scores."""

import json
from functools import cache
from pathlib import Path
import sys

cases = [
    [1, 1, 1, 2],
    [1, 2, 7, 10],
    [1, 3, 7, 10],
    [2, 1, 1, 2],
    [2, 2, 1, 2],
    [2, 3, 1, 2],
    [3, 1, 2, 5],
    [3, 2, 2, 5],
    [3, 3, 2, 5],
    [3, 3, 1, 3],
    [3, 3, 1, 5],
    [4, 2, 1, 3],
]


@cache
def expected(n, k, p, q):
    if p < 1 or 2 * n * p * p > q * q:
        raise ValueError("not a state")
    return k * p * q ** (k - 1) + (k // 2) * max(
        0, 2 * n * p * p - 2 * p * q
    ) * q ** max(k - 2, 0)


def verify(raw):
    data = json.loads(raw)
    if type(data) is not list or len(data) != len(cases):
        raise ValueError("case list")
    for row, case in zip(data, cases):
        if (
            type(row) is not list
            or any(type(x) is not int for x in row)
            or row != case + [expected(*case)]
        ):
            raise ValueError("formula or schema mismatch")


def check(raw):
    from enumerate_words import solve

    verify(raw)
    count = 0
    for n, k, p, q, v in json.loads(raw):
        w, visits = solve(n, k, p, q)
        if v != w:
            raise ArithmeticError("exact maximum differs")
        count += visits
        print(n, k, p, q, v, q**k, visits, flush=True)
    print("total nodes", count)


if __name__ == "__main__":
    path = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).with_name("cases.json")
    )
    check(path.read_text())
