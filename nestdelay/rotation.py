"""Diagnostic: two blocks on five sites, simultaneous vs separate rotations."""

import numpy as np
from math import factorial
from spin import operators, permutations, transfer


def asarray(A):
    return np.array(A.tolist(), dtype=float)


def at(sigma, j):
    return np.kron(np.kron(np.eye(2**j), sigma), np.eye(2 ** (4 - j)))


def e(a, d):
    return sum(asarray(x) * (d**k / factorial(k)) for k, x in enumerate(a))


def test():
    L = operators(5)
    X = transfer(L, 32, 5)
    Y = transfer([z.transpose() for z in L[:-1]], 32, 5)
    # A basis orthonormal for ordinary Frobenius inner product.
    T = np.stack([np.eye(32)[:, p] for p in permutations(5)])
    Q = np.linalg.qr(T.reshape(len(T), -1).T)[0]
    W = Q.T.reshape(-1, 32, 32)

    def op(A, B):
        return Q.T @ (A @ W @ B).reshape(len(W), -1).T

    paulis = [
        np.array([[0, 1], [1, 0]]),
        np.array([[0, -1j], [1j, 0]]),
        np.diag([-1, 1]),
    ]

    # At l=2 the centered prefixes are +/- one local lowering divided by two.
    def two(d, a, b):
        U = at(paulis[a], 1)
        V = at(paulis[b], 3)

        def factor(sign):
            return ((1 + d / 4) * np.eye(32) + sign * d * U / 4) @ (
                (1 + d / 4) * np.eye(32) + sign * d * V / 4
            )

        return op(factor(1), factor(-1))

    for d in (0.2, 0.75, 1.5):
        full = op(e(X, d), e(Y, d))
        H = two(d, 2, 2)
        residue = max(np.linalg.norm(H - two(d, i, i), 2) for i in range(2))
        gap = np.linalg.norm(H - two(d, 0, 1), 2)
        vals = np.linalg.eigvalsh(full - H)
        assert residue < 1.0e-10 and gap > 1.0e-5 and min(vals) > -1.0e-9
        print(d, "common", residue, "separate", gap, "min eigenvalue", min(vals))


if __name__ == "__main__":
    test()
