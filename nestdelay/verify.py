"""Recompute a table of exact probabilities and Taylor coefficients."""

from rumer import results
from flint import fmpq as Q
from functools import cache
from pathlib import Path
import sys
import json


def check(ok):
    if not ok:
        raise ValueError("inconsistent finite table")


@cache
def expected(m):
    a, b = results(m, [Q(j, m * m) for j in (1, 2, 4)])
    check(a == [-Q(m * m, 2), Q(m * (11 * m**3 + 8 * m**2 + m - 2), 72)])
    check(1 > b[0] > b[1] > b[2] > 0)
    return [m, *map(str, a + b)]


def verify(text):
    rows = json.loads(text)
    check(isinstance(rows, list) and len(rows) == 6)
    for m, row in enumerate(rows, 1):
        check(isinstance(row, list) and len(row) == 6 and type(row[0]) is int)
        check(row == expected(m))


if __name__ == "__main__":
    p = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).with_name("values.json")
    )
    verify(p.read_text())
    print("verified 18 probabilities and 12 coefficients")
