"""Exact identities for both spin components and both signs of angular momentum."""

import sympy as sp

i = sp.I
A = sp.Matrix([[0, 1], [1, 0]])
B = sp.Matrix([[0, -i], [i, 0]])
C = sp.diag(1, -1)
v = sp.Matrix([1, 1])
w, j, s, t, k, b, c, q, d, m = sp.symbols(
    "w J s t k curvature curvature_derivative cutoff cutoff_derivative mass",
    nonzero=True,
)


def zero(x):
    return all(sp.simplify(a) == 0 for a in x)


# Differentiate in Cartesian spin coordinates; w=exp(i theta/2).
ux = (w**2 + w**-2) / 2
uy = (w**2 - w**-2) / (2 * i)
U = sp.diag(1 / w, w)


def residual(power):
    u = U * v * q * j**power
    ds = i * k * u + i * b * w / 2 * u.diff(w) - t * c * u.diff(j)
    dt = m * u + d * u.diff(q) - b * u.diff(j)
    dx = ux * ds / j - uy * dt
    dy = uy * ds / j + ux * dt
    return U.inv() * (-i * (A * dx + B * dy) + m * C * u - k * u) / j**power


expected = k * (1 / j - 1) * q * v - i * t * c * q * A * v / (2 * j**2) - i * d * B * v
assert zero(residual(-sp.Rational(1, 2)) - expected)
assert not zero(residual(0) - expected)
assert not zero(residual(sp.Rational(1, 2)) - expected)
assert zero(
    residual(0)
    - expected
    - i * b * q * B * v / (2 * j)
    - i * t * c * q * A * v / (2 * j**2)
)

# x,y partials from the polar ansatz, removing the common r^(-1/2) exp(i l theta).
lft, r, E, f, g = sp.symbols("ell r E f g", nonzero=True)
kappa = lft + sp.Rational(1, 2)
fg = sp.Matrix([f, i * w**2 * g])


def polar(a):
    dr = sp.Matrix([a * f - (E + m) * g, i * w**2 * ((E - m) * f - a * g)]) - fg / (
        2 * r
    )
    dt = i * lft * fg + i * w / 2 * fg.diff(w)
    return (
        -i * (A * (ux * dr - uy * dt / r) + B * (uy * dr + ux * dt / r))
        + m * C * fg
        - E * fg
    )


assert zero(polar(kappa / r))
assert not zero(polar(lft / r))

a = sp.symbols("b", positive=True)
L = sp.Matrix([[a, -(E + m)], [E - m, -a]])
P = sp.Matrix([[0, 1], [1, 0]])
assert zero(P * L * P - L.subs({E: -E, a: -a}))
W = sp.Matrix([[1, 1], [1, -1]])
H = W * L * W.inv()
assert zero(H - sp.Matrix([[-m, a + E], [a - E, m]]))
z = sp.symbols("z")
x, y = H * sp.Matrix([z, 1])
assert sp.expand(x - z * y - (-2 * m * z + (a + E) - (a - E) * z**2)) == 0
# Check taper and end regularity; find maxima at endpoints and critical points.
h = 3 * t**2 - 2 * t**3
taper = 1 - 10 * t**3 + 15 * t**4 - 6 * t**5
for poly, bounds in ((h, [sp.Rational(3, 2), 6]), (taper, [2, 6, 60])):
    assert sp.expand(poly + poly.subs(t, 1 - t) - 1) == 0
    for n, bound in enumerate(bounds, 1):
        p = poly.diff(t, n)
        candidates = [0, 1] + [
            x for x in sp.solve(p.diff(t), t) if x.is_real and 0 <= x <= 1
        ]
        assert all(abs(p.subs(t, x)) <= bound for x in candidates)
for p in (h.diff(t), taper.diff(t), taper.diff(t, 2)):
    assert p.subs(t, 0) == 0 and p.subs(t, 1) == 0
print(
    "Cartesian, polar, exchange, ratio and template identities verified; 3 wrong gauges/shifts detected"
)
