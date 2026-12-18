"""Rational-function consistency checks for blocks.md, independent of the finite checker."""

import sympy as s

r, u = s.symbols("r u", positive=True)
m = 2 * (3 + 2 * r - u) / (u - r * r)
n = 2 * u * (3 * u + 2 * r - 1) / (u - r * r)
b = 1 / (n + 8 + m * r**2)
a, g = u * b, -r * b
beta = -((m + 2) * a + n * g)
B = (n + 2) * b + m * g
for res in (
    a - (m + 8) * a * a - n * g * g,
    1 - (m + 2) * a - (n + 2) * b - 4 * g,
    B + beta / a * g - 6 * (a - g),
    n * B - m * beta - beta**2 / a - 2 * beta - 6 * n * (a - g),
):
    assert s.factor(res) == 0, s.factor(res)
x = s.factor(s.limit(m / (m + n), u, r**2))
t = s.factor(s.limit(g * (n + m), u, r**2))
assert s.factor(4 * x * (1 - x) * t**2 * (t - 5) + 3 * t + 9) == 0
print(x, t)
L = s.factor(s.limit((n * B - m * beta) / (m + n), u, r**2))
D = s.factor(s.limit(2 * beta + 6 * n * (a - g), u, r**2))
f = s.factor(D / L)
r0 = 1 + s.sqrt(6) / 3
print(s.limit(beta, u, r**2).factor(), L, D, f, f.diff(r).factor())
assert s.simplify(x.subs(r, r0) - s.Rational(27, 50) + 19 * s.sqrt(6) / 100) == 0
assert s.simplify(f.subs(r, r0) - 24 - 32 * s.sqrt(6) / 3) == 0
print(x.subs(r, r0).simplify(), f.subs(r, r0).simplify(), f.subs(r, r0).evalf())
