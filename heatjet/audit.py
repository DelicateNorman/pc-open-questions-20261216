"""Independent spectral test plus pointwise rational checks of the differential identity."""

from pathlib import Path
from random import Random
import json
import sys
from flint import fmpq as F, fmpq_mat
from lower import source


def evalat(terms, z, jets, axis=None):
    out = F(0)
    for powers, c in terms:
        v, d = F(c), F(0)
        for i, e in enumerate(powers):
            if not e:
                continue
            if axis is not None and i != 14:
                a, b = jets[i]
                slope = z[jets.index([a + 1 - axis, b + axis])]
            else:
                slope = 0
            d = d * z[i] ** e + v * e * z[i] ** (e - 1) * slope
            v *= z[i] ** e
        out += v if axis is None else d
    return out


def audit(raw, patch):
    X = [fmpq_mat([[F(s) for s in row] for row in mat]) for mat in raw["matrices"]]
    Y = [fmpq_mat(a) for a in X]
    for k, i, j, v in patch["adjustments"]:
        Y[k][i, j] -= F(v)
        Y[k][j, i] = Y[k][i, j]
    for A in X + Y:
        B, den = A.numer_denom()
        assert den > 0 and B == B.transpose()
        assert all(x > 0 for x in (-B).charpoly().coeffs())
    print("det(xI+M) strictly positive coefficients for", len(X + Y), "matrices")
    rng = Random(261020653)
    jets = raw["jet_multiindices"]
    tests = [[0] * 14 + [1], [1, -1] + [0] * 12 + [7], [0, 0, 2, 1, 2] + [0] * 9 + [2]]
    tests += [
        [rng.randrange(-3, 4) for i in range(14)] + [rng.randrange(1, 8)]
        for _ in range(10)
    ]
    for case in tests:
        z = list(map(F, case))
        u, v, a, b, c, j, k, l, m = z[:9]
        width = z[-1]
        J = raw["divergence_field"]
        den = raw["denominator_polynomial"]
        H = evalat(den, z, jets)
        div = F(0)
        for i in (0, 1):
            val = evalat(J[i], z, jets)
            div += (evalat(J[i], z, jets, i) + z[i] * val) / H**2 - 2 * val * evalat(
                den, z, jets, i
            ) / H**3
        R = u * u + v * v
        Q = a * a + 2 * b * b + c * c
        D = (
            j * j
            + 3 * k * k
            + 3 * l * l
            + m * m
            - 2 * ((a + c) ** 3 - 3 * (a * c - b * b) * (a + c))
        )
        features = [
            fmpq_mat([[evalat(x, z, jets), evalat(y, z, jets)] for x, y in vectors])
            for vectors in raw["features"]
        ]
        for M, change in ((X, F(0)), (Y, F(patch["delta"]))):
            alpha = F(patch["alpha"])
            beta = F(231691, 250000)
            lhs = (
                D
                - 2 * (beta + change * alpha) * width * Q
                + (beta + change * (2 * alpha - 1)) * width**2 * R
            )
            val = div
            for A, G, r in zip(M, features, raw["block_tau_powers"], strict=True):
                mat = G.transpose() * A * G
                val += (mat[0, 0] + mat[1, 1]) * width**r / H**3
            assert lhs == val
    print(
        2 * len(tests),
        "directional-derivative comparisons, including vanishing gradient",
    )


if __name__ == "__main__":
    audit(
        source(sys.argv[1]),
        json.loads(Path(__file__).with_name("adjustments.json").read_text()),
    )
