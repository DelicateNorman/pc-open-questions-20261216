"""Rebuild both tensors in dimension four, including the phase of each alternative."""

import json
from pathlib import Path
import sympy as s

data = json.loads(Path(__file__).with_name("witness.json").read_bytes())
a, b, x, t = [s.Rational(data[k], 10 ** data["places"]) for k in ("a", "b", "x", "t")]
lo = s.Rational(data["floor"], 10 ** data["digits"])
hi = lo + s.Rational(1, 10 ** data["digits"])


def state(p, u, v):
    return s.Matrix([[p, u + s.I * v], [u - s.I * v, 1 - p]])


def sq(H):
    return s.kronecker_product(H, H)


q = s.Rational(19, 20)
null = sq(state(s.Rational(1, 2), s.Rational(9, 20), 0))
h = s.sqrt(q * (1 - q) * (1 - t) - x**2)
assert h > 0
pair = [state(q, x, v) for v in [h, -h]]
assert all(v.det() > 0 for v in pair)
prior = sum([sq(v) for v in pair], s.zeros(4)) / 2
L = s.simplify(t * null - prior)
f = L.charpoly().as_poly()
pol = s.Poly(f.as_expr(), f.gen)
assert pol.count_roots(0, s.oo) == 2 and pol.eval(0) == 0 and pol.diff().eval(0) != 0
assert pol.count_roots(t / 2 - lo, s.oo) == 0
print("positive eigenvalue below t/2 - lower endpoint (Sturm)")
v = s.Matrix([-a, b, b, 1])
w = s.Matrix([0, 1, -1, 0])
E = (v * v.T + (a + b * b) * w * w.T) / (v.dot(v))
assert all(0 <= e <= 1 for e in E.eigenvals())
assert (E * null).trace() > s.Rational(1, 2)
P, X, Y = s.symbols("P X Y", real=True)
gap = s.expand(hi - (E * sq(state(P, X, Y))).trace())
assert not gap.has(Y)
assert s.diff(gap, X, 2) > 0
disc = s.discriminant(gap, X)
d = s.Poly(disc, P)
assert d.eval(q) < 0 and d.eval(1) < 0 and not d.count_roots(q, 1)
print("power above 1/2, no Y dependence, negative discriminant throughout cap")
