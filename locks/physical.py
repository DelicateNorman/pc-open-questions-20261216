"""Reconstruct the original flow and differentiate it without sector formulas."""

import mpmath as m

m.mp.dps = 88


def flow(x, n):
    g = m.matrix(4 * n, 1)
    for i in range(n):
        for j in range(i):
            d = [x[4 * i + k] - x[4 * j + k] for k in range(4)]
            t = m.sqrt(sum(z * z for z in d[1:]))
            f = m.cos(d[0]) * (m.sinh(t) / t if t else 1)
            for k in range(4):
                term = d[k] * f if k else m.sin(d[0]) * m.cosh(t)
                g[4 * i + k] -= term
                g[4 * j + k] += term
    return g


def audit(a, b, c, p, q):
    n = a + b + c
    x, y = m.atan(p), m.atan(q)
    # Determine a common flux by a single monotone equation after
    # dividing sinh(d_1+d_2) by that flux.
    u = 1 / (a * b * m.cos(x))
    v = 1 / (b * c * m.cos(y))
    w = -1 / (a * c * m.cos(x + y))

    def gap(r):
        return u * m.sqrt(1 + v * v * r * r) + v * m.sqrt(1 + u * u * r * r) - w

    lo = m.mpf(0)
    hi = m.mpf(1)
    assert gap(lo) < 0
    while gap(hi) < 0:
        hi *= 2
    for _ in range(270):
        mid = (lo + hi) / 2
        if gap(mid) > 0:
            hi = mid
        else:
            lo = mid
    da, db = m.asinh(u * mid), m.asinh(v * mid)

    # Non-axis-aligned unit vector.
    def row(phi, h):
        return [phi, 2 * h / 3, -h / 3, 2 * h / 3]

    z = m.matrix(row(0, 0) * a + row(x, da) * b + row(x + y, da + db) * c)
    v0 = flow(z, n)
    omega = [-v0[4 * i] for i in range(n)]
    assert max(abs(v0[k]) for k in range(4 * n) if k % 4) < m.mpf("1e-72")
    assert abs(sum(omega)) < m.mpf("1e-72")

    h = m.mpf("1e-26")
    D = m.matrix(4 * n)
    for k in range(4 * n):
        e = m.matrix(4 * n, 1)
        e[k] = h
        D[:, k] = (flow(z + e, n) - flow(z - e, n)) / (2 * h)
    zero = []
    for k in range(4):
        zero.append(m.matrix([int(i % 4 == k) for i in range(4 * n)]))
    for d in ([0, 1, 2, 0], [0, -1, 0, 1]):
        zero.append(m.matrix([z[4 * (i // 4) + 1] * d[i % 4] for i in range(4 * n)]))
    assert max(m.norm(D * j) for j in zero) < m.mpf("1e-46")
    spectrum = sorted(m.eig(D, left=False, right=False), key=abs)
    assert abs(spectrum[5]) < m.mpf("1e-42")
    g = -max(m.re(t) for t in spectrum[6:])
    assert g > m.mpf(".0001")
    print("groups", a, b, c, "gaps", m.nstr(da, 14), m.nstr(db, 14))
    print("frequencies", m.nstr([omega[0], omega[a], omega[-1]], 15))
    print("neutral", m.nstr(abs(spectrum[5]), 5), "decay", m.nstr(g, 15))


if __name__ == "__main__":
    audit(1, 1, 5, m.mpf(1) / 5, 8)
    audit(1, 5, 1, 6, m.mpf(9) / 8)
