"""Dense, independent Clifford realization for three-qubit batteries."""

import numpy as np
from functools import reduce
from itertools import product

identity, X, Y, Z = map(
    np.array,
    ([[1, 0], [0, 1]], [[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]),
)


def kron(seq):
    return reduce(np.kron, seq)


def local(n, j, U):
    return kron([U if i == j else identity for i in range(n)])


def require(t):
    if not t:
        raise ArithmeticError("circuit check failed")


def anti(A, B):
    return np.max(abs(A @ B + B @ A)) < 1e-9


def transform(words):
    n = len(words)
    eye = np.eye(2**n)
    U = eye
    count = 0
    for i, op in enumerate(words):
        src = U @ op @ U.conj().T
        dest = local(n, i, Z)
        if np.max(abs(src - dest)) < 1e-9:
            continue
        if not anti(src, dest):
            c = local(n, i, X)
            if not anti(c, src):
                c = next(
                    b
                    for j in range(i + 1, n)
                    for gate in (X, Y, Z)
                    if anti((b := c @ local(n, j, gate)), src)
                )
            require(anti(c, src) and anti(c, dest))
            U = ((eye + c @ src) / np.sqrt(2)) @ U
            src = c
            count += 1
        require(anti(src, dest))
        U = ((eye + dest @ src) / np.sqrt(2)) @ U
        count += 1
    err = max(
        np.max(abs(U @ a @ U.conj().T - local(n, j, Z))) for j, a in enumerate(words)
    )
    require(err < 1e-9 and np.max(abs(U @ U.conj().T - eye)) < 1e-9)
    print("rotations", count, "max residual", err)
    return U


n = 3
G = [kron([Z] * i + [p] + [identity] * (n - i - 1)) for i in range(n) for p in (X, Y)]
rho = (np.eye(8) + 0.4 * sum(G)) / 8
require(np.linalg.eigvalsh(rho).min() > 0)
detected = []
for word in list(product((identity, X, Y, Z), repeat=n))[1:]:
    P = kron(word)
    val = np.trace(P @ rho)
    if abs(val) > 1e-9:
        require(abs(val - 0.4) < 1e-12)
        require(all(anti(P, Q) for Q in detected))
        detected.append(P)
require(len(detected) == 2 * n)
# Make one copy passive by the Hadamard on the first qubit.
V = local(n, 0, (X + Z) / np.sqrt(2))
S = V @ rho @ V.conj().T
U = transform([np.kron(g, g) for g in G])
J = U @ np.kron(V, V).conj().T
Q = np.kron(S, S)
H = -sum(local(2 * n, i, Z) for i in range(2 * n))
before = np.trace(H @ Q).real
after = np.trace(H @ J @ Q @ J.conj().T).real
require(abs(before + 0.8) < 1e-9 and abs(after + 0.96) < 1e-9)
print("two passive inputs", before, "output", after, "extracted", before - after)
