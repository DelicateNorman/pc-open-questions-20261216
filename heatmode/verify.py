"""Exact integer verification of all-wavenumber stationary brackets."""

import json
from fractions import Fraction as F
from pathlib import Path
import sys
from minors import coeff, signs

if not __debug__:
    raise RuntimeError("Assertions required")


def parameters(row):
    d, N, Q, R, L, B, lo, hi, cut, test = row
    assert all(type(x) is int and x > 0 for x in (N, Q, R, L, B))
    assert all(type(x) is str for x in (d, lo, hi, cut, test))
    d, lo, hi, cut, test = map(F, (d, lo, hi, cut, test))
    assert 0 < d < 1 and 0 < lo < hi <= R and 0 < cut <= Q and 0 < test <= Q
    assert Q * Q > R * max(d, 1 - d)
    assert Q + B <= L * L and Q * R * (4 - d) <= (L * L - Q) * B**2
    assert 11 ** (9 * L) * 10**16 < 2 * 3**N * 4 ** (9 * L)
    return N, d, lo, hi, cut, test


def check(row):
    N, d, lo, hi, cut, test = parameters(row)
    c = coeff(N, d.numerator, d.denominator)
    return signs(c, N, d, lo, hi, cut, test)


if __name__ == "__main__":
    path = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).with_name("bounds.json")
    )
    rows = json.loads(path.read_text())
    assert type(rows) is list and rows
    for row in rows:
        count = check(row)
        print(
            "unstable fraction",
            row[0],
            "strict stationary bracket",
            row[6:8],
            "positive coefficients",
            count,
            flush=True,
        )
