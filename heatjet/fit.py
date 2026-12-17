"""Optional exploration. The proof checks the stored coefficients directly."""

import json
from verify import check
import numpy as np
from scipy.fft import fft2, ifft2, next_fast_len
from scipy.optimize import minimize


def orbit(m, n):
    s = set()
    for i in range(6):
        s.add((m, n))
        s.add((m - n, -n))
        m, n = m - n, m
    return sorted(s)


def modes(R):
    return sorted(
        (m * m + n * n - m * n, m, n)
        for m in range(1, 2 * R + 1)
        for n in range(m // 2 + 1)
        if m * m + n * n - m * n <= R * R
    )


class Fit:
    def __init__(self, R):
        self.meta = modes(R)
        table = [
            (i, m, n) for i, (_, a, b) in enumerate(self.meta) for m, n in orbit(a, b)
        ]
        self.i, self.m, self.n = np.array(table).T
        self.size = N = next_fast_len(6 * max(self.m) + 1)
        self.scale = np.array([s ** (-1.5) for s, m, n in self.meta])
        assert len(set(zip(self.m, self.n))) == len(self.m)
        x, y = (2 * self.m - self.n) * 0.5j, self.n * (0.5j * 3**0.5)
        self.jet = np.array(
            [
                np.ones_like(x),
                x,
                y,
                x * x,
                x * y,
                y * y,
                x**3,
                x * x * y,
                x * y * y,
                y**3,
            ]
        )
        self.F = np.zeros((10, N, N), complex)
        self.F[0, 0, 0] = 1

    def fun(self, params):
        c = params * self.scale
        self.F[:, self.m, self.n] = self.jet * c[self.i]
        v = ifft2(self.F, norm="forward").real
        g, x, y, a, b, d, h, i, j, k = v
        self.radius = np.abs(c[self.i]).sum()
        self.low = g.min()
        B = g * a - x * x
        E = g * b - x * y
        H = g * d - y * y
        L = g * g * h - 3 * g * a * x + 2 * x * x * x
        M = g * g * i - g * (a * y + 2 * b * x) + 2 * x * x * y
        P = g * g * j - g * (d * x + 2 * b * y) + 2 * x * y * y
        W = g * g * k - 3 * g * d * y + 2 * y * y * y

        R = x * x + y * y
        S = B * B + 2 * E * E + H * H
        T = (
            L * L
            + 3 * M * M
            + 3 * P * P
            + W * W
            - 12 * (B**3 + H**3 + 3 * E * E * (B + H))
        )
        I = (g**4 * R).mean()
        Q = (g * g * S).mean()
        D = T.mean()
        F = I * D / (Q * Q)
        di, dq, dd = D / Q**2, -2 * F / Q, I / Q**2
        dg = 4 * di * g**3 * R + 2 * dq * g * S
        dx = 2 * di * g**4 * x
        dy = 2 * di * g**4 * y
        dB = 2 * dq * g * g * B - 36 * dd * (B * B + E * E)
        dE = 4 * dq * g * g * E - 72 * dd * E * (B + H)
        dH = 2 * dq * g * g * H - 36 * dd * (E * E + H * H)
        dL, dM, dP, dW = 2 * dd * L, 6 * dd * M, 6 * dd * P, 2 * dd * W
        dg += dB * a + dE * b + dH * d
        dx -= 2 * dB * x + dE * y
        dy -= 2 * dH * y + dE * x
        dg += (
            dL * (2 * g * h - 3 * a * x)
            + dM * (2 * g * i - a * y - 2 * b * x)
            + dP * (2 * g * j - d * x - 2 * b * y)
            + dW * (2 * g * k - 3 * d * y)
        )
        dx += (
            dL * (-3 * g * a + 6 * x * x)
            + dM * (-2 * g * b + 4 * x * y)
            + dP * (-g * d + 2 * y * y)
        )
        dy += (
            dW * (-3 * g * d + 6 * y * y)
            + dP * (-2 * g * b + 4 * x * y)
            + dM * (-g * a + 2 * x * x)
        )
        da = g * (dB - 3 * dL * x - dM * y)
        db = g * (dE - 2 * dM * x - 2 * dP * y)
        dv = g * (dH - 3 * dW * y - dP * x)
        grad = np.array(
            [dg, dx, dy, da, db, dv, g * g * dL, g * g * dM, g * g * dP, g * g * dW]
        )
        w = fft2(grad, norm="forward")[:, self.m, self.n]
        return F, np.bincount(
            self.i, weights=(w * self.jet.conj()).real.sum(axis=0)
        ) * self.scale


def optimize(R, start):
    f = Fit(R)
    x = np.zeros(len(f.scale))
    x[: len(start)] = start
    res = minimize(
        f.fun,
        x,
        jac=True,
        method="L-BFGS-B",
        options=dict(gtol=1e-11, ftol=1e-15, maxiter=500, maxcor=30),
    )
    print(
        R,
        len(x),
        res.nit,
        res.fun,
        f.low,
        f.radius,
        "grad",
        np.linalg.norm(res.jac),
        flush=True,
    )
    return res.x


if __name__ == "__main__":
    x = [0.03]
    for radius in [1, 2, 3, 4, 6, 8, 12, 15, 18, 20, 22]:
        x = optimize(radius, x)
    f = Fit(radius)
    rows = []
    for (_, m, n), value in zip(f.meta, x * f.scale):
        c = round(float(10**16 * value))
        if c:
            rows.append([m, n, c])
    record = {"scale": 10**16, "coefficients": rows, "upper": [941766650120608, 10**15]}
    print("exact ratio", check(record))
    print(json.dumps(record, separators=(",", ":")))
