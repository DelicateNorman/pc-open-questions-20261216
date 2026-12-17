"""Check a strict upper bound using integer Laurent coefficients packed in one variable."""

import argparse
from fractions import Fraction
import json
from pathlib import Path
from flint import fmpz_poly as Poly


def read(obj):
    fields = {"scale", "coefficients", "upper"}
    if type(obj) is not dict or set(obj) != fields:
        raise ValueError("wrong fields")
    base = obj["scale"]
    if type(base) is not int or not 1 <= base <= 10**22:
        raise ValueError("invalid scale")
    u = obj["upper"]
    if (
        type(u) is not list
        or len(u) != 2
        or not all(type(x) is int and 0 < x <= 10**24 for x in u)
    ):
        raise ValueError("expected a positive rational bound as a pair")
    a = {(0, 0): base}
    rows = obj["coefficients"]
    if type(rows) is not list or not 1 <= len(rows) <= 320:
        raise ValueError("wrong number of orbit representatives")
    for row in rows:
        if (
            type(row) is not list
            or len(row) != 3
            or not all(type(x) is int for x in row)
        ):
            raise ValueError("expected triples of integers")
        m, n, v = row
        if not 1 <= m <= 32 or not 0 <= 2 * n <= m or not 0 < abs(v) < base:
            raise ValueError("invalid orbit")
        orbit = set()
        for j in range(6):
            orbit.update([(m, n), (m - n, -n)])
            m, n = m - n, m
        if set(a).intersection(orbit):
            raise ValueError("duplicate orbit")
        a.update({p: v for p in orbit})
    if sum(map(abs, a.values())) >= 2 * base:
        raise ValueError("insufficient positivity margin")
    return a, Fraction(*u)


def jet_sums(a):
    K = max(max(abs(m), abs(n)) for m, n in a)
    step = 6 * K + 1
    shift = K * (1 + step)

    def jet(p, q):
        c = [0] * (2 * shift + 1)
        for (m, n), w in a.items():
            c[m + step * n + shift] = w * (2 * m - n) ** p * n**q
        return Poly(c)

    g, x, y, h, k, w = (
        jet(*pq) for pq in [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]
    )
    g2 = g * g
    x2 = x * x
    y2 = y * y
    B = g * h - x2
    E = g * k - x * y
    H = g * w - y2
    L = g2 * jet(3, 0) - 3 * g * h * x + 2 * x2 * x
    M = g2 * jet(2, 1) - g * (h * y + 2 * k * x) + 2 * x2 * y
    P = g2 * jet(1, 2) - g * (w * x + 2 * k * y) + 2 * y2 * x
    W = g2 * jet(0, 3) - 3 * g * w * y + 2 * y2 * y
    I = -g2 * g2 * (x2 + 3 * y2)
    Q = g2 * (B * B + 6 * E * E + 9 * H * H)
    D = 12 * (B**3 + 9 * B * E * E + 27 * H * E * E + 27 * H**3) - (
        L * L + 9 * M * M + 27 * P * P + 27 * W * W
    )
    return tuple(int(p[6 * shift]) for p in (I, Q, D))


def unique(items):
    if len(dict(items)) != len(items):
        raise ValueError("duplicate JSON key")
    return dict(items)


def check(obj):
    a, u = read(obj)
    I, Q, D = jet_sums(a)
    if min(I, Q) <= 0:
        raise ValueError("degenerate profile")
    value = Fraction(I * D, Q * Q)
    if value >= u:
        raise ValueError("strict upper bound failed")
    return value


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument(
        "file", type=Path, nargs="?", default=Path(__file__).with_name("witness.json")
    )
    try:
        case = json.loads(cli.parse_args().file.read_text(), object_pairs_hook=unique)
        value = check(case)
    except (ValueError, OSError) as err:
        cli.error(str(err))
    print("Exact ratio", value)
    print("Strictly below", Fraction(*case["upper"]))
