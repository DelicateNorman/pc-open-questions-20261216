import numpy as np
from scipy.linalg import eigvals
from functools import lru_cache
from numpy.polynomial.legendre import legint


@lru_cache(None)
def base(N):
    i = np.arange(N + 1, dtype=float)
    D = np.diag(1 / (2 * i + 1))
    X = np.zeros_like(D)
    j = np.arange(N)
    X[j + 1, j] = (j + 1) / (2 * j + 1)
    X[j, j + 1] = (j + 1) / (2 * j + 3)
    # multiplication by x projected
    J = np.eye(N + 1)

    def prim(P):
        return legint(P, axis=0, lbnd=-1)[:-1, :] / 2

    U = J[:, 1:N]
    V = prim(U)
    B = J[:, 2 : N - 1]
    C = prim(B)
    W = prim(C)
    return (
        W.T @ D @ W,
        C.T @ D @ C,
        B.T @ D @ B,
        V.T @ D @ V,
        U.T @ D @ U,
        V.T @ D @ W,
        V.T @ D @ X @ W / 2,
    )


def lm(N, d, k):
    w, c, b, T, H, Y, Z = base(N)
    q = k * k
    return w, T, c + q * w, b + 2 * q * c + q * q * w, H + q * T, Y, Z + (d - 0.5) * Y


def stat(N, d, k):
    w, T, M, K, H, Y, F = lm(N, d, k)
    z = eigvals(Y.T @ np.linalg.solve(H, F), K)
    e = z.real[(abs(z.imag) < 1e-12) & (z.real > 0)]
    return 1 / (k * k * max(e)) if len(e) else np.inf


def spectrum(N, d, k, R, p):
    w, T, M, K, H, Y, F = lm(N, d, k)
    X = np.linalg.solve(M, np.hstack([-K, R * k * k * Y.T])) * p
    Z = np.linalg.solve(T, np.hstack((F, -H)))
    return eigvals(np.vstack((X, Z)))


if __name__ == "__main__":
    from scipy.optimize import minimize_scalar

    for N in [28, 42]:
        count = positive = 0
        for d in [0.5, 0.45, 0.4, 0.35, 0.3, 0.25, 0.18, 0.1, 0.06]:
            opt = minimize_scalar(
                lambda t: stat(N, d, t / d) * d**5, bounds=(1, 3), method="bounded"
            )
            print(N, d, round(opt.x, 6), round(opt.fun, 6))
            for p in [0.001, 0.1, 1, 10, 1000]:
                for kd in [0.1, 0.5, 1.0, 1.6, opt.x, 2.4, 3, 5]:
                    for frac in (0.5, 0.999):
                        z = spectrum(N, d, kd / d, frac * opt.fun / d**5, p)
                        count += 1
                        positive += int(max(z.real) >= 0)
        print("temporal samples", count, "nonnegative", positive)
        for R in (115275.22, 115275.23):
            z = spectrum(N, 0.4, np.sqrt(26.0044), R, 1)
            print(
                R,
                "leading",
                max(z.real),
                "oscillatory",
                complex(max(z[z.imag > 1], key=lambda s: s.real)),
            )
