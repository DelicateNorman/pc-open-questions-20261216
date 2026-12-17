"""Numerical search; save standard output as a candidate certificate.

Only the integer rays matter. The floating point objectives are diagnostic.
"""

import json
import sys
from functools import partial
import numpy as np
import scipy.sparse as sp
import clarabel as cl
import sympy as sy
from scipy.optimize import linprog
from itertools import product, permutations
from math import sqrt, comb

print = partial(print, file=sys.stderr)

eye = np.eye(8)
F12 = eye.reshape((2,) * 6).swapaxes(0, 1).reshape(8, 8)
F13 = eye.reshape((2,) * 6).swapaxes(0, 2).reshape(8, 8)
Q = (
    sum(
        eye.reshape((2,) * 6).transpose(s + (3, 4, 5)).reshape(8, 8)
        for s in permutations(range(3))
    )
    / 6
)
S = (eye + F12) / 2 - Q
T = (eye - F12) / 2
cross = S @ F13 @ T * 2 / sqrt(3)
bases = np.array([Q, S, cross, cross.T, T])
basis = bases / np.array([4, 2, 2, 2, 2])[:, None, None]
J = np.array([[0.0, -1], [1.0, 0]])
D = np.array([1, 1, sqrt(3), sqrt(3), 3])


def pt(site):
    U = np.kron(np.kron(np.eye(2**site), J), np.eye(2 ** (2 - site)))
    Z = (
        U
        @ basis.reshape((5,) + (2,) * 6).swapaxes(site + 1, site + 4).reshape((5, 8, 8))
        @ U.T
    )
    return np.einsum("iab,jab->ij", bases, Z) * D[:, None] / D[None, :]


def symkey(t):
    a = tuple(sorted(t))
    b = tuple(sorted([0, 1, 3, 2, 4][i] for i in t))
    return min(a, b)


def even(t):
    return sum(i in (3, 4) for i in t) % 2 == 0 and sum(i in (2, 4) for i in t) % 2 == 0


n = 4
tups = list(product(range(5), repeat=n))
keys = sorted({symkey(t) for t in tups if even(t)})
size = len(keys) + n // 2 + 1
unit = np.eye(size)
X = np.array(
    [unit[keys.index(symkey(t))] if even(t) else unit[0] * 0 for t in tups]
).reshape((5,) * n + (size,))
M = unit[len(keys) :]


