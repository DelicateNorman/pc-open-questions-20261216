from project import grid, Z
from pathlib import Path
from itertools import combinations
import json
from functools import cache


@cache
def basis(lo, hi, den, opp):
    a, b = Z([lo, hi]), Z([den - lo, den - hi]) if opp else Z([den, den])
    return [a**k * b ** (17 - k) for k in range(18)]


def chart(P, sign, swap):
    out = []
    for (i, j), p in P.items():
        out.append((i + j, i if swap else j, p * (sign ** (i + j))))
    return out


def center(P, x, y, d, e):
    # draw at (x/d,y/d)
    return sum(
        (p * x**k * (d - x) ** (17 - k) * y**j * e ** (17 - j) for k, j, p in P), Z([])
    )


def evaluation(P, z):
    a, b, den = z
    re, im = 1, 0
    powers = []
    for k in range(34):
        f = den ** (33 - k)
        powers.append((re * f, im * f))
        re, im = a * re - b * im, a * im + b * re
    values = []
    for k, j, p in P:
        u = v = x = y = 0
        for i, c in enumerate(p.coeffs()):
            x += c * powers[i][0]
            y += c * powers[i][1]
            if i:
                u += c * i * powers[i - 1][0]
                v += c * i * powers[i - 1][1]
        values.append((k, j, (x, y, u, v)))
    return values


def proof(points, box):
    x, y, n, m = box
    first = basis(x, x + 1, 2**n, True)
    second = basis(y, y + 1, 2**m, False)
    packed = []
    for a in range(4):
        rows = [Z([]) for _ in range(18)]
        for k, j, vs in points:
            rows[j] += first[k] * vs[a]
        # horizontal packing; no exponent aliasing in the product
        data = []
        for i in range(18):
            poly = sum((rows[j][i] * second[j] for j in range(18)), Z([]))
            data.extend(poly.coeffs() + [0] * (35 - len(poly)))
        packed.append(Z(data))
    r, s, u, v = packed
    det = r * v - s * u
    return all(c > 0 for c in det.coeffs()) and det.degree() == 35**2 - 1


def need(ok):
    if not ok:
        raise ValueError("failed certificate")


def validate(doc):
    need(isinstance(doc, list) and len(doc) == 4)
    for sector in doc:
        need(isinstance(sector, list) and 1 <= len(sector) <= 600)
        boxes = []
        for line in sector:
            need(isinstance(line, list) and len(line) == 2)
            box, z = line
            need(
                isinstance(box, list)
                and isinstance(z, list)
                and len(box) == 4
                and len(z) == 3
            )
            need(all(type(x) is int for x in box + z))
            x, y, n, m = box
            need(0 <= n <= 24 and 0 <= m <= 24 and 0 <= x < 2**n and 0 <= y < 2**m)
            need(z[1] > 0 and z[2] > 0 and max(map(abs, z)) < 10**12)
            boxes.append(
                (x << (24 - n), (x + 1) << (24 - n), y << (24 - m), (y + 1) << (24 - m))
            )
        need(sum((r - lft) * (t - b) for lft, r, b, t in boxes) == 2**48)
        for (a, b, c, d), (i, j, k, h) in combinations(boxes, 2):
            need(b <= i or j <= a or d <= k or h <= c)


order = [(-1, False), (-1, True), (1, True), (1, False)]


def verify(doc, P):
    validate(doc)
    for (sign, swap), sector in zip(order, doc):
        data = chart(P, sign, swap)
        for box, z in sector:
            need(proof(evaluation(data, z), box))
        print(sign, swap, len(sector), "positive", flush=True)


if __name__ == "__main__":
    import sys

    p = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).with_name("cover.json")
    )
    doc = json.loads(p.read_text())
    validate(doc)
    verify(doc, grid())
