"""Certify an initial range for Wei's quarter bound by exact contact counts."""

from math import comb
from pathlib import Path
import json
import sys


def witness_counts(n):
    # horizon m=2n-1. Each position contributes two independent signs.
    m = 2 * n - 1
    ballot = [comb(i, i // 2) for i in range(m + 1)]
    end = [p << i for i, p in enumerate(ballot)]
    gap = [p * p for p in ballot]

    def hits(stride):
        # first marked hit term, via inclusion-exclusion on all earlier hits
        tail = [0] * (m + 1)
        for k in range(0, m + 1, stride):
            tail[k] = end[k] - sum(tail[i] * gap[k - i] for i in range(0, k, stride))
        # only odd horizons needed
        return [
            sum(tail[i] * end[k - i] for i in range(0, k + 1, stride))
            for k in range(1, m + 1, 2)
        ]

    return [2 * even - any_hit for even, any_hit in zip(hits(2), hits(1))]


def unique(items):
    if len(items) != len(dict(items)):
        raise ValueError("duplicate key")
    return dict(items)


def check(raw):
    obj = json.loads(raw, object_pairs_hook=unique)
    if type(obj) is not dict or set(obj) != {"through", "brackets", "next_misses"}:
        raise ValueError("schema")
    n = obj["through"]
    if type(n) is not int or not 1 <= n <= 1024:
        raise ValueError("through")
    if type(obj["next_misses"]) is not bool:
        raise ValueError("flag")
    rows = obj["brackets"]
    if type(rows) is not list or not 1 <= len(rows) <= n + 1:
        raise ValueError("brackets")
    seen = set()
    for row in rows:
        if (
            type(row) is not list
            or len(row) != 2
            or any(type(j) is not int for j in row)
        ):
            raise ValueError("pair")
        k, x = row
        if not 1 <= k <= n + 1 or k in seen or not 0 <= x <= 10**12:
            raise ValueError("row range")
        seen.add(k)
    w = witness_counts(n + 1)
    if any(y < 1 << (4 * i) for i, y in enumerate(w[:n])):
        raise ValueError("shortfall")
    if (w[-1] < 1 << (4 * n)) != obj["next_misses"]:
        raise ValueError("boundary")
    for k, x in rows:
        if (10**12 * w[k - 1]) >> (4 * k - 2) != x:
            raise ValueError("incorrect bracket")
    return n, w


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: verify.py range.json")
    try:
        n, w = check(Path(sys.argv[1]).read_bytes())
    except (ValueError, OSError, RecursionError) as e:
        sys.exit(f"rejected: {e}")
    print("quarter bound via opposite-parity contacts through", n)
    for j in (n, n + 1):
        print(
            "size",
            j,
            "contact probability times 10^12, floored:",
            (10**12 * w[j - 1]) >> (4 * j - 2),
        )
