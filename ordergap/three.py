"""Numerical probe, NOT a proof or certificate. Independent three-block finite-N equations."""

from itertools import combinations_with_replacement
import numpy as np
from scipy.optimize import root


def solve(m, scale, z0):
    x = m / m.sum()
    w = np.sqrt(x)

    def null(z):
        u = np.r_[z, 1.0]
        return u / np.linalg.norm(u)

    def corr(P):
        g = P / np.outer(w, w)
        d = g.diagonal()
        return (2 * (d[:, None] + d) + 4 * g) * P

    def tangent(z):
        u = null(z)
        P = np.eye(3) - np.outer(u, u)
        return (P @ corr(P) @ u)[:2]

    res = root(tangent, z0)
    u = null(res.x)
    if min(u) < 1.0e-4 or np.linalg.norm(tangent(res.x)) > 1.0e-8:
        return
    P = np.eye(3) - np.outer(u, u)
    if np.linalg.norm(P @ w) < 0.01:
        return
    t = max(w / u)
    d = P.diagonal() / x
    limit = (t**2 * u @ corr(P) @ u + 4 * t * sum(d * u * w) - 2 * d @ x) / (w @ P @ w)
    N = m.sum() * scale
    ix = np.triu_indices(3)

    def matrix(c):
        S = np.zeros((3, 3))
        S[ix] = c
        return S + np.triu(S, 1).T

    def exact(c):
        A = matrix(c)
        return (A - A @ A - corr(A) / N)[ix]

    sol = root(exact, P[ix], tol=1.0e-11)
    A = matrix(sol.x)
    if np.linalg.norm(A - P) > 0.003 or np.linalg.norm(exact(sol.x)) > 2.0e-13:
        return
    g = A / np.outer(w, w) / N
    if np.linalg.eigvalsh(g)[0] <= 0:
        return
    B = g @ (m * scale) + 2 * g.diagonal()
    L = B @ (m * scale)
    for mask in range(8):
        take = [i for i in range(3) if mask >> i & 1]
        y = np.zeros(3)
        y[take] = np.linalg.solve(g[np.ix_(take, take)], -B[take])
        if min(y) > -1.0e-7 and min(B + g @ y) > -1.0e-8:
            return (
                limit,
                N * (1 + (2 * B + g @ y) @ y / L),
                tuple(map(int, m)),
                tuple(take),
                np.round(u, 7).tolist(),
            )


if __name__ == "__main__":
    found = {}
    for m in combinations_with_replacement((1, 2, 4, 7, 13, 25, 50, 100), 3):
        if np.gcd.reduce(m) != 1:
            continue
        for init in (
            [1.0, 1.0],
            np.sqrt(np.array(m[:2]) / m[2]),
            [0.25, 0.7],
            [0.09, 0.3],
            [0.8, 0.15],
            [3.0, 2.0],
        ):
            a = solve(np.array(m), 100000, init)
            if a:
                found[(m, round(a[0], 3))] = a
    print("distinct samples", len(found))
    print("supports", sorted(set(a[3] for a in found.values())))
    for a in sorted(found.values())[:4]:
        print(a)
    print("min finite Gamma", min(a[1] for a in found.values()))
