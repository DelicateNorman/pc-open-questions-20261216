import numpy as np
from scipy.integrate import solve_bvp, simpson


def inverse(m, a, extra=13, tol=2e-7):
    W = extra - np.log1p(-m)
    if m:
        b = np.arctanh(m) / m
        c = m / (1 - m)
        j = -m / (1 + m)
        K = np.sqrt((1 / (1 - m * m) - b) / (b - 1))

        def force(d):
            return ((np.log1p(c * d) - np.log1p(j * d)) / (2 * m * d) - b) / (b - 1)

        def h(x):
            return (1 + x) * np.log1p(x) - x

        def V(d):
            return ((h(c * d) / c - h(j * d) / j) / (2 * m) - b * d * d / 2) / (b - 1)
    else:
        K = np.sqrt(2.0)

        def force(d):
            return (1 - d) * (2 - d)

        def V(d):
            return (d * (2 - d)) ** 2 / 4

    def rhs(w, y):
        s, z = y
        t = np.exp(-z)
        return np.array([t, 1 - t * s / (s * s + a * a) - t * t * force(np.exp(-w))])

    def bc(x, y):
        return np.array([x[0], y[1] - np.log(K)])

    w = np.linspace(0, W, 260)
    d = np.exp(-w)
    g = np.sqrt(2 * V(d)) / d
    y = np.array([np.cumsum(W / 259 / g) - W / 259 / g[0], np.log(g)])
    if a < 0.6:
        for u in np.geomspace(0.6, a, int(np.ceil(np.log(0.6 / a) / 0.75)) + 1)[:-1]:
            a0 = a
            a = u
            sol = solve_bvp(rhs, bc, w, y, tol=2e-5, max_nodes=6000)
            assert sol.success
            w, y = sol.x, sol.y
            a = a0
    sol = solve_bvp(rhs, bc, w, y, tol=tol, max_nodes=6000)
    if not sol.success:
        raise RuntimeError((m, a, sol.message))
    w = W * np.linspace(0.0, 1.0, 8193) ** 2
    s, z = sol.sol(w)
    d = np.exp(-w)
    r = np.hypot(s, a)
    k = np.exp(z)
    v = V(d)
    P = simpson(a / r * (0.5 * d * d * k + v / k), x=w)
    scaled = simpson(2 * r / a * v / k, x=w)
    return P, scaled


if __name__ == "__main__":
    from profile_bvp import compute

    max_force = max_slope = max_scale = max_cut = 0
    for m in (0, 0.55, 0.92, 0.995, 0.99999, 0.9999999999):
        slopes = []
        for a in (0.004, 0.13, 0.33, 0.41, 0.48, 0.54, 0.62, 1.0, 3.0, 6.0):
            p, q = inverse(m, a)
            fine, _ = inverse(m, a, extra=16, tol=4e-8)
            max_scale = max(max_scale, abs(p - q) / p)
            max_cut = max(max_cut, abs(p - fine) / p)
            h = a * 0.0002
            d = (inverse(m, a + h)[0] - inverse(m, a - h)[0]) / (2 * h)
            slopes.append("+" if d > 0 else "-")
            if m <= 0.995:
                b, c = compute(m, a)
                max_force = max(max_force, abs(b - p) / p)
                max_slope = max(max_slope, abs(c - d) / (1 + abs(c)))
        print(m, "".join(slopes), flush=True)
    print(
        "scale, truncation+mesh, direct, slope (/1+abs):",
        *(float(y) for y in (max_scale, max_cut, max_force, max_slope)),
    )