def total(t):
    weight4 = t.count(4)
    if not even(t) or 2 in t or 3 in t:
        return unit[0] * 0
    return (
        M[weight4 // 2]
        * (4 / 3) ** t.count(0)
        * (2 / 3) ** t.count(1)
        * 6**weight4
        / comb(n, weight4)
    )


B = np.array([total(t) for t in tups]).reshape(X.shape)


def trans(x, q):
    for i in range(n):
        x = np.moveaxis(np.tensordot(q, x, (1, i)), 0, i)
    return x


def weight(x, func):
    out = np.zeros((n + 1, size))
    y = trans(x, func)
    for t in product((0, 1), repeat=n):
        out[sum(t)] += y[t]
    return out


c = weight(
    X, np.einsum("jab,iab->ji", np.array([(eye + F13) / 2, (eye - F13) / 2]), basis) / D
)
sum12 = weight(X, np.array([[1, 1, 0, 0, 0], [0, 0, 0, 0, 1 / 3]]))
tr = M.sum(0)
d4 = tr - sum((-1) ** j * c[j] for j in range(5))
d2 = 3 * d4 + 8 * c[2]
d1 = d4 + 4 * c[2] + 4 * c[3] + 8 * c[4]
d3 = 3 * d4 + 4 * c[2] - 4 * c[3] + 8 * c[4]


# compare weight output deficit with direct SWAP expansion:
# W=k+3t-4c2+4c3-8c4
def blocks(X):
    for a in range(5):
        pairs = list(product((0, 1), repeat=a))
        yield np.array(
            [
                [
                    X[(0,) * (4 - a) + tuple(1 + 2 * i + j for i, j in zip(u, v))]
                    for u in pairs
                ]
                for v in pairs
            ]
        )


def build():
    A = []
    for x in [X, B - X]:
        for y in [x, trans(x, pt(0)), trans(x, pt(2))]:
            for z in blocks(y):
                A.append(z)
    return A


allblocks = build()


def solve(k, obj, fix=tr, more=(), blocks=allblocks):
    eq = np.vstack([fix, sum12[::2] - k * M])
    rhs = np.zeros(len(eq))
    rhs[0] = 1
    rows = [eq]
    cones = [cl.ZeroConeT(len(eq))]
    for a in more:
        rows.append(-a.reshape(1, -1))
        cones.append(cl.NonnegativeConeT(1))
    for z in blocks:
        m = len(z)
        L = -np.array(
            [
                z[i, j] * (sqrt(2) if i != j else 1)
                for j in range(m)
                for i in range(j + 1)
            ]
        )
        L[abs(L) < 1e-10] = 0
        rows.append(L)
        cones.append(cl.PSDTriangleConeT(m))
    mat = sp.csc_matrix(np.vstack(rows))
    b = np.zeros(mat.shape[0])
    b[: len(rhs)] = rhs
    cfg = cl.DefaultSettings()
    cfg.max_threads = 1
    cfg.verbose = False
    sol = cl.DefaultSolver(sp.csc_matrix((size, size)), obj, mat, b, cones, cfg).solve()
    return sol, np.array(sol.x)


def calibrate(k):
    # globally twirled product with all first two 0 and 3rd vacuum or a singleton.
    # Q population 1 or 1/3; S population 0 or 2/3.
    x = np.zeros(size)
    x[0] = 1 + (k - 1) / 3
    x[1] = (k - 1) / 6
    x[-3] = 1
    assert max(abs(sum12[::2] @ x - k * M @ x)) < 1e-9
    assert max(abs(q @ x) for q in [d1, d2, d3, d4]) < 1e-9
    return x


def kernels(k):
    x = calibrate(k)
    for zi, z in enumerate(allblocks):
        e, v = np.linalg.eigh(z @ x)
        assert min(e) > -1e-8
        K = v[:, e < 1e-9]
        H = np.einsum("ji,jkv,kl->ilv", K, z, K)
        if H.size and np.linalg.norm(H) > 1e-8:
            yield zi, K, H


def kernel(z, k):
    a = z @ calibrate(k)
    den = 6**8
    b = np.rint(a * den)
    assert np.max(abs(a * den - b)) < 1e-4
    L = sy.Matrix(b.astype(int)).nullspace()
    if not L:
        return np.zeros((len(z), 0))
    return np.array([list(v * sy.ilcm(*[x.q for x in v], 1)) for v in L], float).T


def duals(s, W):
    pos = 4
    for i, K, h in W:
        m = len(h)
        R = np.zeros((m, m))
        for j in range(m):
            for a in range(j + 1):
                R[a, j] = R[j, a] = s.z[pos] / (1 if j == a else sqrt(2))
                pos += 1
        e, u = np.linalg.eigh(K @ R @ K.T)
        yield i, e, u


def generate(k, rng):
    W = list(kernels(k))
    sol, x = solve(k, d3, d2, blocks=[h for _, K, h in W])
    print("solver", k, sol.status, d3 @ x, flush=True)
    pool = {}
    for i, e, U in duals(sol, W):
        mat = allblocks[i]
        K = kernel(mat, k)
        V = np.linalg.pinv(K)

        def add(y):
            w = (K @ y).round().astype(int)
            if max(abs(w)) == 0:
                return
            w = w // np.gcd.reduce(w)
            w = w * np.sign(w[np.flatnonzero(w)[0]])
            key = (i, tuple(map(int, w)))
            a = np.einsum("i,j,ijk->k", w, w, mat)
            if np.linalg.norm(a) > 1e-8:
                pool[key] = a

        for y in np.eye(K.shape[1]):
            add(y)
        for lam, u in zip(e, U.T):
            if lam < 1e-7:
                continue
            b = V @ u
            for h in (1, 3, 8, 18, 40, 85, 230, 560):
                y = np.rint(h * b)
                add(y)
                for col in np.eye(len(y)):
                    add(y + col)
                    add(y - col)
        for h in range(70):
            u = U @ (np.sqrt(np.maximum(e, 0)) * rng.normal(size=len(e)))
            if max(abs(u)) > 1e-4:
                add(np.rint((V @ u) * rng.choice([1, 5, 15, 50]) / max(abs(u))))
    eq = sum12[::2] - k * M
    table = np.array(list(pool.values()))
    norms = np.linalg.norm(table, axis=1)
    Dmat = np.vstack([eq, -d2, table / norms[:, None]])
    cost = np.zeros(len(Dmat))
    cost[3] = 1
    run = linprog(
        cost,
        A_eq=Dmat.T,
        b_eq=d3,
        bounds=[(None, None)] * 4 + [(0, None)] * len(table),
        method="highs-ds",
        options={
            "dual_feasibility_tolerance": 1e-9,
            "primal_feasibility_tolerance": 1e-9,
        },
    )
    print(k, len(pool), run.message, run.fun, flush=True)
    selected = [a for a, t in zip(pool, run.x[4:]) if t > 1e-8]
    print("selected", len(selected), flush=True)
    return selected


if __name__ == "__main__":
    rng = np.random.default_rng(4182)
    cert = {str(k): generate(k, rng) for k in (2, 3, 4)}
    sys.stdout.write(json.dumps(cert, indent=1) + "\n")
