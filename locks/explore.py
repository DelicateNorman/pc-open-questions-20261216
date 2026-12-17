"""Explore a principal-square-root family in the complex plane; not an exclusion proof."""

import numpy as np


def test(t, w):
    # t>0, rows centered, direction w
    l = np.zeros_like(t)
    h = 10 * (t + 1 / t + 1) / np.max(w**2, axis=1, keepdims=True)
    for _ in range(100):
        R = np.sqrt(t - 2j - h * w * w)
        bad = (2 * R.real + t * R.imag).sum(axis=1) > 0
        if not bad.any():
            break
        h[bad] *= 2
    else:
        raise ArithmeticError("failed to bracket scale")
    for j in range(54):
        x = (l + h) / 2
        d = np.sqrt(t - 2j - x * w * w)
        m = (2 * d.real + t * d.imag).sum(axis=1) > 0
        l[m] = x[m]
        h[~m] = x[~m]
    y = np.sqrt(x) * w
    z = -1j * np.log((d + 1j * y) / np.sqrt(t - 2j))
    M = np.cos(z[:, :, None] - z[:, None, :])
    L = -M
    r = np.arange(len(w[0]))
    L[:, r, r] += M.sum(2)
    K = L[:, :-1, :-1] - L[:, -1:, :-1]
    return np.linalg.eigvals(K).real.min(1), y, z


def search(n, num=6000):
    rng = np.random.default_rng(32894 + n)
    best = -1e9
    for i in range(4):
        w = rng.standard_normal((num, n))
        if i == 1:
            w[:, :-2] *= rng.random((num, 1)) ** 4
        if i == 2:
            w[:, :-2] = 0
        if i == 3:
            w = np.sign(w) * np.exp(rng.normal(0, 0.2, (num, n)))
        w -= w.mean(1)[:, None]
        t = np.exp(rng.uniform(-1, 5, (num, 1)))
        u, y, z = test(t, w)
        k = u.argmax()
        if u[k] > best:
            best = u[k]
            data = (t[k], y[k], z[k])
    print(n, "best minimum real part", best, "sample frequencies", data[1], flush=True)


if __name__ == "__main__":
    for n in range(4, 8):
        search(n)
