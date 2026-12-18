"""Independent floating-point tensor checks; this does not certify asymptotics."""

import numpy as np
from scipy.optimize import root
from itertools import permutations


def close(a, b):
    np.testing.assert_allclose(a, b, rtol=2e-10, atol=5e-12)


def dense(m, n):
    def eq(s):
        a, b, g = s
        return (
            a - (m + 8) * a * a - n * g * g,
            b - (n + 8) * b * b - m * g * g,
            1 - (m + 2) * a - (n + 2) * b - 4 * g,
        )

    sol = root(eq, [0.09, 0.035, -0.024], tol=1e-12)
    close(eq(sol.x), 0.0)
    a, b, g = sol.x
    assert a * b > g * g and g < 0
    N = m + n
    C = np.array([[a, g], [g, b]])
    group = (np.arange(N) >= m).astype(int)
    T = np.zeros((N,) * 4)
    for i in range(N):
        for j in range(N):
            T[i, i, j, j] = C[group[i], group[j]]
    return T + T.transpose(0, 2, 1, 3) + T.transpose(0, 2, 3, 1)


def check(G):
    N = len(G)
    for order in permutations(range(4)):
        close(G, G.transpose(order))

    def apply(x):
        return np.einsum("ijkl,kl->ij", G, x)

    identity = np.eye(N)
    square = (G.reshape(N * N, -1) @ G.reshape(N * N, -1)).reshape(G.shape)

    def sym(T):
        return T + T.transpose(0, 2, 1, 3) + T.transpose(0, 2, 3, 1)

    close(G, sym(square))
    B = apply(identity)
    R = G.reshape(N, -1) @ G.reshape(N, -1).T
    E = np.sum(G**2)
    L = np.trace(B)
    close(L, np.sum(B**2) + 2 * E)
    close(B - apply(B), 2 * R)
    assert np.sum(B**2) <= (N + 2) * E / 3 + 1e-10
    rng = np.random.default_rng(97)
    z = rng.normal(size=(N, N))
    z = (z + z.T) / 2
    K = np.einsum("ijab,jk,klab->il", G, z, G, optimize=True)
    close(apply(z) - apply(apply(z)), 2 * K)
    modes, vec = np.linalg.eigh(G.reshape(N * N, -1))
    lam = modes[-1]
    A = vec[:, -1].reshape(N, N)
    J = lam**2 * sym(np.einsum("ij,kl->ijkl", A, A))
    H = G - J
    eta = max(abs(modes[0]), abs(modes[-2]))
    assert np.linalg.norm(H) <= 3 * eta * E**0.5 + 1e-10
    _, axes = np.linalg.eigh(A)
    d = np.diag(axes.T @ A @ axes)
    close(
        np.einsum("ijab,jk,klab->il", G, A, G, optimize=True), lam * (1 - lam) * A / 2
    )
    for t in range(N):
        jv = np.einsum("i,ijkl->jkl", axes[:, t], J)
        close(
            np.einsum("jkl,js,skl", jv, A, jv),
            lam**4 * d[t] ** 2 * (d[t] + 2 * sum(d**3) + 6 * d[t] ** 3),
        )
    negative = 0
    vectors = [np.linalg.eigh(B)[1][:, 0], *rng.normal(size=(12, N))]
    for v in vectors:
        v = v / np.linalg.norm(v)
        rv = v @ R @ v
        hv = np.einsum("i,ijkl->jkl", v, H)
        assert np.linalg.norm(hv) <= 3 * eta * max(0, rv) ** 0.5 + 1e-10
        jv = np.einsum("i,ijkl->jkl", v, J)
        close(
            np.sum(jv * jv),
            lam**4 * (3 * sum((A @ v) ** 2) + 6 * sum((A @ A @ v) ** 2)),
        )
        V = apply(np.outer(v, v))
        h = np.sum(V * V)
        close(v @ V @ v, 3 * h)
        beta = -v @ B @ v
        if beta <= 0:
            continue
        negative += 1
        tau = beta / h
        D = B + tau * V
        x = np.sqrt(tau / 12) * v
        U = x @ B @ x + 2 * x @ apply(np.outer(x, x)) @ x
        close(L + 24 * U, 2 * E + 4 * tau * rv + np.sum(D * D))
        close(L + 24 * U, np.trace(D))
    return negative, L


if __name__ == "__main__":
    for m, n in ((1, 17), (1, 18), (1, 33), (2, 20), (3, 26)):
        G = dense(m, n)
        beta = -np.einsum("iikk->i", G)[0]
        count, L = check(G)
        if (m, n) == (1, 17):
            assert count == 0
        if beta > 0:
            gamma = (m + n) * (1 - 3 * beta**2 / (G[0, 0, 0, 0] * L))
            print(m, n, "ordered", round(gamma, 10))
        else:
            print(m, n, "no negative first mass")
    G = np.zeros((23,) * 4)
    G[:19, :19, :19, :19] = dense(1, 18)
    G[19, 19, 19, 19] = 1 / 3
    Q = np.linalg.qr(np.random.default_rng(23).normal(size=(23, 23)))[0]
    G = np.einsum("ia,jb,kc,ld,abcd->ijkl", Q, Q, Q, Q, G, optimize=True)
    count, L = check(G)
    assert count > 0
    close(np.einsum("i,ijkl->jkl", Q[:, -1], G), 0.0)
    print("rotated product with three free fields OK")
