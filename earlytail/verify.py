"""Exact witness checker: two absorbing neighboring gates, independent of determinant method."""

from fractions import Fraction as F
from pathlib import Path
import json
import sys


def need(ok, why):
    if not ok:
        raise ValueError(why)


def rational(pair):
    need(
        type(pair) is list and len(pair) == 2 and all(type(x) is int for x in pair),
        "rational",
    )
    need(pair[1] > 0, "denominator")
    return F(*pair)


def params(obj):
    need(
        type(obj) is dict
        and set(obj) == {"r", "shortcut", "delays", "affinity_below", "third_below"},
        "fields",
    )
    r = rational(obj["r"])
    d = rational(obj["shortcut"])
    delays = obj["delays"]
    need(0 < r < 1 and d > 0, "bias or shortcut")
    need(
        type(delays) is list
        and 2 <= len(delays) <= 512
        and all(type(x) is int and x > 0 for x in delays),
        "delays",
    )
    return r, d, delays


def logbound(r, n, terms=32):
    # atanh variable; direct upper bound on the positive tail
    y = (1 - r) / (1 + r)
    return (
        2
        * n
        * (
            sum(y ** (2 * j + 1) / (2 * j + 1) for j in range(terms))
            + y ** (2 * terms + 1) / ((2 * terms + 1) * (1 - y * y))
        )
    )


def moments(r, d, delays):
    n = len(delays)
    sites = range(1 - n, n)

    # Local equations multiplied by the clock delay for each transient site.
    def solve(rhs):
        main = [1 + r] * len(sites)
        main[n - 1] += d * (1 + r**n)
        b = list(rhs)
        for i in range(1, len(b)):
            k = r / main[i - 1]
            main[i] -= k
            b[i] += k * b[i - 1]
        b[-1] /= main[-1]
        for i in reversed(range(len(b) - 1)):
            b[i] = (b[i] + b[i + 1]) / main[i]
        need(all(v > 0 for v in b), "solution")
        # Check against the full, uneliminated equations.
        ext = [0] + b + [0]
        for j, x in enumerate(sites):
            z = (
                (1 + r + (d * (1 + r**n) if x == 0 else 0)) * b[j]
                - r * ext[j]
                - ext[j + 2]
            )
            need(z == rhs[j], "linear system")
        return b

    values = [F(1)] * len(sites)
    ans = []
    for k in (1, 2, 3):
        values = solve([k * delays[x % n] * v for x, v in zip(sites, values)])
        ans.append(values[n - 1])
    return ans


def check(obj):
    r, d, delays = params(obj)
    n = len(delays)
    A = rational(obj["affinity_below"])
    U = rational(obj["third_below"])
    need(U < 0, "strict negative bound required")
    need(logbound(r, n) < A, "affinity bound")
    a, b, g = moments(r, d, delays)
    v = b / a**2 - 1
    u = g / a**3 - 3 * b / a**2 + 2
    c = (1 + r**n) / (1 - r**n)
    z = c**2 - 1
    value = (u + 3 * z * v + z * (3 * z + 2)) / c**2
    need(v > 0 and value < U, "third cumulant bound")
    return value


def unique(pairs):
    need(len(dict(pairs)) == len(pairs), "duplicate field")
    return dict(pairs)


def read(path):
    data = json.loads(Path(path).read_text(), object_pairs_hook=unique)
    need(type(data) is list and data, "nonempty list")
    return data


if __name__ == "__main__":
    for obj in read(sys.argv[1]):
        val = check(obj)
        print(
            len(obj["delays"]),
            "certified",
            obj["affinity_below"],
            obj["third_below"],
            "value (rounded)",
            float(val),
        )
