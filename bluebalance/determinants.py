"""Replay the mass bounds with forward tridiagonal determinants and independent series."""

import json
from math import factorial
from fractions import Fraction as Q
from pathlib import Path

T = Q(12, 7)


def resolvent(a, x, d, e, n):
    # First diagonal element of the inverse, via two determinants.
    # Diagonal a,1,...; lower entries -b_i, upper entries 1.
    def determinant(start):
        p, q = 0, 1
        for i in range(start, n + 1):
            dim = e if i % 2 == 0 else d
            edge = i * x * (1 if not dim else max(Q(0), 1 - Q(i + 1, dim)))
            p, q = q, (1 if i % 2 else a) * q + edge * p
        return q

    return determinant(1) / determinant(0)


def series(y, n, step):
    v = sum(y**i / factorial(i) for i in range(n))
    return (
        v + y**n / factorial(n) / (1 - y / (n + 1))
        if step == 1
        else sum(y**i / factorial(i) for i in range(3, n, 2))
        + y**n / factorial(n) / (1 - y * y / ((n + 1) * (n + 2)))
    )


def evaluate(box, n):
    start, stop, low, high = box
    a, b = Q(start, 1000), Q(stop, 1000)
    m = 1 / T + (
        resolvent(Q(1, 2), a, low, high, n) - resolvent(Q(5, 2), a, high, low, n - 1)
    ) * Q(49, 96)
    # 3/(2 t^2) = 49/96
    base = series(b, 15, 1)
    tail = series(b, 15, 2)
    z = Q(1, high) if high else Q(0)
    v = b * base / (1 + 2 * a * z / 3)
    u = tail * base * (1 - z) * (1 - 2 * z)
    return v * min(1, T - 1 / m) + u * T


if __name__ == "__main__":
    obj = json.loads(Path(__file__).with_name("boxes.json").read_text())
    boxes = obj["leaves"]
    # Sweep degree breaks rather than thousandths of temperature.
    for d in (
        {3}
        | {low for i, j, low, high in boxes}
        | {high + 1 for i, j, low, high in boxes if high}
    ):
        tail = 540
        for i, j, low, high in sorted(boxes):
            if low <= d and (not high or d <= high):
                assert i == tail
                tail = j
        assert tail == 618
    assert (series(Q(108, 100), 15, 1) - 1) / 2 < Q(999, 1000)
    y = 8 * Q(309, 500)
    assert (
        sum(y**i / factorial(2 * i) for i in range(11))
        + y**11 / factorial(22) / (1 - y / (23 * 24))
        - 1
    ) / 4 < Q(999, 1000)
    z = 4 * Q(309, 500) / 5
    assert (1 + z / 2 + z**2 / 24) ** 5 > 3
    for n in [obj["depth"], 48]:
        highest = max(evaluate(v, n) for v in boxes)
        assert highest < Q(999, 1000)
        print(
            "forward determinants depth",
            n,
            "maximum below",
            int(highest * 10**10) + 1,
            "/10^10",
        )
