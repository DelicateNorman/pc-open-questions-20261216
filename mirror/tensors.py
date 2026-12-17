"""Independent tensor, sign and weight checks (SymPy)."""

import sympy as s

metric = [-1, 1, 1, 1]
V = range(4)
eps = s.LeviCivita


def star(M):
    return s.Matrix(
        4,
        4,
        lambda i, j: sum(
            eps(i, j, k, ell) * metric[k] * metric[ell] * M[k, ell]
            for k in V
            for ell in V
            if k < ell
        ),
    )


def quad(R, G):
    # Color coefficient in direction [1,2] when color 1 is in R, 2 in G.
    z = R.T * s.diag(*metric) * G.T
    return z - z.T


def zero(M):
    assert all(s.expand(x) == 0 for x in M)


x, y, z, a, b, c = s.symbols("x y z a b c")
F = s.Matrix([[0, x, y, z], [-x, 0, c, -b], [-y, -c, 0, a], [-z, b, -a, 0]])
S = star(F)
zero(S[:1, 1:] - s.Matrix([[a, b, c]]))
zero(star(S) + F)
G = (F + S) / s.sqrt(2)
zero((G - star(G)) / s.sqrt(2) - F)
flip = s.diag(1, 1, 1, -1)
zero(star(flip * G * flip) + flip * star(G) * flip)
wall = G.subs({a: x, b: y, c: -z})
zero(wall[3, :])
assert (x * b - y * a).subs({a: x, b: y}) == 0
assert not (F + S).subs({a: -x, b: -y, c: z})[3, :].is_zero_matrix
norm2 = sum(F[i, j] ** 2 for i in V for j in V if i < j)
for sign in [-1, 1]:
    L = s.Matrix([sign, 0, 0, 1])
    good = (L.T * F)[0, 1] ** 2 + (L.T * F)[0, 2] ** 2 + F[0, 3] ** 2 + F[1, 2] ** 2
    assert s.expand(good - norm2 - 2 * sign * (x * b - y * a)) == 0
    W = F.subs({a: sign * y, b: -sign * x, z: 0, c: 0})
    Z = W.subs({x: a, y: b})
    zero(L.T * W)
    zero(L.T * star(W))
    for sheet in [-1, 1]:
        zero(quad(W - sheet * star(W), Z))
    assert quad(W, Z.subs({a: 1, b: 2}) + F).applyfunc(s.expand) != s.zeros(4)
print(
    "Hodge signs, both cone orientations, two sheet signs, wall flux and null source passed"
)

# Differentiate a general radial scalar and use the actual stereographic metric.
X = s.Matrix([x, y, z])
r2 = X.dot(X)
w = 2 / (1 + r2)
f = s.Function("f")(r2)
E = [f * X.cross(v) for v in s.eye(3).columnspace()]
axes = range(3)
zero(sum([(w * E[i]).diff(X[i]) for i in axes], s.zeros(3, 1)))
pair = 0
for i in axes:
    for j in axes:
        derivative = E[j].diff(X[i])
        for k in axes:
            delta = s.eye(3)
            gamma = (
                delta[j, k] * w.diff(X[i])
                + delta[i, k] * w.diff(X[j])
                - delta[i, j] * w.diff(X[k])
            ) / w
            derivative -= gamma * E[k]
        pair += E[i].cross(E[j]).dot(derivative)
assert s.simplify(pair - 2 * f**3 * r2) == 0
print("Gauss and cubic growth density checked for arbitrary radial profiles")

# The scalar weight and the ordering of the null derivatives in (3).
r, t = s.symbols("r t")
u = s.Function("u")(r, t)
v = s.sin(r) * u
n = v.diff(r) + v.diff(t)
lhs = n.diff(r) - n.diff(t)
rhs = s.sin(r) * (u.diff(r, 2) - u.diff(t, 2) - u) + 2 * s.cos(r) * u.diff(r)
assert s.expand(lhs - rhs) == 0
print("Polar wave weight passed")
