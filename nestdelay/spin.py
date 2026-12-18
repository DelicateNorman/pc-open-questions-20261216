"""Second route via full spin matrices and the permutation commutant."""

import itertools
from math import factorial, comb
from flint import fmpz_mat, fmpq_mat, fmpq as Q


def operators(m):
    dim = 2**m
    return [
        fmpz_mat(
            [
                [
                    int(
                        i != j
                        and i & j == i
                        and (i ^ j).bit_count() == 1
                        and (i ^ j) < (1 << r)
                    )
                    for j in range(dim)
                ]
                for i in range(dim)
            ]
        )
        for r in range(1, m + 1)
    ]


def transfer(ops, dim, m):
    # All word products summed: left action norm. Transpose ops for right.
    out = [fmpz_mat([[int(i == j) for i in range(dim)] for j in range(dim)])]
    for _ in range(m + 1):
        g = fmpz_mat(dim, dim)
        for op in ops:
            g += op.transpose() * out[-1] * op
        out.append(g)
    assert out[-1] == fmpz_mat(dim, dim)
    return out[:-1]


def permutations(m):
    # Select an independent subset by pivot columns of the trace Gramian.
    reps = []
    for p in itertools.permutations(range(m)):
        reps.append(
            [sum(((x >> i) & 1) << p[i] for i in range(m)) for x in range(2**m)]
        )
    overlap = fmpq_mat(
        [[sum(i == j for i, j in zip(a, b)) for a in reps] for b in reps]
    )
    echelon, rank = overlap.rref()
    assert rank == comb(2 * m, m) // (m + 1)
    return [
        reps[next(j for j in range(len(reps)) if echelon[i, j])] for i in range(rank)
    ]


def solve(m, points):
    dim = 2**m
    reps = permutations(m)
    n = len(reps)
    assert reps[0] == list(range(dim))
    ops = operators(m)
    L = transfer(ops, dim, m)
    R = transfer([op.transpose() for op in ops[:-1]], dim, m)
    # Matrix representation of each basis vector with integer entries.
    Ts = [
        fmpz_mat([[int(i == p[j]) for j in range(dim)] for i in range(dim)])
        for p in reps
    ]
    flattened = fmpz_mat([p.entries() for p in Ts]).transpose()

    def mixed(X, Y):
        return fmpz_mat([(X * p * Y).entries() for p in Ts]) * flattened

    coeff = []
    for k in range(m + 1):
        A = fmpz_mat(n, n)
        for j in range(k + 1):
            A += mixed(L[j], R[k - j]) * comb(k, j)
        coeff.append(fmpq_mat(A) / factorial(k))
    assert mixed(L[m], R[1]) == fmpz_mat(n, n)
    e = fmpq_mat([[int(i == 0)] for i in range(n)])
    x = coeff[1] * e
    s = (x.transpose() * coeff[0].solve(x))[0, 0]
    if m >= 2:
        s -= coeff[2][0, 0]
    taylor = [-coeff[1][0, 0] / dim, s / dim]
    u = coeff[0] * e
    answers = []
    for d in points:
        G = fmpq_mat(n, n)
        for k, A in enumerate(coeff):
            G += A * d**k
        z = G.solve(u)
        answers.append((u.transpose() * z)[0, 0] / dim)
    return taylor, answers


if __name__ == "__main__":
    from rumer import results

    for m in range(1, 6):
        points = [Q(1, 3), Q(1, m * m), Q(5, 2 * m * m), Q(1, 50)]
        a, b = solve(m, points)
        assert (a, b) == results(m, points)
        print(m, a, [float(p) for p in b], flush=True)
