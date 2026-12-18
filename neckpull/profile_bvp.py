import numpy as np
from scipy.integrate import solve_bvp, simpson
from scipy.optimize import brentq


def well(m):
    if m == 0:
        return lambda u: (u - u**3, 1 - 3 * u**2, (1 - u * u) ** 2 / 4)
    b = np.arctanh(m) / m

    def eval_at(u):
        x = np.clip(u, -1, 1)
        z = np.arctanh(m * x)
        d = (x - z / m) / (b - 1)
        d1 = (1 - 1 / (1 - (m * x) ** 2)) / (b - 1)
        f = x + d
        fp = 1 + d1
        v = (
            x * z / m
            - b
            + np.log((1 - m * m * x * x) / (1 - m * m)) / (2 * m * m)
            + b * (1 - x * x) / 2
        ) / (b - 1)
        return f, fp, v

    return eval_at


def profile(m, a, S=16, tol=2e-6):
    fun = well(m)

    def rhs(s, y):
        u, p, h, q = y
        f, fp, _ = fun(u)
        r2 = a * a + s * s
        return np.array(
            [p, -s * p / r2 - f, q, -s * q / r2 - fp * h - 2 * a * s * p / r2**2]
        )

    def bc(x, y):
        return np.array([x[0], y[0] - 1, x[2], y[2]])

    s = a * np.sinh(np.linspace(0, np.arcsinh(S / a), 160))
    t = np.tanh(s / np.sqrt(2))
    y = np.array([t, (1 - t * t) / np.sqrt(2), s * 0, s * 0])
    sol = solve_bvp(rhs, bc, s, y, tol=tol, max_nodes=12000)
    if not sol.success:
        raise RuntimeError((m, a, sol.message))
    return sol


def compute(m, a, S=16, tol=2e-6):
    sol = profile(m, a, S, tol)
    fun = well(m)
    s = a * np.sinh(np.linspace(0, np.arcsinh(S / a), 4097))
    u, p, h, _ = sol.sol(s)
    assert np.min(np.diff(u)) > -1e-7
    r = np.hypot(s, a)
    e = p * p / 2 + fun(u)[2]
    return simpson(a / r * e, x=s), simpson((s * s * e - 2 * a * s * p * h) / r**3, x=s)


if __name__ == "__main__":
    for m in [0, 0.55, 0.92, 0.995]:
        grid = np.geomspace(0.004, 6, 28)
        d = [compute(m, a)[1] for a in grid]
        roots = [
            brentq(lambda a: compute(m, a)[1], left, r, xtol=3e-6)
            for left, r, x, y in zip(grid, grid[1:], d, d[1:])
            if x * y < 0
        ]
        print(
            m,
            len(roots),
            [(round(a, 7), round(compute(m, a)[0], 8)) for a in roots],
            flush=True,
        )
