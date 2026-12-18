"""Negative certificates and a second count via isolating sign changes."""

from pathlib import Path
import json
from copy import deepcopy
from count import count, resultant, parse, candidate
from verify import validate, order, grid, evaluation, chart, proof
from project import data, Pair, Q, Z
from flint import fmpq_poly, ctx

ctx.prec = 180
root = Path(__file__).parent


def alternate(p):
    # Sign changes supply distinct real roots. The upper-half-plane
    # log derivative test excludes at least two more real roots.
    C = 10**13

    def sign(x):
        return fmpq_poly(p)(Q(x, C)) > 0

    intervals = []
    have_nonreal = False
    for z, m in p.complex_roots():
        assert m == 1
        if z.imag.is_zero():
            a = round(float(z.real) * C)
            assert p.degree() == 33 and sign(a - 2) != sign(a + 2)
            assert all(fmpq_poly(p)(Q(i, C)) != 0 for i in (a - 2, a + 2))
            intervals.append(a)
        elif z.imag > 0:
            a, b = round(float(z.real) * C), round(float(z.imag) * C * 0.995)
            assert b > 0
            x = y = dx = dy = 0
            for i, c in enumerate(reversed(p.coeffs())):
                dx, dy = a * dx - b * dy + C * x, b * dx + a * dy + C * y
                x, y = a * x - b * y + C**i * c, b * x + a * y
            have_nonreal |= dy * x > dx * y
    intervals.sort()
    assert all(v - u > 4 for u, v in zip(intervals, intervals[1:]))
    assert have_nonreal and len(intervals) == 31


def main():
    text = (root / "example31.json").read_text()
    case = json.loads(text)
    for lens in [data(Pair(0)), data(Pair(0, Q(1, 10000))), parse(text)]:
        p = resultant(lens)
        assert count(p) == 31
        alternate(p)
    print("three sets of 31 disjoint sign changes and three nonreal-pair tests")
    invalid = [text, text.replace('"w":', '"w":[],"w":'), "{}"]
    for key, val in (
        ("A", [["1", "0"]] * 2),
        ("M", ["0", "2"]),
        ("N", ["-1", "1"]),
        ("beta", "1"),
        ("beta", "0"),
        ("beta", "1/0"),
        ("w", ["0", 0]),
    ):
        d = deepcopy(case)
        d[key] = val
        invalid.append(json.dumps(d))
    for t in invalid:
        try:
            candidate(t)
        except ValueError:
            continue
        raise RuntimeError("invalid 33-image candidate accepted")
    for p in (Z([1, 0, 1]), Z([0, 1]) ** 33):
        try:
            count(p)
        except ValueError:
            continue
        raise RuntimeError("bad degree or multiple root accepted")
    assert count(reduce_product()) == 33
    print("10 rejected candidates, degree, multiplicity and 33-root positive control")


def reduce_product():
    p = Z([1])
    for i in range(33):
        p *= Z([i - 16, 1])
    return p


def cover_controls():
    doc = json.loads((root / "cover.json").read_text())
    validate(doc)
    P = grid()
    for j, (sign, swap) in enumerate(order):
        for mode in range(4):
            bad = deepcopy(doc)
            if mode == 0:
                bad[j].pop()
            if mode == 1:
                bad[j][1] = bad[j][0]
            if mode == 2:
                bad[j][0][1][1] *= -1
            if mode == 3:
                bad[j][0][0][0] = -1
            try:
                validate(bad)
            except ValueError:
                continue
            raise RuntimeError("invalid tiling accepted")
        assert not proof(evaluation(chart(P, sign, swap), [0, 100, 1]), doc[j][0][0])
    print("16 rejected covers, 4 rejected probes")


if __name__ == "__main__":
    main()
    cover_controls()
