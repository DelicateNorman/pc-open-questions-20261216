"""Exact small-prefix test: ordinary words and the radial comparison."""

from spin import operators, transfer
from flint import fmpz_mat, fmpq_mat
from itertools import combinations_with_replacement


def psd(A):
    A = fmpq_mat(A)
    if A.transpose() != A:
        return False
    for i in range(A.nrows()):
        if A[i, i] < 0:
            return False
        if A[i, i] == 0:
            if any(A[i, j] for j in range(i + 1, A.ncols())):
                return False
            continue
        for j in range(i + 1, A.nrows()):
            if not A[j, i]:
                continue
            c = A[j, i] / A[i, i]
            for k in range(i + 1, A.ncols()):
                A[j, k] -= c * A[i, k]
    return True


def check(m):
    dim = 2**m
    L = operators(m)
    identity = fmpz_mat([[int(i == j) for i in range(dim)] for j in range(dim)])
    radii = []
    for r, A in enumerate(L, 1):
        # 4 J_z^2 + 2(J+J- + J-J+) + identity
        D = identity * 0
        for j in range(dim):
            D[j, j] = (2 * (j % (2**r)).bit_count() - r) ** 2
        radii.append(identity + D + 2 * (A * A.transpose() + A.transpose() * A))
    wrong = 0
    for i in range(m):
        for j in range(i, m):
            assert radii[i] * L[j] == L[j] * radii[i]
            assert radii[i] * radii[j] == radii[j] * radii[i]
            wrong += int(radii[j] * L[i] != L[i] * radii[j])
    assert wrong == m * (m - 1) // 2
    total = 0
    for k in range(1, m + 1):
        for word in combinations_with_replacement(range(m), k):
            A = identity
            B = identity
            for j in word:
                A = A * L[j]
                B = B * radii[j]
            assert psd(B - (4**k) * (A * A.transpose()))
            assert psd(B - (4**k) * (A.transpose() * A))
            total += 1
    S = sum(radii, identity * 0)
    for W in [L, [a.transpose() for a in L[:-1]]]:
        blocks = transfer(W, dim, m)
        for k, A in enumerate(blocks):
            assert psd(S**k - A * 4**k)
    print(m, total, "multisets", "reversed commutators detected", wrong, flush=True)


if __name__ == "__main__":
    for m in (2, 3, 4):
        check(m)
