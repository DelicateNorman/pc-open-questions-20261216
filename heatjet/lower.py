"""Independent check of the rational heat-flow identity. Requires python-flint."""

import hashlib
import json
from pathlib import Path
import sys
import tarfile

from flint import fmpq as Q, fmpq_mat, fmpq_mpoly_ctx

MEMBER = "anc/code/tensor_lower_6_1_0_1_4_align_3_2_certificate.json"
DIGEST = "afd1ac286b0bc36ca50604de8f6b7e54d1a2a4a2e59e7859e58da26b00b2dffa"
jet = [(r - j, j) for r in range(1, 5) for j in range(r + 1)]
ctx = fmpq_mpoly_ctx.get(tuple("v%d" % i for i in range(15)))
z = ctx.gens()
p, q, A, B, C, d, e, f, g = z[:9]
t = z[-1]
r = p * p + q * q
h = A + C
S = A * A + 2 * B * B + C * C
D = d * d + 3 * e * e + 3 * f * f + g * g - 2 * (A**3 + C**3 + 3 * B * B * h)
H = (
    (r + t) ** 2
    + S
    + Q(1, 4) * (r + t) * h
    + Q(3, 2) * (A * p * p + 2 * B * p * q + C * q * q)
)
c0 = Q(231691, 250000)


def require(ok):
    if not ok:
        raise ValueError("failed exact check")


def source(path):
    with tarfile.open(path, "r:*") as archive:
        raw = archive.extractfile(MEMBER).read()
    require(hashlib.sha256(raw).hexdigest() == DIGEST)
    return json.loads(raw)


def poly(data):
    return ctx.from_dict({tuple(m): Q(x) for m, x in data})


def gradient(V, i):
    require(not any(V.degrees()[9:14]))
    return sum(
        V.derivative(k) * z[jet.index((a + 1 - i, b + i))]
        for k, (a, b) in enumerate(jet[:9])
    )


def positive(M):
    # Symmetric fraction-free LU without row interchanges is an LDL proof.
    A, b = fmpq_mat(M).numer_denom()
    require(b > 0 and A == A.transpose())
    P, L, T, U = A.fflu()
    n = len(M)
    require(P.is_one() and L == U.transpose() and T.is_diagonal())
    require(all(T[i, i] > 0 and L[i, i] > 0 for i in range(n)))


def gram(V, M):
    require(len(M) == len(V))
    result = 0
    for i, row in enumerate(M):
        for j in range(i + 1):
            v = (1 if i == j else 2) * row[j]
            if v:
                result += v * (V[i][0] * V[j][0] + V[i][1] * V[j][1])
    return result


def original(raw):
    require(raw["jet_multiindices"] == list(map(list, jet)))
    require(H == poly(raw["denominator_polynomial"]))
    sq = (
        Q(1, 2) * (A - C + Q(3, 4) * (p * p - q * q)) ** 2
        + 2 * (B + Q(3, 4) * p * q) ** 2
    )
    sq += Q(1, 2) * (h + r + t * Q(1, 4)) ** 2
    require(H == sq + Q(7, 32) * r * r + Q(7, 4) * r * t + Q(31, 32) * t * t)
    J = [poly(pairs) for pairs in raw["divergence_field"]]
    div = sum(gradient(J[i], i) + z[i] * J[i] for i in range(2))
    rhs = H * div - 2 * sum(gradient(H, i) * J[i] for i in range(2))
    AV = []
    for power, vectors, matrix in zip(
        raw["block_tau_powers"], raw["features"], raw["matrices"], strict=True
    ):
        V = [(poly(x), poly(y)) for x, y in vectors]
        M = [[Q(s) for s in row] for row in matrix]
        positive(M)
        rhs += t**power * gram(V, M)
        AV.append((power, V, M))
    require(rhs == H**3 * (D + c0 * (t * t * r - 2 * t * S)))
    print("Exact identity at", c0, "positive blocks", [len(M) for _, _, M in AV])
    return AV


def improve(AV, record):
    delta = Q(record["delta"])
    alpha = Q(record["alpha"])
    require(delta > 0)
    change = 0
    touched = set()
    for k, i, j, value in record["adjustments"]:
        require(0 <= k < len(AV))
        power, V, M = AV[k]
        require(0 <= j <= i < len(V) and (k, i, j) not in touched)
        touched.add((k, i, j))
        diff = Q(value)
        M[i][j] -= diff
        if i != j:
            M[j][i] -= diff
        change += (
            (1 if i == j else 2)
            * diff
            * t**power
            * (V[i][0] * V[j][0] + V[i][1] * V[j][1])
        )
    require(change == delta * H**3 * ((1 - 2 * alpha) * t**2 * r + 2 * alpha * t * S))
    for _, _, M in AV:
        positive(M)
    a = c0 + delta * alpha
    b = c0 - delta * (1 - 2 * alpha)
    require(a > 0 and b > 0 and a * a / b > Q(9267641, 10**7))
    print(
        len(touched),
        "entries; exact adjustment identity; adjusted matrices positive definite",
    )
    print("Certified lower bound a^2/b =", a * a / b, "> 0.9267641")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python lower.py PATH_TO_ARXIV_SOURCE_TARBALL")
    base = original(source(sys.argv[1]))
    improve(base, json.loads(Path(__file__).with_name("adjustments.json").read_text()))
