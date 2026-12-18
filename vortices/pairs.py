"""Rational kinematic checks, directly from physical pair interactions."""

import sympy as s
from random import Random

gen = Random(90117)


def test(z):
    n = len(z)
    assert sum(z) == 0 and len(set(z)) == n
    norm = sum(s.expand_complex(q * q.conjugate()) for q in z)
    a = [sum(1 / (x - y) for y in z if x != y).expand() for x in z]
    velocity = [(s.I * u.conjugate()).expand() for u in a]
    assert sum(velocity) == 0
    assert (
        sum(x * y.conjugate() for x, y in zip(velocity, z)).expand()
        == s.I * n * (n - 1) / 2
    )
    logarithm = 0
    h = 0
    for i, x in enumerate(z):
        for j, y in enumerate(z[:i]):
            logarithm += ((velocity[i] - velocity[j]) / (x - y)).expand()
            h += ((x - y) / (x - y).conjugate()).expand()
    assert logarithm.expand() == s.I * sum(u * u.conjugate() for u in a).expand()
    assert norm * s.im(logarithm) >= (n * (n - 1) // 2) ** 2
    assert (sum(x * v for x, v in zip(z, velocity)) - s.I * h).expand() == 0


for n in range(2, 10):
    for _ in range(4):
        raw = [i + gen.randrange(-9, 10) * s.I for i in range(n)]
        test([n * q - sum(raw) for q in raw])

test([s.Integer(1), s.I, -s.Integer(1), -s.I])
test([s.Integer(1), 1 + s.Rational(1, 10**8), -s.Integer(1), -1 - s.Rational(1, 10**8)])
print(
    "34 exact configurations: momentum, phase speed, quadrupole derivative, square and near-collision"
)

# Adjacent phases by a second (covariance tilt) calculation.
u = s.symbols("u", positive=True)
integrand = 1 / ((1 + u) ** 2 * (4 + 3 * u))
primitive = s.integrate(integrand, u, risch=True)
assert s.cancel(primitive.diff(u) - integrand) == 0
assert (
    s.simplify(
        s.limit(primitive, u, s.oo) - primitive.subs(u, 0)
        - 1
        - 3 * s.log(s.Rational(3, 4))
    )
    == 0
)
print("Two-edge covariance integral checked")
