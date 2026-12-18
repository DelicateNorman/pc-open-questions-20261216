"""Check overlapping certificates, including branch failures and false bounds."""

import json
from pathlib import Path
from verify import verify, isolate, no_duplicates
from generate import build


def reject(case):
    try:
        verify(case)
    except ValueError:
        return 1
    raise AssertionError(case)


if __name__ == "__main__":
    cases = json.loads(
        Path(__file__).with_name("cases.json").read_text(),
        object_pairs_hook=no_duplicates,
    )
    total = 0
    for c in cases:
        m, n = c["m"], c["n"]
        assert build(m, n) == c
        lo, hi = verify(c)
        a, b = c["scaled_gap"]
        for change in (
            {"r": c["r"][::-1]},
            {"m": True},
            {"n": n + 1},
            {"n": 0},
            {"r": [[1, 10], [1, 9]]},
            {"r": [[0, 1], [3, 1]]},
            {"scaled_gap": [[a[0] - 1, a[1]], a]},
            {"scaled_gap": [b, [b[0] + 1, b[1]]]},
            {"scaled_gap": [[1, 0], b]},
            {"r": [[1.2, 1], [2, 1]]},
            {"extra": 0},
        ):
            total += reject(c | change)
    # A true bracket does not suffice when the first mass is positive.
    total += reject(
        dict(
            m=1,
            n=17,
            r=[[v.numerator, v.denominator] for v in isolate(1, 17)],
            scaled_gap=[[1, 1], [17, 1]],
        )
    )
    print(len(cases), "certified; rejected", total)
    for m, n in [(2, 20), (3, 26)]:
        lower, upper = verify(build(m, n))
        print(m, n, float(lower), float(upper))
