"""Untrusted generator of candidate profiles. All bounds come from verify.py."""

import numpy as np
from profile_bvp import profile


def generate(m, a, n):
    m, a = float(m), float(a)
    sol = profile(m, a, S=16, tol=2e-6)
    t = np.arange(int(n * np.arcsinh(16 / a)) + 1) / n
    u, p = sol.sol(a * np.sinh(t))[:2]
    scale = 2**44
    X = np.rint(np.minimum(1, np.maximum.accumulate(u)) * scale).astype(np.int64)
    X[0] = 0
    X[X > scale - 700] = scale
    X[-1] = scale
    stop = np.argmax(X == scale)
    X = X[: stop + 1]
    H = np.rint(p[: stop + 1] * a * np.cosh(t[: stop + 1]) * scale / n).astype(np.int64)
    H = np.maximum(0, H)
    H[-1] = 0
    cap = np.diff(X) * 3 // 2
    H[:-1] = np.minimum(H[:-1], cap)
    H[1:] = np.minimum(H[1:], cap)
    H[0] = (3 * X[1] - H[1]) // 2
    return [X.tolist(), H.tolist()]
