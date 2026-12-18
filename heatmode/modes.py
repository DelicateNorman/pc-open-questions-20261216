"""Certify a temporal zero inside a proposed complex disk, at one wave number."""

from flint import acb, acb_poly, arb, ctx
from fractions import Fraction as F
from minors import graph
from pathlib import Path
from collections import defaultdict
import sys
import json

if not __debug__:
    raise RuntimeError("assertions required")
ctx.prec = 400


def ball(r):
    return arb(r.numerator) / r.denominator


def determinant(d, q, R, p, x, y, r, N):
    lam = acb_poly([acb(ball(x), ball(y)), acb(ball(r))])
    aq = acb(ball(q))
    adv = [acb_poly([aq]), lam * acb(ball(1 / p)) + aq, lam + aq]
    const = acb(ball(R * q * (1 - d)))
    slope = acb(ball(-R * q))
    G = graph()
    start = (2, 3, 5)
    end = (0, 1, 4)
    prev = defaultdict(acb_poly)
    prev[start] = acb_poly([1])
    now = defaultdict(acb_poly)
    out = acb_poly()
    for n in range(N + 1):
        out += prev.get(end, acb_poly())
        nxt = defaultdict(acb_poly)
        for S, z in prev.items():
            for U, k, h in G[S]:
                if k == 0:
                    now[U] += z if h == 1 else -z
                if k == 1:
                    s = next(i for i in S if i not in U)
                    now[U] += adv[s // 2] * z
                if k == 2:
                    now[U] += z * const
                    nxt[U] += z * slope
        prev = {s: v * acb(arb(1) / (n + 1)) for s, v in now.items()}
        now = nxt
    return out


def check(row):
    *data, N, L, B, kind = row
    assert len(data) == 7 and all(type(x) is str for x in data)
    d, q, R, p, x, y, r = map(F, data)
    assert 0 < d < 1 and min(q, R, p, r) > 0
    assert all(type(z) is int and z > 0 for z in (N, L, B))
    Q = q + (abs(x) + abs(y) + r) * max(1, 1 / p)
    assert Q + B <= L * L and R * q * (4 - d) <= (L * L - Q) * B**2
    assert 11 ** (9 * L) * 10**16 < 2 * 3**N * 4 ** (9 * L)
    assert abs(x) > r and (not y or abs(y) > r)
    assert kind == ("growing" if x > 0 else "decaying") + ("-pair" if y else "-real")
    P = determinant(d, q, R, p, x, y, r, N)
    err = (
        P[0].abs_upper() + sum(z.abs_upper() for z in P.coeffs()[2:]) + arb(1) / 10**16
    )
    signal = P[1].abs_lower()
    assert signal > err
    return signal / err


if __name__ == "__main__":
    path = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).with_name("disks.json")
    )
    rows = json.loads(path.read_text())
    assert type(rows) is list and rows
    for row in rows:
        ratio = check(row)
        print(*row[:7], row[-1], "linear / error", ratio.str(8))
