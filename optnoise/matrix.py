"""Small independent floating checks; none of these certify an asymptotic result."""

import numpy as np

rng = np.random.default_rng(9236)


def matrix(d, angles=None, reverse=False):
    k = 4 * d + 2
    n = 2 * k
    U = np.eye(n, dtype=complex)
    for j in range(d):
        for parity in (1, 0) if reverse else (0, 1):
            for i in range(parity, n - 1, 2):
                if angles is None:
                    z = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
                    g, r = np.linalg.qr(z)
                    g *= r.diagonal() / abs(r.diagonal())
                elif i == k - 1:
                    c = np.cos(angles[j])
                    h = 1j * np.sin(angles[j])
                    g = np.array([[c, h], [h, c]])
                else:
                    g = np.array([[0, 1], [1, 0]])
                U[i : i + 2] = g @ U[i : i + 2]
            if parity == 1 and angles is None:
                U[[0, -1]] *= np.exp(2j * np.pi * rng.random(2))[:, None]
    return U


def spectrum(U):
    k = len(U) // 2
    B = U[:k] @ U[k:].T
    return np.linalg.svd(B, compute_uv=False) ** 2


def check():
    discrepancies = []
    detected = 0
    for d in range(1, 10):
        for _ in range(6):
            U = matrix(d)
            k = len(U) // 2
            H = U[:k].conj().T @ U[:k]
            z = np.exp(2j * np.pi * rng.random(2 * k))
            V = U * z
            x = spectrum(V)
            t = k - np.real(np.sum((H * z[None, :] * z[:, None].conj()) ** 2))
            discrepancies.append(abs(x.sum() - t))
            # Independent covariance determinant in q,p order.
            eta = np.block([[V.real, V.imag], [-V.imag, V.real]])
            R = eta[np.r_[0:k, 2 * k : 3 * k]]
            s = rng.uniform(0.01, 1.5)
            sq = np.exp(np.repeat([2 * s, -2 * s], 2 * k))
            sign, logdet = np.linalg.slogdet((R * sq) @ R.T)
            assert sign == 1
            discrepancies.append(abs(logdet - np.log1p(np.sinh(2 * s) ** 2 * x).sum()))
            bad = V[:k] @ V[k:].conj().T
            detected += int(abs(x.sum() - np.linalg.norm(bad) ** 2) > 1e-7)
    assert detected == 54
    for d in (2, 4, 6, 10, 16):
        m = 2 * int(np.sqrt(d))
        for count, angle in [(m, np.pi / 8), (m // 2, np.pi / 4)]:
            angles = [angle] * count + [0] * (d - count)
            x = spectrum(matrix(d, angles))
            y = np.zeros_like(x)
            y[:count] = np.sin(2 * angle) ** 2
            discrepancies.append(np.max(abs(x - y)))
    left = np.diag([1, 1j, 1, 1])
    right = np.eye(4)
    right[1:3, 1:3] = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
    worst_gap = spectrum(right @ left).sum() - spectrum(left @ right).sum()
    assert abs(worst_gap - 1) < 1e-12
    print(
        "max residual",
        max(discrepancies),
        "adjoints detected",
        detected,
        "reverse gap",
        worst_gap,
    )
    assert max(discrepancies) < 1e-9


def quadrature():
    for n in (8, 14, 23):
        x, w = np.polynomial.legendre.leggauss(n)
        x = (1 + x) / 2
        w = w / 2
        u = x[:, None, None, None] ** 2
        v = x[None, :, None, None] ** 2
        t = x[None, None, :, None]
        wt = (
            w[:, None, None, None]
            * w[None, :, None, None]
            * w[None, None, :, None]
            / (3 * n)
        )
        c = np.cos(2 * np.pi * np.arange(3 * n) / (3 * n))
        tr = t * t * (u + v) + 2 * t * (1 - t) * (1 - np.sqrt((1 - u) * (1 - v)) * c)
        s = np.log1p(tr + t * t * u * v) / 2
        print(
            n,
            (wt * tr).sum(),
            (wt * tr**2).sum() - (wt * tr).sum() ** 2,
            (wt * s**2).sum() - (wt * s).sum() ** 2,
        )
    assert abs((wt * s**2).sum() - (wt * s).sum() ** 2 - 0.01430694835113) < 1e-11


if __name__ == "__main__":
    check()
    quadrature()
